# REJECTED (Francis, Dec 18 11:03 UTC): all V2 proposals rejected for now; figures kept for history only. See V1-AUDIT.md.
"""Eventide active-use ledger, round 4 (PROPOSED): browse, 4K video, video call on a Core Ultra 500 U7 laptop.
Every input is a tile-doc figure (source in comment) or a labelled ASSUMPTION (A). Prints every number in ACTIVE-LEDGER.md."""
BASE = 26.2            # U7 stretch idle at 40 C, mW (IDLE-LEDGER round 3f)
KILLER_IDLE = 8.0      # part of BASE; replaced by the active Wi-Fi figure
px4k60 = 3840*2160*60; px1080p30 = 1920*1080*30
MFX = 0.25e-9          # J/px decode (MFX r1)
BXR = 2.3e-9           # J/px encode (BionzXR r1)
IPU = 0.6e-9           # J/px ISP on 06E (IPU round 3)

# Arctic Wolf (LPE) duty-cycle model (round 4b). 0.15 W is the LPE's per-core target WHILE RUNNING
# (Arctic Wolf v2-notes, PR 399); HWTD power-gates the cluster between bursts (sub-uW, <1 ns gate, V1).
LPE_RUN = 0.15e3       # mW per active core at the 0.15 W point
LPE_TURBO = 0.30e3     # mW, one core bursting toward turbo during a page load (A)
def lpe(duty, loads_per_min=0, load_s=1.5):
    return duty*LPE_RUN + loads_per_min/60*load_s*LPE_TURBO
CPU_BROWSE = lpe(0.10, loads_per_min=1)        # 10% background JS/scroll handlers + one 1.5 s page load per minute (A)
CPU_BROWSE_HEAVY = lpe(0.20, loads_per_min=2)  # ad-heavy pages (A)
CPU_VIDEO = lpe(0.08)                          # player, DRM, chunk fetch every few s (A)
CPU_CALL = lpe(0.40)                           # WebRTC: jitter buffer, packetisation, congestion control (A)

# Wi-Fi model (round 4c), against the Killer S1 docs: idle TWT 8 mW is in BASE as KILLER_IDLE and is added back here.
E_BIT = 0.11e-9   # J/bit: Killer ROUND-3 "5 Gbps upload ~0.55 W" (decided T2 simulation); RX assumed <= TX (A)
E_WAKE = 20e-6    # J per TWT service-period wake (A; 2013-15 phone chips measured 40-220 uJ per frame, wowmom16)
def wifi(mbps, sp_per_s, e_wake=E_WAKE):
    return KILLER_IDLE + mbps*1e6*E_BIT*1e3 + sp_per_s*e_wake*1e3
WIFI = dict(browse=(2, 50), video=(25, 10), call=(8, 100))   # Mb/s average, TWT service periods per second (A)
mW = lambda j_per_px, pxs: j_per_px*pxs*1e3

