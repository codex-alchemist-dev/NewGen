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
mW = lambda j_per_px, pxs: j_per_px*pxs*1e3

cases = {
 "Browse (4K, 120 Hz, 8% damage)": {
   "2D Kanvas compose (r12 browse 13 mW, retained part cut to 0.26 by r13)": 13 - 5 + 0.26,
   "Display tile + link, partial 120 Hz (A)": 5,
   "Arctic Wolf LPE, 10% duty at 0.15 W + one page load/min (A)": CPU_BROWSE,
   "Wi-Fi, light page traffic (A)": 20,
   "ZAM traffic for page data, ~1 GB/s at 1.2 pJ/bit (A)": 9.6,
 },
 "4K60 video in a window, 1 h": {
   "2D Kanvas compose + source read from ZAM (2DKR r14: 17 mWh/h)": 17,
   "MFX AV1 decode, 4K60 at 0.25 nJ/px (MFX r1)": mW(MFX, px4k60),
   "MFX frame writes to ZAM (A, same as the read, 13.4 mW)": 13.4,
   "Display tile + link, 60 Hz window (A)": 10,
   "Arctic Wolf LPE, 8% duty at 0.15 W (A)": CPU_VIDEO,
   "Wi-Fi, ~25 Mb/s stream (A)": 33,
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
   "Wi-Fi, ~4 Mb/s both ways, restricted TWT (A)": 30,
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
