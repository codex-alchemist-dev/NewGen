"""BionzXR V2 (per-tile) arithmetic. All outputs are PROPOSED figures. Run: python3 v2_calc.py"""
GPX = 1e9
def rate(w, h, fps): return w * h * fps

# V1 anchors
PEAK_W, CORES, MW_PER_MHZ = 18.0, 8, 1.2
peak_rate = rate(7680, 4320, 240)                  # V1 "8K240"
per_core = peak_rate / CORES
# V1's 1.2 mW/MHz applies only 'during 1080p120 AV2 encode' (Tile page); V1 states no clock, so none is derived.
nj_px = PEAK_W / peak_rate * 1e9

# Equal-pixel-rate modes of the full 8-core engine
modes = {"8K240": rate(7680,4320,240), "16K60": rate(15360,8640,60), "4K960": rate(3840,2160,960),
         "12K120 (11520x6480)": rate(11520,6480,120)}

# Voltage points, E ~ V^2 from an assumed 0.45 V peak rail (06E Vmin Ladder 0.20/0.25/0.30)
vpts = {v: nj_px * (v / 0.45) ** 2 for v in (0.45, 0.30, 0.25, 0.20)}

# Area budget: V1 42 mm^2 vs floorplan model of 8 full BIONZ XR-class cores (35.1 mm^2)
area_v1, area_model = 42.0, 35.1
v2_adds = {"Super-resolution weights SRAM 2 MB": 16 / 68,
           "Film-grain + tone-map engines (8x0.15)": 1.2}

# Camera tether link budget (TB5 80 Gb/s per port)
tether = {"ProRes RAW 6K120 12-bit RAW in (6144x3240)": rate(6144,3240,120)*12/1e9,
          "alpha-1 50 MP stills at 30 fps (real alpha-1 burst), 14-bit": rate(8640,5760,30)*14/1e9}

# VRV sliced latency (from earlier BX-2, kept)
f1080 = 1920*1080
stage_ms = f1080 / peak_rate * 1e3
band_us = 1920*64 / peak_rate * 1e6

if __name__ == "__main__":
    print(f"per-core rate {per_core/GPX:.2f} Gpx/s; peak energy {nj_px:.2f} nJ/px (18 W / 8K240); 1080p120 = {rate(1920,1080,120)/GPX:.3f} Gpx/s")
    for k, v in modes.items(): print(f"  {k:22s} {v/GPX:5.2f} Gpx/s ({v/peak_rate*100:.0f}% of engine)")
    for v, e in vpts.items(): print(f"  {v:.2f} V: {e:.2f} nJ/px; 1080p30 = {e*rate(1920,1080,30)/1e6:.1f} mW")
    print(f"  8K60 encode {nj_px*rate(7680,4320,60)/1e9:.2f} W; power density peak {PEAK_W/area_v1:.2f} W/mm^2")
    adds = sum(v2_adds.values())
    for k, v in v2_adds.items(): print(f"  area {k}: {v:.2f} mm^2")
    print(f"  area model {area_model} + adds {adds:.2f} = {area_model+adds:.2f} of V1 {area_v1} (spare {area_v1-area_model-adds:.2f})")
    for k, v in tether.items(): print(f"  tether {k}: {v:.1f} Gb/s ({v/80*100:.0f}% of one TB5 port)")
    print(f"  VRV slice stage {stage_ms:.2f} ms; 3 stages {3*stage_ms:.2f} ms; 64-row band {band_us:.1f} us")
    assert abs(nj_px - 2.26) < 0.01
