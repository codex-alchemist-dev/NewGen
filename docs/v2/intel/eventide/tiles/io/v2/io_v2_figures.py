"""IO tile V2 figures. Every number in V2-DESIGN.md that says CALC comes from here.
Run: python3 io_v2_figures.py  (prints a table; asserts check the sums)."""
G = 1e9
# V1 GIVEN
TB6_SYM = 160      # Gb/s per direction per port
TB6_BOOST = 240    # Gb/s one way
TB6_PORTS = 4
PCIE6_GT = 64      # GT/s per lane
NVME_V1 = 24       # GB/s sequential, PCIe 6.0 x4
# decided V2 inputs
ETH = 10           # 10GbE (14A-E roster S4)
# PROPOSED / EST inputs
PJ_COPPER = (4, 6)         # pJ/bit, TB6 cable-reach PHY (round 3 estimate)
FJ_FIBRE = (20, 50)        # fJ/bit, FOveros off-package attach incl. coupling loss (round 3)
LAMBDA, LAMBDA_RATE = 12, 200  # Light Dock: 12 wavelengths x 200 Gb/s 16-QAM (decided N5 lane format)
AES_ENGINE = 204.8         # Gb/s per X-class AES-GCM engine at 1.6 GHz (128 b/cycle)

out = {}
pcie_x4 = PCIE6_GT * 4                        # Gb/s raw per direction
out['pcie6_x4_GBps_raw'] = pcie_x4 / 8
out['pcie6_x4_GBps_flit'] = pcie_x4 / 8 * 236 / 256
out['nvme_raid0_GBps'] = 2 * NVME_V1
per_dir_copper = TB6_PORTS * TB6_SYM + 2 * pcie_x4 + ETH
out['tile_per_dir_Gbps_copper'] = per_dir_copper
dock = LAMBDA * LAMBDA_RATE
out['light_dock_per_dir_Gbps'] = dock
out['tile_per_dir_Gbps_with_dock'] = per_dir_copper + dock
egpu_x16 = PCIE6_GT * 16
out['egpu_x16_Gbps'] = egpu_x16
dock_load = egpu_x16 + TB6_PORTS * TB6_SYM + ETH
out['dock_load_Gbps'] = dock_load
out['dock_load_pct'] = 100 * dock_load / dock
out['egpu_vs_v1_80'] = egpu_x16 / 80
out['dock_optics_mW_per_dir'] = tuple(dock * G * f * 1e-15 * 1e3 for f in FJ_FIBRE)
out['same_bits_on_copper_W'] = tuple(2 * dock * G * p * 1e-12 for p in PJ_COPPER)
out['aes_engines_per_dir'] = -(-dock // AES_ENGINE)
out['aes_Gbps_per_dir'] = out['aes_engines_per_dir'] * AES_ENGINE
out['aes_area_mm2'] = 2 * out['aes_engines_per_dir'] * 257711 * 0.04e-6 / 0.7  # 0.04 um2/gate, 70% util (EST)
out['aes_power_W_full'] = 2 * dock * G * 0.2e-12
out['tb6_port_W_full'] = tuple(2 * TB6_SYM * G * p * 1e-12 for p in PJ_COPPER)
out['tb6_port_W_one_lane'] = tuple(2 * 80 * G * p * 1e-12 for p in PJ_COPPER)
# Need Engine jitter
flit_ns_tb6 = 256 * 8 / TB6_SYM
out['flit_ns_tb6'] = flit_ns_tb6
out['display_jitter_us'] = (flit_ns_tb6 + 100) / 1000
out['display_margin_x'] = 100 / out['display_jitter_us']
# Common Time: 100 ns vs one 48 kHz audio sample
out['ct_pct_of_48k_sample'] = 100 * 100e-9 / (1 / 48000)
out['ct_pct_of_192k_sample'] = 100 * 100e-9 / (1 / 192000)
# Idle
out['idle_mW'] = 4 * 10 + 10 + 0.3  # 4 sleeping ports, logic, plug-detect
for k, v in out.items():
    print(f'{k:28s} {v}')
assert out['dock_load_pct'] < 100
assert out['aes_Gbps_per_dir'] >= dock
assert out['idle_mW'] < 100
