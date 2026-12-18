"""GNA 5.0 V2 budget: power by mode, area, resident models. Arithmetic on stated inputs.
Every input is labelled: V1 (V1 page), SRC (published source, see SOURCES.md), A (assumption).
Run: python3 budget.py"""

# ---- inputs ----
V1_MAX_mW, V1_IDLE_mW = 45.0, 1.0                    # V1 GNA page
CIM_TOPS_W = 44.0                                    # A, charge-domain CIM at the macro (kept from round 2)
STREAM_TOPS_W = 10.0                                 # A, digital MACs fed from MRAM (no CIM reuse)
SRAM_LEAK_W_PER_BIT = 50e-12 * 0.5                   # A, 50 pA/bit at 0.5 V (round 2)
MRAM_PJ_PER_BIT = 1.0                                # A, eMRAM read energy incl. periphery
MRAM_UM2_22FFL = 0.0486                              # SRC, Intel 22FFL STT-MRAM cell
MRAM_SHRINK = 2.0                                    # A, 14A-E MRAM cell vs 22FFL (must come true)
SRAM_UM2 = 0.021                                     # SRC, 18A HD cell, used as 14A-E SRAM (node docs)
ARRAY_OVERHEAD = 1.4                                 # A, periphery
ADC_mW_PER_CH = 0.2                                  # A, low-power audio sigma-delta (round 2)
DETECT_uW = 5.0                                      # A, analog energy/voice detector per channel set (Aspinity-class)
AON_uW = 10.0                                        # A, event latch + 32 kHz timer + watch-core state
RETAIN_KB = 64                                       # A, activation/state SRAM kept in retention
MIC_WOS_uW = 10 * 1.8                                # SRC, VM1010 wake-on-sound 10 uA at 1.8 V (off-tile)
MIC_ON_uW = 83 * 1.8                                 # SRC, VM1010 normal 83 uA (off-tile)

MB = 8e6  # bits
# ---- resident audio set (weights in MRAM, master copy) ----
models = {  # name: (params, bits, rate_hz)
    "voice gate (GMM, V1 path)":       (0.02e6, 8, 100),
    "wake word":                       (0.3e6, 8, 100),
    "echo + noise, joint":             (2.0e6, 4, 500),   # 2 ms frames
    "only-you voice filter":           (2.2e6, 4, 100),   # VoiceFilter-Lite class (2.2 MB published), run at INT4
    "commands":                        (4.0e6, 2, 25),
    "speaker ID embedding":            (0.5e6, 8, 5),
    "acoustic scene":                  (0.2e6, 8, 1),
}
audio_bits = sum(p * b for p, b, r in models.values())
CAPTIONS_PARAMS, CAPTIONS_BITS, CAPTIONS_FPS, CAPTIONS_BATCH = 34e6, 4, 50, 4   # SRC Moonshine streaming tiny 34M, 50 Hz; batch = 80 ms lookahead
captions_bits = CAPTIONS_PARAMS * CAPTIONS_BITS
mram_bits = audio_bits + captions_bits
def mm2(bits, um2): return bits * um2 * ARRAY_OVERHEAD / 1e6

# ---- power by mode (tile only; mics listed separately) ----
def leak_uW(bits): return bits * SRAM_LEAK_W_PER_BIT * 1e6
def mac_uW(params, rate, eff): return 2 * params * rate / (eff * 1e12) * 1e6

quiet = DETECT_uW + AON_uW + leak_uW(RETAIN_KB * 8192)
listen = quiet + ADC_mW_PER_CH * 1e3 + leak_uW(0.32e6 * 8) \
    + mac_uW(*[models["voice gate (GMM, V1 path)"][i] for i in (0, 2)], CIM_TOPS_W) \
    + mac_uW(models["wake word"][0], 100, CIM_TOPS_W)
call_loaded_bits = sum(models[k][0] * models[k][1] for k in ("wake word", "echo + noise, joint", "only-you voice filter", "voice gate (GMM, V1 path)"))
call = quiet + 4 * ADC_mW_PER_CH * 1e3 + leak_uW(call_loaded_bits) + sum(
    mac_uW(models[k][0], models[k][2], CIM_TOPS_W) for k in ("wake word", "echo + noise, joint", "only-you voice filter", "voice gate (GMM, V1 path)"))
cap_traffic_bps = captions_bits * CAPTIONS_FPS / CAPTIONS_BATCH
captions = listen + mac_uW(CAPTIONS_PARAMS, CAPTIONS_FPS, STREAM_TOPS_W) + cap_traffic_bps * MRAM_PJ_PER_BIT * 1e-12 * 1e6
reload_uJ = audio_bits * MRAM_PJ_PER_BIT * 1e-6
reload_us = audio_bits / (16 * 256 / 5e-9) * 1e6     # A, 16 banks x 256 bit per 5 ns read

# ---- area ----
LOGIC_mm2 = 2.0                                      # round 3/7: 2 mm2 N3B-equivalent logic incl. CIM macros
SRAM_MB = 2.5
area = {
    "logic + CIM macros": LOGIC_mm2,
    "2.5 MB SRAM (CIM working set)": mm2(SRAM_MB * MB, SRAM_UM2),
    "MRAM, audio set": mm2(audio_bits, MRAM_UM2_22FFL / MRAM_SHRINK),
    "MRAM, captions": mm2(captions_bits, MRAM_UM2_22FFL / MRAM_SHRINK),
    "analog front end, 4 ch": 0.15,                  # A
}
total_area = sum(area.values())

if __name__ == "__main__":
    print(f"audio set {audio_bits/MB:.2f} MB, captions {captions_bits/MB:.1f} MB, MRAM total {mram_bits/MB:.1f} MB")
    for k, (p, b, r) in models.items():
        print(f"  {k:30s} {p/1e6:5.2f}M x{b}b  {p*b/MB:5.2f} MB  {mac_uW(p, r, CIM_TOPS_W):7.2f} uW at {r} Hz")
    print(f"quiet room   {quiet:8.1f} uW tile (+{MIC_WOS_uW:.0f} uW mic, wake-on-sound)   V1 idle <{V1_IDLE_mW*1e3:.0f} uW -> {V1_IDLE_mW*1e3/quiet:.0f}x under")
    print(f"listening    {listen:8.1f} uW tile (+{MIC_ON_uW:.0f} uW mic)")
    print(f"call, 4 mics {call:8.1f} uW tile (loaded set {call_loaded_bits/MB:.2f} MB of {SRAM_MB} MB)")
    print(f"captions     {captions:8.1f} uW tile  (MRAM traffic {cap_traffic_bps/1e9:.2f} Gb/s)")
    print(f"weight reload from MRAM: {reload_uJ:.1f} uJ, {reload_us:.1f} us")
    for k, v in area.items(): print(f"  area {k:30s} {v:5.2f} mm2")
    print(f"area total {total_area:.2f} mm2 (floorplan slot 8.7 mm2)")
    # self-checks: every mode inside V1's ceiling, idle inside V1's idle
    assert quiet < V1_IDLE_mW * 1e3 and listen < V1_IDLE_mW * 1e3
    assert max(call, captions) < V1_MAX_mW * 1e3
    assert total_area < 8.7
    assert call_loaded_bits <= SRAM_MB * MB, "call set must fit the CIM working set"