cases = {
 "Browse (4K, 120 Hz, 8% damage)": {
   "2D Kanvas compose (r12 browse 13 mW, retained part cut to 0.26 by r13)": 13 - 5 + 0.26,
   "Display tile + link, partial 120 Hz (A)": 5,
   "Arctic Wolf LPE, 10% duty at 0.15 W + one page load/min (A)": CPU_BROWSE,
   "Wi-Fi: TWT idle + 2 Mb/s at 0.11 nJ/bit + 50 wakes/s (Killer r3; A)": wifi(*WIFI["browse"]),
   "ZAM traffic for page data, ~1 GB/s at 1.2 pJ/bit (A)": 9.6,
 },
 "4K60 video in a window, 1 h": {
   "2D Kanvas compose + source read from ZAM (2DKR r14: 17 mWh/h)": 17,
   "MFX AV1 decode, 4K60 at 0.25 nJ/px (MFX r1)": mW(MFX, px4k60),
   "MFX frame writes to ZAM (A, same as the read, 13.4 mW)": 13.4,
   "Display tile + link, 60 Hz window (A)": 10,
   "Arctic Wolf LPE, 8% duty at 0.15 W (A)": CPU_VIDEO,
   "Wi-Fi: TWT idle + 25 Mb/s at 0.11 nJ/bit + 10 wakes/s (Killer r3; A)": wifi(*WIFI["video"]),
   "Klangkerne K22 Trickle, headphones (Klangkerne r10)": 3.2,
 },
 "Video call, 1080p30 both ways": {
   "IPU ISP, 1080p30 at 0.6 nJ/px (IPU r3)": mW(IPU, px1080p30),
   "BionzXR encode, 1080p30 at 2.3 nJ/px (BionzXR r1)": mW(BXR, px1080p30),
   "MFX decode, one 1080p30 stream (MFX r1)": mW(MFX, px1080p30),
   "2D Kanvas compose, call window (A)": 10,
   "Display tile + link (A)": 8,
   "GNA echo and noise suppression, <0.1% duty (GNA P2; A)": 2,
   "Klangkerne Trickle + meeting mics (Klangkerne r10)": 3.2 + 1.5,
   "Arctic Wolf LPE, 40% duty at 0.15 W, WebRTC (A)": CPU_CALL,
   "Wi-Fi: TWT idle + 8 Mb/s at 0.11 nJ/bit + 100 wakes/s, restricted TWT (Killer r3; A)": wifi(*WIFI["call"]),
   "ZAM frame traffic (A)": 5,
 },
}
tot = {}
for c, items in cases.items():
    t = BASE - KILLER_IDLE + sum(items.values()); tot[c] = t
    print(f"\n{c}: chip {t:.0f} mW  (always-on base {BASE - KILLER_IDLE:.1f} mW + active)")
    for k, v in sorted(items.items(), key=lambda kv: -kv[1]): print(f"   {v:7.1f}  {k}")
# 4K video with MFX decoding into a Kache ring (2DKR r14: 6.1 mWh/h, writes ~3 mW)
print(f"\nCPU lines: browse {CPU_BROWSE:.1f} (heavy {CPU_BROWSE_HEAVY:.1f}), video {CPU_VIDEO:.1f}, call {CPU_CALL:.1f} mW")
print(f"Browse, heavy pages: chip {tot['Browse (4K, 120 Hz, 8% damage)'] - CPU_BROWSE + CPU_BROWSE_HEAVY:.0f} mW")
kr = tot["4K60 video in a window, 1 h"] - 17 - 13.4 + 6.1 + 3.0
print(f"\n4K video with the Kache ring: chip {kr:.0f} mW")

# Battery-life check (system). ASSUMPTIONS: 70 Wh laptop battery, 90% conversion,
# rest of platform (SSD idle, sensors, PMIC housekeeping) 0.1 W, camera module 0.3 W in calls.
BATT, EFF, REST, CAM = 70, 0.9, 0.10, 0.30
print("\nRuntime (h) for panel power 0.5 / 1.0 / 2.0 W:")
for c, t in list(tot.items()) + [("4K video, Kache ring", kr)]:
    row = []
    for panel in (0.5, 1.0, 2.0):
        sysW = (t/1e3 + panel + REST + (CAM if "call" in c else 0)) / EFF
        row.append(f"{BATT/sysW:5.1f}")
    print(f"   {c:38s} {' / '.join(row)}")
# Phone reference (real-world, to verify): ~20 Wh battery, ~37-39 h claimed video => ~0.5 W system
print("\nPhone reference: 20 Wh / 38 h = %.2f W average system power (video)" % (20/38))
print("Laptop system power for 38 h on 70 Wh: %.2f W" % (70/38))

print("\nWi-Fi lines (mW) at 20 uJ / 100 uJ per wake:")
for k,(m,sp) in WIFI.items(): print(f"   {k:6s} {wifi(m,sp):5.1f} / {wifi(m,sp,100e-6):5.1f}")

