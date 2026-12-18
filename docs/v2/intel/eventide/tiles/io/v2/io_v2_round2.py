"""IO tile V2 round 2 figures (coordinator challenges, Dec 18). CALC lines in ROUND-2.md come from here."""
T = 1e12
# 1. Idle, nothing plugged in (EST inputs, mW)
idle = {
    'USB-C plug detect, 4 ports (CC toggling, low duty)': 4 * 0.03,
    'Always-on wake island (wake FSM, port config retention 8 KB)': 0.5,
    '10GbE energy detect (1 Hz sniff)': 0.5,
    'PSM/HWTD control link, sleep state': 0.3,
    'Power-switch off-leakage, ~50 mm2 gated': 0.1,
    'Light Dock loss-of-signal photodiode': 0.05,
    'Input Core in I3C IBI wait (built-in keyboard)': 0.05,
}
idle_total = sum(idle.values())
# 2. Light Dock energy per bit (pJ/bit, low, high)
parts = {'optics (laser share, modulator, detector)': (0.02, 0.05),
         'self-coherent DSP-lite (pilot-tone LO)': (0.10, 0.30),
         'AES-256-GCM': (0.20, 0.20),
         'tunnel framing + FEC': (0.10, 0.10)}
pj = tuple(sum(p[i] for p in parts.values()) for i in (0, 1))
dock = 2.4e12
w_full = tuple(2 * dock * x * 1e-12 for x in pj)
copper_w = tuple(2 * dock * x * 1e-12 for x in (4, 6))
ratio = (copper_w[0] / w_full[1], copper_w[1] / w_full[0])
w_idle_lambda = 2 * 200e9 * (0.12 + 0.30 / 2) * 1e-12   # 1 lambda up, idle framing, DSP at half
# 3. eGPU latency
fibre_ns_per_m = 4.9
lat_oneway_ns = 2 * fibre_ns_per_m + 1 + 16384 * 8 / 2.4e12 * 1e9 + 2 * 10  # 2 m fibre, tx, tag unit, 2 engines
# 4. NVMe stripe at 48 GB/s read, tile side
read_gbps = 48 * 8
phy_w = (read_gbps * 4e-12 * 1e9, read_gbps * 5e-12 * 1e9)
l0p_back_w = 0.3
logic_w = 0.3
stripe_w = (phy_w[0] + l0p_back_w + logic_w, phy_w[1] + l0p_back_w + logic_w)
rebuild_s = 4e12 / 24e9
# 5. i500 keypress energy (EST)
dp_wake_uj = 15e-6 * 1.0 * 1e6 + 5e-6 * 1.0 * 1e6   # 15 us restore at ~1 W, 5 us handler at ~1 W
lpe_uj = 10e-6 * 0.15 * 1e6 + 5e-6 * 0.15 * 1e6
hold_mw = 20  # clock-gated (not power-gated) DP core leakage
typing_hz = 15
gate_each_mw = typing_hz * dp_wake_uj / 1000
# 6. One fibre allocation (Gbps)
flows = {'eGPU PCIe 6.0 x16': 1024, 'Dock TB6 x4': 640, 'Two 8K 240 Hz 10-bit panels, uncompressed': 2 * 7680 * 4320 * 240 * 30 / 1e9,
         '10GbE': 10, 'Audio, input, time, control': 1}
flow_sum = sum(flows.values())
for k, v in list(locals().items()):
    if k[0] != '_' and isinstance(v, (int, float, tuple, dict)) and k not in ('T',):
        print(f'{k:16s} {v}')
assert idle_total <= 5
assert flow_sum <= 2400
assert pj[1] < 1
