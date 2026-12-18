"""BionzXR V2 round 2 arithmetic (PROPOSED; design figures are marked). Run: python3 round2_calc.py"""
r = lambda w, h, f: w * h * f
PEAK = r(7680, 4320, 240); NJ = 18.0 / PEAK * 1e9; CALL = r(1920, 1080, 30)

# (1) Quality vs software. AVM v13 vs AV1 reference: 0.702 (PSNR) / 0.662 (VMAF) relative bits (arXiv 2605.15800)
avm = {"PSNR": 0.702, "VMAF": 0.662}
GAP_HW = 1.05          # design: hardware Quality preset within 5% of AVM
SVT_SLOW = 1.05        # assumption: SVT-AV1 preset 4 needs ~5% more bits than the AV1 reference encoder
q = {k: (v * GAP_HW, v * GAP_HW / SVT_SLOW) for k, v in avm.items()}
quality_cycles = PEAK / r(7680, 4320, 60)   # Quality preset capped at 8K60 -> cycles per pixel vs Speed

# (2) Call encode itemised toward <=5 mW
V_BASE, V_LOW = 0.25, 0.20
e025 = NJ * 1e-9 * (V_BASE / 0.45) ** 2   # J per pixel
steps = [("1 core, 0.25 V Vmin Ladder", CALL * e025 * 1e3)]
steps.append(("Call preset (1 ref, low delay, narrow search) x0.70", steps[-1][1] * 0.70))
roi = 0.25 + 0.75 * 0.20
steps.append(("Subject ROI: subject 25% full, background 20%", steps[-1][1] * roi / 1.0))
skip = 0.25 + 0.60 * 0.03 + 0.15 * 0.20      # 60% of frame static at 3% (skip check only)
steps.append(("Static-block skip: 60% static at 3%", steps[-2][1] * skip))
me_reuse = 0.25 * (1 - 0.40 * 0.75) + 0.60 * 0.03 + 0.15 * 0.20   # ISP 3D-NR motion reused: ME (40%) cut 75% on subject
steps.append(("Reuse ISP noise-reduction motion for the subject", steps[-3][1] * me_reuse))
steps.append(("Near threshold, 0.20 V (06E floor)", steps[-1][1] * (V_LOW / V_BASE) ** 2))
eff_px = CALL * me_reuse        # full-cost pixel rate the core must still process

# (3) Wide cores: 2 px/clock at 1,875 MHz, shared control -25%, Speed preset candidate pruning -34% (design figures)
wide_rate = 2 * PEAK
wide_core_power = 18.0 / 8 * 2 * 0.75 * 0.66
wide_nj = wide_core_power * 8 / wide_rate * 1e9
codec_area_core = 10.4 / 8
wide_area = 42.0 - 3.79 + 0.6 * codec_area_core * 8   # used area + 60% more codec engine

# (4) Lookahead core: quarter resolution = 1/16 of the pixels, 0.5 nJ per analysed pixel (design)
la_rate = PEAK / 16; la_power = la_rate * 0.5e-9; la_power_wide = 2 * la_power
la_depth = {"Quality (16 frames @60)": 16 / 60, "Live (4 frames @60)": 4 / 60, "VRV and Call (off)": 0.0}

# Extra heights
stills = r(8640, 5760, 120)           # alpha-1 50 MP at 120 fps burst
views3 = 3 * r(7680, 4320, 60)
replay = r(2560, 1440, 60); replay_mw = replay * e025 * 1e3; replay_mb = 20e6 * 300 / 8 / 1e6

if __name__ == "__main__":
    for k, (vref, vsvt) in q.items():
        print(f"(1) {k}: vs AV1 ref {(vref-1)*100:+.1f}%, vs SVT-AV1 preset 4 {(vsvt-1)*100:+.1f}%")
    print(f"    Quality preset gets {quality_cycles:.0f}x the cycles per pixel of the Speed preset")
    for name, mw in steps: print(f"(2) {name:55s} {mw:6.1f} mW")
    print(f"    full-cost pixels {eff_px/1e6:.1f} Mpx/s vs one core at 0.20 V ~160 Mpx/s")
    print(f"(3) wide: {wide_rate/1e9:.1f} Gpx/s (8K480 = 16K120), core {wide_core_power:.2f} W, total {wide_core_power*8:.1f} W, {wide_nj:.2f} nJ/px, area {wide_area:.1f} mm^2")
    print(f"(4) lookahead {la_rate/1e9:.2f} Gpx/s analysed, {la_power*1e3:.0f} mW at peak; depth " + ", ".join(f"{k} {v*1e3:.0f} ms" for k, v in la_depth.items()))
    print(f"    lookahead at 8K480 wide peak {la_power_wide:.2f} W; tile with lookahead on: {18+la_power:.2f} W base, {wide_core_power*8+la_power_wide:.2f} W wide")
    print(f"    stills 50MP x120 {stills/1e9:.2f} Gpx/s ({stills/PEAK*100:.0f}% of base, {stills/wide_rate*100:.0f}% of wide); 3 views 8K60 {views3/1e9:.2f}; replay 1440p60 {replay_mw:.0f} mW, {replay_mb:.0f} MB per 5 min at 20 Mb/s")
    assert steps[-1][1] <= 5.0