# Display-owned panel figures (Display PR 624, 16" panel, W): office 200 nits 4K 0.47; video 24 fps 300 nits 8K 0.43
# (no 4K video figure given; 8K used as stand-in); 14" about 20% lower.
PANEL16 = {"Browse (4K, 120 Hz, 8% damage)": 0.47, "4K60 video in a window, 1 h": 0.43, "Video call, 1080p30 both ways": 0.47}
print("\nHeadline hours per use, Display panel figures, 70 Wh (16\" / 14\"):")
allc = dict(tot); allc["4K video, Kache ring"] = kr
for c, t in allc.items():
    pnl = PANEL16.get(c, 0.43)
    out = []
    for scale in (1.0, 0.8):
        sysW = (t/1e3 + pnl*scale + REST + (CAM if "call" in c else 0)) / EFF
        out.append(f"{BATT/sysW:5.1f} h ({sysW:.2f} W)")
    print(f"   {c:38s} panel {pnl:.2f} W: " + " / ".join(out))

# Round 4e: itemised system lines (non-chip, non-panel). All ASSUMPTIONS unless noted.
SYS = {
 "SSD, NVMe low-power state with occasional reads (A)": 10,
 "Embedded controller, touchpad, keyboard scan (A)": 15,
 "Sensors: lid, accelerometer, ambient light (A)": 2,
 "USB-PD controller, board leakage, clocks (A)": 10,
 "Keyboard backlight (off; +150 mW if on) (A)": 0,
 "Fan (off: fanless at these powers) (A)": 0,
}
CAM_MW = 300          # camera module in calls (A; IPU r3 sensor anchors 3-8 nJ/px)
SPK_EXTRA = 16 - 3.2  # speakers instead of headphones (Klangkerne r10: ~16 mW total vs 3.2 headphones)
EFF2 = 0.90           # PMIC + battery path efficiency (A); loss shown as a line
rest = sum(SYS.values())
print(f"\nSystem lines sum {rest} mW; camera in calls {CAM_MW} mW; speakers add {SPK_EXTRA:.1f} mW")
print("\nRuntime (h), Display panels, itemised system lines:")
print(f"   {'use':38s} {'16in70':>7s} {'14in70':>7s} {'16in99':>7s} {'14in99':>7s}   load16/14 W   PMIC loss16 mW")
for c, t in allc.items():
    pnl = PANEL16.get(c, 0.43); extra = CAM_MW if "call" in c else 0
    res = []
    for B in (70, 99):
        for sc in (1.0, 0.8):
            load = t + pnl*sc*1e3 + rest + extra
            res.append(B/((load/1e3)/EFF2))
    l16 = t + pnl*1e3 + rest + extra; l14 = t + pnl*0.8e3 + rest + extra
    print(f"   {c:38s} {res[0]:7.0f} {res[1]:7.0f} {res[2]:7.0f} {res[3]:7.0f}   {l16/1e3:.2f}/{l14/1e3:.2f}      {l16*(1/EFF2-1):.0f}")
bl = {c: round(70/(((t + PANEL16.get(c,0.43)*1e3 + rest + (CAM_MW if 'call' in c else 0) + 150)/1e3)/EFF2)) for c, t in allc.items()}
sp = {c: round(70/(((t + PANEL16.get(c,0.43)*1e3 + rest + (CAM_MW if 'call' in c else 0) + SPK_EXTRA)/1e3)/EFF2)) for c, t in allc.items() if 'Browse' not in c}
print("16in 70 Wh, keyboard backlight on:", bl)
print("16in 70 Wh, speakers instead of headphones:", sp)

