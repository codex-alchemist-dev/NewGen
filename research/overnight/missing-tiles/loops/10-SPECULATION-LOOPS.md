# Speculation loops on the 9 inventive pushes (round 2)

Research only, not V2. Two loops per push: **L1** is the naive first-principles number and **L2** refines it after L1 exposes a weak spot. Model: `loops/pushes_model.py`, output in `loops/pushes_model.out`. Labels: **G** = grounded (source or textbook), **A** = my assumption. Everything here is a proposal for Francis.

## Verdict table

| # | Push | After two loops | Headline number | What changed in L2 |
|---|---|---|---|---|
| 1 | Burst-scheduled power (A4 × V8 HyperBOOST) | **Holds** | +2.5-8 % V8 burst clock (10 → 10.25-10.8 GHz), or 5-15 % less power at the same clock | L1 showed why the guardband exists: riding an unscheduled 13.6 A core step on decap alone needs ~23 µF, about 1,100 mm² of on-die capacitor per core. L2: the 1-4-6-3-8-5-7-2 stagger cuts package di/dt 8×, and a 1 µs pre-ramp needs only 13.6 A/µs per core, well within integrated-regulator slew. |
| 2 | Decay-as-feature KV (C1 × IGZO Kache tiers) | **Re-scoped** | Refresh of 12 GB of IGZO costs only 0.1-1 mW, so letting bits decay saves almost nothing | IGZO 2T0C retention is >400 s (imec 2020) to >1,000 s (2021) at room temperature (G), and an estimated 9-23 s at 90 °C (A: halves every 12 °C). Refined push: **precision by importance**. Multi-level IGZO cells (4-level readout studied in arXiv 2610.16255, verified, but only as room-temperature device statistics on 37 transistors with ~12.5 % reference-cell overhead, not an array) store INT4 KV, so a 70B model's 128k context (43 GB FP16, 11 GB INT4) fits the tiers, and important tokens get a second cell for protected MSBs. |
| 3 | Beam-raced pose (A7 × CRT-VR raster) | **Holds, cheaper than thought** | One pose per 2,400 Hz frame smears 17 px at 300°/s; 16 bands per frame bring it to ~1 px | L2: constant-velocity prediction over 1 ms at 5,000°/s² errs only 0.34 px, so a 1-2 kHz IMU is enough (not tens of kHz). MAFR's full-screen stage 3 in fast motion relaxes the pixel budget further. |
| 4 | Healthiest-octet V8 (A3 × V8) | **Holds on Xeon only** | X9 has 32 UHP cores: the best 8 run +1.23σ = about +3.7 % Fmax (10 → ~10.37 GHz) at σ = 3 % (A) | L2: rotating across 32 cores (25 % duty each) cuts NBTI ageing about 24 % (ΔVth ∝ t^0.2). "Always pick the healthiest" concentrates wear, so the sequencer must cap duty per core. U and i500 have 8 UHP cores, so there is no choice there. |
| 5 | Tags in the ECC (B1 × inline ECC) | **Holds, simpler** | 4 tag bits per 16 B = 3.1 %; 2 TB ZAM carries 62.5 GB of tags in ECC bits (AmpereOne precedent, G) | L2: a separate Kache tag cache isn't needed. Tags ride inline in Kache lines (+125 MB of bits, +3.1 %), so checks add zero latency. |
| 6 | Dark-lane photonics (C3 × AFFINITY) | **Holds** | Battery 0 lanes, 0 W · adapter 10 lanes, 2 Tbps, 4 W · dock 320 lanes, 64 Tbps, 128 W (200 Gb/s lanes at 2 pJ/b) | L2: lane wake is ring lock in ~10-100 µs plus laser settle in ~ms (A), far inside the dock thermal gate's <1 s. Lanes are lit before the dock can take 2 kW. |
| 7 | PQ-signed silicon health (A3 × C2 × EGP) | **Holds** | One ML-DSA-87 signed Merkle root per day = 1.7 MB a year | Pure composition; nothing needs to come true. |
| 8 | SONAR + UWB fusion (B4 × SONAR) | **Holds** | UWB presence ranging at 1 Hz ≈ 0.1 mW = 0.2 % of Atom's 0.05 W Supersaver budget (A: 0.1 mJ per exchange) | L2: SONAR's Wi-Fi Doppler acts as the wake gate, so UWB runs only after motion and its duty falls further. |
| 9 | Spatial haptics from SoRT (B6 × Sonoral) | **Holds** | Haptic extraction for 64 sources ≈ 8 MMAC/s, trivial next to SoRT's 4 × 96 M ray-steps/s | L2: audio-touch asynchrony is noticed beyond ~20-25 ms (A); the haptic path runs at audio-buffer latency (2-5 ms). The open part is tuning, which is B&O's craft. |

## What would have to come true (after L2)
1. **Push 1:** the HWTD's V8 schedule reaches the regulator layer about 1 µs ahead of each firing. V1 already says the HWTD pre-programs the PMIC.
2. **Push 2:** multi-level IGZO reads hold at 85-95 °C. The 4-level work so far is room-temperature device statistics.
3. **Push 3:** the Display Engine accepts per-band pose updates mid-scan.
4. **Push 4:** on-die margin agents read to tens of mV (proteanTecs-class agents, G).
5. **Push 6:** laser turn-on and settle in ms. ELSFP-style external lasers are normally left on, so this needs a fast-start laser mode.

## Loop 3 candidates (next round, if wanted)
- Push 1 × push 4: schedule-aware regulators plus healthiest-octet picking may stack (+3.7 % and +2.5-8 %), but both spend the same thermal headroom. The fit-study heat map would have to show where.
- Push 2: run the KV capacity math for every family's Kache size (0.5-4 GB) to see where a 128k context stops fitting.

## Loop 3 (push 2): KV capacity per family (`loop3_kv_family.py`)
IGZO tiers are taken at 3× the SRAM Kache size (Francis's card says 3-4×), at 2 bits per cell, holding INT4 KV. Kache sizes are from the V1 SKU pages. Atom families have no Kache, so their KV stays in LPDDR6X.

| Family (Kache GB) | IGZO KV room (GB, INT4 MLC) | 8B (Llama-3-8B class, 32 L, 8 KV heads) max ctx | 70B (80 L, 8 KV heads) max ctx |
|---|---|---|---|
| Core 500 low (0.5) | 3 | 89k tokens | 36k tokens |
| Core 500 top (3) | 18 | 536k tokens | 215k tokens |
| Core i500 (4) | 24 | 715k tokens | 286k tokens |
| Core Ultra (4) | 24 | 715k tokens | 286k tokens |
| Xeon X9 (4) | 24 | 715k tokens | 286k tokens |

Reading: every Kache-equipped family except the smallest Core 500 holds a full 128k context for a 70B-class model in the gain-cell tiers. The weights (~35 GB at INT4) stay in ZAM, or in DDR6 on i500. **Caveat:** Core i500 has no NPU, so its KV engine would serve the GPU (Druid) or CPU, as file 09 notes.

> **Update (round 84):** the loop-2 refresh figure (0.1-1 mW for 12 GB) assumed retention of seconds-plus at cell-only energy. Rounds 63/82 size the tail-safe default tREF at ~0.2 s and 0.01-0.3 pJ/bit, giving 5-155 mW. "Decay saves almost nothing" holds only on good 1-4 s bins (1-39 mW); on default bins decay-as-feature would save more. The re-scope to precision-by-importance still stands.
