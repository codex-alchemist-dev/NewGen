"""Round 8: 1080p30 call path (IPU + BionzXR) under 30 mW. All inputs labelled in ROUND8-CALL-PATH-30MW.md."""
px = 1920*1080*30                      # 62.2 Mpx/s
def vf(v, vref=0.45): return (v/vref)**2   # E ~ V^2 against the assumed 0.45 V reference
mipi_bits = px*10                      # 10-bit RAW
rx = mipi_bits*6.25e-12                # half of 100 pJ/B (12.5 pJ/bit) on the receive side
seg = 30*50e6*2*15.9e-15               # 50 MMAC/frame, 2 ops/MAC, 15.9 fJ/op (IP-11)
roi = 0.25*1.0 + 0.75*0.20             # 25% ROI full cost, background at 20%
rows = {}
for v in (0.25, 0.20):
    isp = px*180e-12*vf(v)
    enc_full = px*2.3e-9*vf(v)*0.7      # B1 + B2 call preset
    enc_roi = enc_full*roi
    rows[v] = dict(rx=rx, isp=isp, seg=seg, enc=enc_roi, enc_noroi=enc_full, total=rx+isp+seg+enc_roi)
    print(v, {k: round(x*1e3, 2) for k, x in rows[v].items()}, "roi factor", roi)
# runtime, 16" (ledger r4e system lines)
panel, other, eff = 0.47, 0.037, 0.9
chip0 = 0.315; old_media = 0.143 + 0.037; zam_old, zam_new = 0.005, 0.001
for v in (0.25, 0.20):
    chip = chip0 - old_media + rows[v]['total'] - zam_old + zam_new
    for cam, lab in ((0.300, "ledger 300 mW"), (0.0822, "OV02C 82.2 mW")):
        sysw = (chip + panel + other + cam)/eff
        print(v, lab, "chip mW", round(chip*1e3, 1), "system W", round(sysw, 3), "70Wh h", round(70/sysw, 1), "99Wh h", round(99/sysw, 1))
print("ledger today, 70 Wh:", round(70/((chip0+panel+other+0.3)/eff), 1))