# Round 4f: Media round 5 cuts (PR 639). Column A = no V1 change (default). Column B = Francis options (V1 change).
# MFX ROUND5-4K60-CUT: M1 lanes at 0.65 V -> 4K60 decode 93 mW (no V1 change); M2 2021-precedent lanes + M1 -> 45 mW
# (V1 CHANGE: 8K120 peak 1.0 -> ~0.48 W). Reference reads were missing from the ledger: 3.0 GB/s, 29 mW from ZAM at
# 1.2 pJ/bit; M4 Kache-resident references with lossless compression 5.7 mW (no V1 change; compression -40% is A).
# BionzXR ROUND5-CALL-ENCODE-CUT: B1 one core at 0.25 V + B2 call preset -> 1080p30 encode 31 mW (no V1 change).
# The same M1/M2 ratios are applied to the call's 1080p30 decode (A).
M1 = 93/mW(MFX, px4k60); M2 = 45/mW(MFX, px4k60)
REF_ZAM, REF_KACHE = 29.0, 5.7
BXR_CALL = 31.0
v, c_ = tot["4K60 video in a window, 1 h"], tot["Video call, 1080p30 both ways"]
dec4k, dec1080, enc = mW(MFX, px4k60), mW(MFX, px1080p30), mW(BXR, px1080p30)
r4f = {
 "4K video, ZAM frames":      (v - dec4k + dec4k*M1 + REF_ZAM,   v - dec4k + dec4k*M2 + REF_ZAM),
 "4K video, Kache ring + M4": (kr - dec4k + dec4k*M1 + REF_KACHE, kr - dec4k + dec4k*M2 + REF_KACHE),
 "Video call":                (c_ - enc + BXR_CALL - dec1080 + dec1080*M1, c_ - enc + BXR_CALL - dec1080 + dec1080*M2),
}
print("\nRound 4f chip mW, A no V1 change / B Francis options:")
for k, (a, b) in r4f.items(): print(f"   {k:28s} {a:6.0f} / {b:6.0f}")
# Display round 10 (PR 650) adds a 4K video panel figure: 0.40 W on the routes (16"), replacing the 8K 0.43 stand-in.
PANEL_R10 = {"browse": 0.47, "video": 0.40, "call": 0.47}
b0 = tot["Browse (4K, 120 Hz, 8% damage)"]; r4f = {"Browse": (b0, b0), **r4f}
print("Round 4f runtime (h), 16in70 / 14in70 / 16in99 / 14in99, column A then B:")
for k, ab in r4f.items():
    kind = "call" if "call" in k else ("video" if "video" in k else "browse")
    pnl = PANEL_R10[kind]; extra = CAM_MW if kind == "call" else 0
    for lab, t in zip("AB", ab):
        res = [B/(((t + pnl*sc*1e3 + rest + extra)/1e3)/EFF2) for B in (70, 99) for sc in (1.0, 0.8)]
        print(f"   {k:28s} {lab}: " + " / ".join(f"{x:.0f}" for x in res))

# Round 4g: Media round 8 call path (IPU ROUND8-CALL-PATH-30MW, PR 673) and a sourced camera module.
# Call path (camera link receiver 3.9 + ISP + LPNPU segmentation + BionzXR ROI encode): 19.8 mW at 0.25 V, 14.1 at 0.20 V.
# It replaces IPU 37.3 + BionzXR 31 (round 4f column A). Same-die handoff (C5): ZAM frame traffic 5 -> 1 mW.
# Camera module: OmniVision OV02C product brief, 82.2 mW active (1080p60 figure, an upper bound for 1080p30), replaces 300 (A).
CALL_PATH = {"0.25 V": 19.8, "0.20 V": 14.1}
CAM_OV02C = 82.2
callA = r4f["Video call"][0]
print("\nRound 4g call (chip mW; runtime h 16in70 / 14in70 / 16in99 / 14in99):")
for lab, cp in CALL_PATH.items():
    t = callA - mW(IPU, px1080p30) - BXR_CALL + cp - 5 + 1
    for cam_lab, cam in (("ledger camera 300", CAM_MW), ("OV02C 82.2", CAM_OV02C)):
        res = [B/(((t + 0.47*sc*1e3 + rest + cam)/1e3)/EFF2) for B in (70, 99) for sc in (1.0, 0.8)]
        print(f"   {lab}, {cam_lab:18s} chip {t:5.1f}: " + " / ".join(f"{x:.0f}" for x in res))

