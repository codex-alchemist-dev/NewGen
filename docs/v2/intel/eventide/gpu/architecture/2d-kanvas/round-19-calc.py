"""Round 19: external-monitor desktop day (third-party DP/HDMI monitors, Display round 8 E1-E4).
Compositor models: round 17 (2DKR: 5.6 pJ/layer-px, busy-only leakage, 20 nJ wake, 0.26 mW retained; Druid: D15 cut per frame).
Display side (Display README 3h, figures.py ROUND 8; its estimates): DSC 8 bpp from 30-bit; display memory reads 5 pJ/bit;
PHY at the trained DSC link for the mode (E2): 4K144 ~40 mW, 8K60 ~60 mW, at 3 pJ per line bit.
The monitor's own panel power is mains power and the same for every path, so it is not counted. 'System' here = SoC side:
compositor + display memory + DSC encode + PHY. DSC encode of damaged slices: 3 pJ/px (estimate)."""
KACHE, HOP, B = 0.4e-12, 0.0097e-12, 12
PJ_V2, PJ_D = 5.6e-12, 142e-12
K_RET, K_LEAK_W, K_RATE, K_WAKE = 0.26e-3, 0.005*(2.45+0.9+2*0.35), 10e9, 20e-9
D_AWAKE, D_RATE, D_WAKE, D_RES = 3.0, 20e9, 0.5e-6, 3.7e-3
MEM, ENC, PHY_PJ = 5e-12, 3e-12, 3e-12
def mem(px, l, hz, d, r): return px*l*d*hz*B/r*8*KACHE + px*d*hz*B*8*HOP
def v2(px, l, hz, d, r, ex):
    lp = px*l*d; return hz*(lp*PJ_V2 + K_LEAK_W*lp/K_RATE + K_WAKE) + K_RET + mem(px, l, hz, d, r) + ex
def druid(px, l, hz, d, r, ex):
    lp = px*l*d
    return hz*(max(lp*PJ_D, D_AWAKE*lp/D_RATE) + D_WAKE) + mem(px, l, hz, d, r) + px*d*B*2*8*KACHE*hz + ex + D_RES
FLOOR = 48
def display(px, hz, d, phy_w, mode):
    refresh = max(hz, FLOOR)
    if mode == "today":                      # uncompressed 30-bit scan-out buffer re-read every refresh, link always trained
        return px*30*refresh*MEM + phy_w
    if mode == "hold":                       # E3: last frame kept DSC-encoded; damaged slices re-encoded; DSC stream re-read
        return px*d*hz*ENC + px*8*refresh*MEM + phy_w
    if mode == "replay":                     # E4 Panel Replay + selective update: only damaged blocks cross; link parks between
        bits = px*d*hz*8
        return px*d*hz*ENC + bits*MEM + bits*PHY_PJ + 2e-3*min(1, hz/60)   # + link wake/hold overhead ~2 mW while updating
