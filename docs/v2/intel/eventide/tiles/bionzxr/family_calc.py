"""BionzXR V2: Compact core for Atom 500 (family-page ruling, Dec 18). All PROPOSED. Run: python3 family_calc.py"""
from v2_calc import rate, per_core, nj_px, vpts, area_model, CORES, clock_mhz

std_area = area_model / CORES                    # 4.39 mm^2 per standard core (floorplan model)
std_lb = 8 * 8 / 68                              # 8 MB line buffers at 68 Mb/mm^2
compact_area = (std_area - std_lb) * 0.5 + 2 * 8 / 68   # half the pixel lanes, 2 MB line buffers (4K-wide)
compact_rate = per_core * 0.5                    # same clock, half the lanes

uses = {  # name: (pixel rate, rail V)
    "4K60 peak": (rate(3840, 2160, 60), 0.45),
    "4K30 video": (rate(3840, 2160, 30), 0.30),
    "1080p60 Replay": (rate(1920, 1080, 60), 0.25),
}
energy = {0.45: nj_px, **vpts}

if __name__ == "__main__":
    print(f"standard core {std_area:.2f} mm^2, compact core {compact_area:.2f} mm^2 ({compact_area/std_area*100:.0f}%)")
    print(f"compact rate {compact_rate/1e9:.2f} Gpx/s at {clock_mhz:.0f} MHz = 4K{compact_rate/rate(3840,2160,1):.0f}; peak {compact_rate*nj_px/1e9:.2f} W")
    for k, (r, v) in uses.items():
        print(f"  {k:15s} {r/1e9:.3f} Gpx/s at {v:.2f} V: {r*energy[v]/1e6:.0f} mW; clock needed {r/compact_rate*clock_mhz:.0f} MHz")
    print(f"  50 MP stills burst at peak: {compact_rate/50e6:.0f} fps; LPDDR6X traffic at peak {compact_rate*4.8/1e9:.1f} GB/s")
    print(f"  Replay ring 5 min at 12 Mb/s: {12e6*300/8/1e6:.0f} MB")
    assert rate(3840, 2160, 60) <= compact_rate * 1.001