# Round 4h: rebase on the round 3h deep idle and itemise the whole laptop.
# Base: U7 deep idle at 40 C = 8.6 mW (IDLE-LEDGER round 3h), of which Killer chip 1 idle 1.5 is re-added by the Wi-Fi line.
# Wi-Fi wake energy: Killer round 4 s2.2 EST ~60 uJ per TWT wake (Rx ~40 mW x 1.5 ms) replaces the 20 uJ assumption.
# Klangkerne Trickle on headphones: ~1.25 mW (round 11, K22 + K23) replaces 3.2 (round 10). Call mics stay 1.5.
BASE_3H, KILLER_3H, E_WAKE_K4, TRICKLE_11 = 8.6, 1.5, 60e-6, 1.25
def wifi_h(mbps, sp): return KILLER_3H + mbps*1e6*E_BIT*1e3 + sp*E_WAKE_K4*1e3
base_h = BASE_3H - KILLER_3H
chip_items = {
 "Browse": {
   "Always-on base (deep idle, Killer idle moved to the Wi-Fi line)": base_h,
   "Arctic Wolf LPE, 10% duty + one page load a minute": CPU_BROWSE,
   "Wi-Fi, 2 Mb/s, 50 wakes/s": wifi_h(*WIFI["browse"]),
   "ZAM page traffic": 9.6,
   "2D Kanvas compose": 13 - 5 + 0.26,
   "Display tile + link, partial 120 Hz": 5,
 },
 "4K video (Kache ring)": {
   "Always-on base": base_h,
   "MFX AV1 decode 4K60, M1": 93,
   "Arctic Wolf LPE, 8% duty": CPU_VIDEO,
   "Wi-Fi, 25 Mb/s, 10 wakes/s": wifi_h(*WIFI["video"]),
   "2D Kanvas compose from Kache ring": 6.1,
   "MFX reference reads from Kache, M4": REF_KACHE,
   "MFX frame writes to Kache ring": 3.0,
   "Display tile + link, 60 Hz window": 10,
   "Klangkerne Trickle, headphones": TRICKLE_11,
 },
 "Video call": {
   "Always-on base": base_h,
   "Arctic Wolf LPE, 40% duty (WebRTC)": CPU_CALL,
   "Call path: camera link Rx + ISP + segmentation + ROI encode (0.25 V)": 19.8,
   "MFX decode 1080p30, M1": dec1080*M1,
   "Wi-Fi, 8 Mb/s, 100 wakes/s": wifi_h(*WIFI["call"]),
   "2D Kanvas compose, call window": 10,
   "Display tile + link": 8,
   "Klangkerne Trickle + meeting mics": TRICKLE_11 + 1.5,
   "GNA echo and noise suppression": 2,
   "ZAM frame traffic (same-die handoff)": 1,
 },
}
PANEL_H = {"Browse": 0.47, "4K video (Kache ring)": 0.40, "Video call": 0.47}
CAM_H = {"Video call": CAM_OV02C}
print("\nRound 4h chip (mW):", {k: round(sum(v.values()), 1) for k, v in chip_items.items()})
H4 = {}
for k, items in chip_items.items():
    chip = sum(items.values())
    for size, sc in (("16in", 1.0), ("14in", 0.8)):
        for B in (70, 99):
            panel = PANEL_H[k]*sc*1e3
            load = chip + panel + rest + CAM_H.get(k, 0)
            wall = load/EFF2
            H4[(k, size, B)] = (B/(wall/1e3), chip, panel, load, wall)
print("Round 4h runtime (h) 16in70 / 14in70 / 16in99 / 14in99:")
for k in chip_items:
    print(f"   {k:24s}", " / ".join(f"{H4[(k,s,B)][0]:.0f}" for s, B in (("16in",70),("14in",70),("16in",99),("14in",99))))
def itemise(k, size, B):
    h, chip, panel, load, wall = H4[(k, size, B)]
    print(f"\nItemised whole laptop: {k}, {size}, {B} Wh -> {h:.0f} h, {wall:.0f} mW from the battery")
    rows = [("Panel (Display round 10)", panel), ("Chip (itemised below)", chip)]
    rows += [(n, v) for n, v in SYS.items() if v] + ([("Camera module, OV02C", CAM_H[k])] if k in CAM_H else [])
    rows += [("PMIC + battery path loss (10%)", wall - load)]
    for n, v in rows: print(f"   {v:7.1f}  {100*v/wall:5.1f}%  {n}")
    for n, v in sorted(chip_items[k].items(), key=lambda kv: -kv[1]): print(f"        {v:6.1f}  {n}")