day = {'browse': (4, 120, 0.08, 3.3, 3), 'office': (3, 40, 0.01, 3.3, 3), 'video': (3, 48, 0.5, 3.3, 2)}
MON = {"4K144 VRR": (3840*2160, 144, 40e-3), "8K60": (7680*4320, 60, 60e-3)}
for mname, (px, maxhz, phy) in MON.items():
    print(f"== {mname} monitor (8 h day: browse 3 h, office 3 h, video 2 h)")
    tot = {}
    for n, (l, hz, d, r, h) in day.items():
        hz = min(hz, maxhz)
        ex = px*0.5*1.875*24*8*KACHE if n == 'video' else 0
        k, dr = v2(px, l, hz, d, r, ex), druid(px, l, hz, d, r, ex)
        rows = {"Druid, display as today": dr + display(px, hz, d, phy, "today"),
                "Druid + Compressed Hold": dr + display(px, hz, d, phy, "hold"),
                "2DKR + Compressed Hold": k + display(px, hz, d, phy, "hold"),
                "Druid + Panel Replay": dr + display(px, hz, d, phy, "replay"),
                "2DKR + Panel Replay": k + display(px, hz, d, phy, "replay"),
                "compositor only: Druid": dr, "compositor only: 2DKR": k}
        for kk, v in rows.items(): tot[kk] = tot.get(kk, 0) + v*h
        print(f"  {n:7} " + "  ".join(f"{kk.split(':')[-1].strip()[:24]} {v*1e3:6.1f}" for kk, v in rows.items()))
    for kk, v in tot.items(): print(f"    {kk:28} {v:6.3f} Wh")
    t = tot
    print(f"  ratios: compositor only {t['compositor only: Druid']/t['compositor only: 2DKR']:.1f}x | "
          f"2DKR+Hold vs Druid today {t['Druid, display as today']/t['2DKR + Compressed Hold']:.1f}x | "
          f"vs Druid+Hold {t['Druid + Compressed Hold']/t['2DKR + Compressed Hold']:.1f}x | "
          f"Replay: {t['Druid + Panel Replay']/t['2DKR + Panel Replay']:.1f}x | 2DKR+Replay vs Druid today {t['Druid, display as today']/t['2DKR + Panel Replay']:.1f}x")
    floor = phy + px*8*FLOOR*MEM
    print(f"  shared floor on a VRR monitor without Panel Replay: PHY {phy*1e3:.0f} mW + DSC re-read {px*8*FLOOR*MEM*1e3:.0f} mW = {floor*1e3:.0f} mW, {floor*8:.2f} Wh per 8 h")

# ---- Levers to push past 5x on the system path
# L-a (shared): keep Compressed Hold in Kache (0.4 pJ/bit) instead of memory at 5 pJ/bit. 4K 8.3 MB, 8K 33 MB resident.
# L-b (2DKR only): 2DKR composes inline on scan-out straight into the DSC encoder, so damaged slices are never written to
#     memory and read back (Druid must write a render target). Removes the damaged-bit memory term for 2DKR.
# L-c (shared): MFX decodes video into a Kache ring (round 14): source read at 0.4 instead of 1.8 pJ/bit... modelled as
#     the video source term at Kache cost already (ex), so no change here.
print("\n== Levers")
def display2(px, hz, d, phy_w, mode, kache_hold=False, inline=False):
    refresh = max(hz, FLOOR); m = 0.4e-12 if kache_hold else MEM
    if mode == "hold":
        return px*d*hz*ENC + px*8*refresh*m + phy_w
    bits = px*d*hz*8
    return px*d*hz*ENC + (0 if inline else bits*MEM) + bits*PHY_PJ + 2e-3*min(1, hz/60)
for mname, (px, maxhz, phy) in MON.items():
    t = {}
    for n, (l, hz, d, r, h) in day.items():
        hz = min(hz, maxhz); ex = px*0.5*1.875*24*8*KACHE if n == 'video' else 0
        k, dr = v2(px, l, hz, d, r, ex), druid(px, l, hz, d, r, ex)
        rows = {"Druid + Hold in Kache": dr + display2(px, hz, d, phy, "hold", True),
                "2DKR + Hold in Kache": k + display2(px, hz, d, phy, "hold", True),
                "Druid + Panel Replay": dr + display2(px, hz, d, phy, "replay"),
                "2DKR + Panel Replay + inline DSC": k + display2(px, hz, d, phy, "replay", inline=True),
                "Druid, display as today": dr + display(px, hz, d, phy, "today")}
        for kk, v in rows.items(): t[kk] = t.get(kk, 0) + v*h
    print(f"  {mname}: " + ", ".join(f"{kk} {v:.3f} Wh" for kk, v in t.items()))
    print(f"    no Panel Replay, both with Hold in Kache: {t['Druid + Hold in Kache']/t['2DKR + Hold in Kache']:.1f}x "
          f"(PHY alone is {phy*8:.2f} Wh of 2DKR's {t['2DKR + Hold in Kache']:.2f})")
    print(f"    Panel Replay, 2DKR inline DSC: {t['Druid + Panel Replay']/t['2DKR + Panel Replay + inline DSC']:.1f}x vs Druid + Replay; "
          f"{t['Druid, display as today']/t['2DKR + Panel Replay + inline DSC']:.1f}x vs Druid as today")