for args in (("Browse", "14in", 99), ("Video call", "14in", 99), ("Browse", "16in", 70), ("4K video (Kache ring)", "16in", 70), ("Video call", "16in", 70)):
    itemise(*args)

# Round 4i: panel lines tied to Display V2 (README round 10 table, 16" and 14" rows, routes; PR 650).
# Display rows include their own refresh assumption: office = refresh on demand at ~3 full frames/s (P1),
# video = 24 fps full screen. 4K SDR full frame = 373 uJ (Display SUMMARY, 15 pJ x 3 writes). Here the refresh
# part is swapped for each use's own damage rate; light + electronics stay as Display gives them.
FRAME4K = 373e-6   # J per full 4K SDR frame
DISP = {"browse": dict(row="4K, office, light documents, 200 nits", p16=0.47, p14=0.37, disp_fps=3.0, use_fps=120*0.08),
        "video":  dict(row="4K, full-screen video 24 fps, 300 nits", p16=0.40, p14=0.32, disp_fps=24.0, use_fps=60.0),
        "call":   dict(row="4K, office, light documents, 200 nits", p16=0.47, p14=0.37, disp_fps=3.0, use_fps=30*0.25)}
def panel_mW(kind, size):
    d = DISP[kind]; p = d["p16"] if size == "16in" else d["p14"]
    return p*1e3 - d["disp_fps"]*FRAME4K*1e3 + d["use_fps"]*FRAME4K*1e3
KIND = {"Browse": "browse", "4K video (Kache ring)": "video", "Video call": "call"}
print("\nRound 4i panel (mW) and runtime (h) 16in70 / 14in70 / 16in99 / 14in99:")
for k, items in chip_items.items():
    chip = sum(items.values()); kd = KIND[k]
    res = []
    for size, B in (("16in", 70), ("14in", 70), ("16in", 99), ("14in", 99)):
        load = chip + panel_mW(kd, size) + rest + CAM_H.get(k, 0)
        res.append(B/((load/1e3)/EFF2))
    rf = DISP[kd]["use_fps"]*FRAME4K*1e3
    print(f"   {k:24s} panel16 {panel_mW(kd,'16in'):6.1f} (refresh {rf:4.1f}, light+electronics {panel_mW(kd,'16in')-rf:6.1f}) panel14 {panel_mW(kd,'14in'):6.1f}: " + " / ".join(f"{x:.0f}" for x in res))
# Static page (reading, 0 Hz): Display static row 0.47 W at 200 nits is all light; refresh side ~41 uW (D11).
# Ambient (D44, 16" office, routes): 100 nits 0.21, 200 nits 0.42, 350 nits 0.74 W light.
for nits, light in ((100, 0.21), (200, 0.42), (350, 0.74)):
    chip = sum(chip_items["Browse"].values())
    load = chip + (light + 0.05)*1e3 + rest
    print(f"   browse 16in 70 Wh at {nits} nits (D44 light {light} W + 0.05 W electronics): {70/((load/1e3)/EFF2):.0f} h")

# Round 4j: ZAM M1 adopted (Francis, Dec 18). The U7 deep-idle base moves 8.6 -> 8.5 mW (IDLE-LEDGER round 3j:
# ZAM idle 3.4 -> 3.3 mW at 40 C). M1 leaves ZAM timings and access energy alone (ZAM round 8 s4), so the traffic lines
# stay. Re-run of the round 4i runtimes with the new base:
BASE_3J = 8.5
print("\nRound 4j runtime with ZAM M1 (h) 16in70 / 14in70 / 16in99 / 14in99, chip mW:")
for k, items in chip_items.items():
    chip = sum(items.values()) - BASE_3H + BASE_3J; kd = KIND[k]
    res = [B/(((chip + panel_mW(kd, s) + rest + CAM_H.get(k, 0))/1e3)/EFF2) for s, B in (("16in",70),("14in",70),("16in",99),("14in",99))]
    print(f"   {k:24s} chip {chip:6.1f}: " + " / ".join(f"{x:.2f}" for x in res))
