"""Druid V2 round 18: family audit against the V1 SKU pages (skus.json + SKU deep dives), and every figure that depends on memory.
Run: python3 round18.py > results.txt.  Tags: [V1] V1 SKU page, [S] sourced, [C] carried, [A] assumed. All proposed."""
GB = 1e9
print("1. MEMORY AND CACHE BY FAMILY (V1 SKU pages)")
fam = [  # family, dies, memory, peak BW GB/s, pJ/bit, Kache bLLC GB, NPU for the HNPU assist, Druid package/GPU envelope
 ("Atom 500 (A3/A5/A7/A9)", "D310/D330/D360/D390", "LPDDR6X-9800, dual-channel, on-package", 2*24*9800/8/1e3, 3.4, 0,   "no HNPU (LPNPU only)", "package 1-2 W (A3/A5), 2-3 W (A7/A9); Druid 'max ~3W active'"),
 ("Atom Ultra 500 (P3-P9)", "D330/D360/D390/D390", "LPDDR6X-9800, dual-channel, on-package", 2*24*9800/8/1e3, 3.4, 0,   "no HNPU (LPNPU only)", "package 3-7 W base, 5-12 W max"),
 ("Core 500 (C3-C9)",       "D310/D330/D360/D390", "ZAM on-package, 4,125 GB/s aggregate",   4125, 1.2, "0.5-3", "HNPU low-power",     "package 3-9 W base, 5-15 W max"),
 ("Core i500 (I3-I9)",      "D310/D330/D360/D390 (none on F)", "DDR6-9000 / LPDDR6X-9800 dual-channel, off-package", 2*96*9000/8/1e3, 6.0, "1-4", "no NPU at all", "package 14-72 W base"),
 ("Core Ultra 500 (U3-U9)", "D310/D330/D360/D390", "ZAM 4,125 GB/s + optional DDR6",        4125, 1.2, "2-4", "HNPU 256 TOPS",     "package 5-24 W base"),
 ("Core Xeon 500 (X7/X9)",  "D390",                "ZAM 4,125 GB/s + optional DDR6",        4125, 1.2, "3-4", "HNPU 256 TOPS",     "package 34-55 W base"),
]
for f in fam: print(f"   {f[0]:26s} {f[1]:30s} {f[2]:52s} peak {f[3]:7.1f} GB/s, {f[4]} pJ/bit [A], Kache {f[5]} GB, {f[6]}; {f[7]}")
print("   [S] LPDDR6 channel = 24 bit (2x12-bit sub-channels); DDR6 DIMM = 96 bit (JEDEC preview). 'Dual-channel' read literally.")
print("   [A] energy: ZAM 1.2 pJ/bit (V1); LPDDR6X ~3.4 (LPDDR5X ~4.5 less ~25%, JEDEC); DDR6 off-package ~6.\n")

print("2. DRUID TRAFFIC BY FAMILY (Cyberpunk 2077 Ultra 1080p, median band)")
GB_PER_FRAME = 222 / 108.0        # [C] round 3: 222 GB/s at 108 fps after D4 + D1
for name, W, fps in (("D390 at 22 W", 22, 108.0), ("D390 at 8 W", 8, 60.5), ("D390 at 3 W (Atom A9 ceiling)", 3, 22.7), ("D390 at 1.5 W", 1.5, 11.3)):
    bw = GB_PER_FRAME * fps
    print(f"   {name:30s} {bw:6.1f} GB/s | ZAM {bw*8*1.2e-3:4.2f} W | LPDDR6X {bw*8*3.4e-3:4.2f} W ({bw/58.8*100:3.0f}% of Atom peak) | DDR6 {bw*8*6e-3:4.2f} W ({bw/216*100:3.0f}% of i500 peak)")
print("   i500 at 22 W: 222 GB/s > 216 GB/s DDR6 peak (shared with the CPU). Kache bLLC (1-4 GB) must absorb it: at a 50% hit rate [A] DDR6 sees 111 GB/s, 5.3 W.")
print("   Atom: Druid never exceeds ~3 W (V1), so it needs <=47 GB/s of 58.8 GB/s; fine, but 80% of the bus at the ceiling.\n")

print("3. COLD WAKE ON ATOM (no Kache: parking and refill come from LPDDR6X)")
FIRST = 0.40; MLP = 256; EXTRA_NS_LP = 120   # [C] round 17 first instruction; [A] LPDDR6X miss costs ~120 ns over an L2 hit
LP_GBS = 58.8 * 0.889 * 0.5                   # [S] BL24 payload 88.9%; [A] Druid gets half the bus while the CPU runs
for name, mb, frame_ms in (("WebGL canvas", 1.0, 1.0), ("light game", 4.0, 3.0), ("AAA at 3 W", 16.0, 44.0)):
    for slice_mb in (2.0, 16.0):
        rest = max(0.0, mb - slice_mb)
        stream = rest * 2**20 / (LP_GBS * GB) * 1e6
        rate = mb * 2**20 / (frame_ms * 1e-3) * 10
        miss = min(rest * 2**20, rate * stream * 1e-6 * (rest / mb))
        stall = miss / 64 * EXTRA_NS_LP * 1e-3 / MLP
        print(f"   {name:12s} slice {slice_mb:4.0f} MB: stream {stream:7.1f} us, stall {stall:6.1f} us -> first frame +{FIRST+stall:6.1f} us")
E16 = 16 * 2**20 * 8 * 3.4e-12
for T, ret in (("25 C", 1.0e-3), ("85 C", 1.7e-3)):
    print(f"   keep all 16 MB retained (deep-cut {ret*1e3:.1f} mW at {T}) until {E16/(ret-0.05e-3)*1e3:.0f} ms, then drop (refill 16 MB = {E16*1e3:.2f} mJ)")
print("   Proposed Atom policy (D29): no Kache to park in, so keep the WHOLE L2 retained for ~0.5 s (phone ~25 C), then drop.")
print("   Francis: 'power cutting stuff like memory is bad'. A phone frame gap is far below 0.5 s, so games never see a cold L2.\n")

print("4. PHONE BATTERY, casual 3D at 60 fps, Atom Ultra P7/P9 (D390), V1 18.5 Wh pack, now with LPDDR6X traffic")
REST = 0.9 + 0.8          # [C] round 13: display 0.9 W + CPU/modem/other 0.8 W
for name, share, gpu in (("Browser WebGL", 0.01, 0.08), ("Light 3D", 0.03, 0.24), ("Mobile-class 3D", 0.08, 0.64), ("Older AAA at low", 0.15, 1.19)):
    bw = GB_PER_FRAME * share * 60
    mem = bw * 8 * 3.4e-3
    old = 19.4 / (gpu + REST)
    new = 18.5 / (gpu + REST + mem)
    print(f"   {name:18s} GPU {gpu:4.2f} W + LPDDR6X {mem:4.2f} W ({bw:5.1f} GB/s) -> {new:4.1f} h (was {old:4.1f} h at 19.4 Wh, no memory)")
print()
print("5. WHAT CHANGES PER FAMILY")
rows = [
 ("ZAM 256/400 GB/s allocation, ~2.1 W", "Core, Core Ultra, Xeon only", "Atom: LPDDR6X <=47 GB/s; i500: DDR6 behind Kache"),
 ("RT compression into Kache (x1.03)", "Core, i500, Core Ultra, Xeon", "Atom: x1.00 -> 3.91x chain at 22 W (Atom never runs 22 W)"),
 ("D25 Kache parking, D27/D28 cold wake 0.4-3.2 us", "Core, i500, Core Ultra, Xeon", "Atom: D29 whole-L2 retention ~0.5 s; cold drop +~50-160 us"),
 ("HNPU speculative-verify assist", "Core (low-power HNPU), Core Ultra, Xeon", "not on Atom (no HNPU) or i500 (no NPU)"),
 ("Phone battery 6.7-10.9 h", "Atom Ultra", "re-run with LPDDR6X and 18.5 Wh (section 4)"),
 ("Laptop battery 4.7 h (ZAM 1.0 W)", "Core Ultra / Core", "i500 laptops: DDR6 ~2-3 W more; not quoted"),
 ("Low-end curve 7.6 fps/W (GPU tile only)", "all", "Atom package caps: A3/A5 2 W, A7/A9 3 W (V1), not 3-6 W"),
]
for r in rows: print(f"   {r[0]:46s} | holds on: {r[1]:40s} | {r[2]}")

print("\n6. ATOM A3 LOW END RE-RUN (D310, package 1 W base / 2 W max turbo per V1; round 13 wrongly used 3 W)")
FPSW = 7.5      # [C] round 13: D310 below its 3.6 W knee, floor-then-cut, Cyberpunk Ultra 1080p fps per GPU W
for pkg, cpu in ((1.0, 0.4), (2.0, 0.5)):
    gpu = pkg - cpu                     # [A] UHE/LPE CPU share while gaming; LPDDR6X counted outside package power
    fps = FPSW * gpu
    bw = GB_PER_FRAME * fps
    print(f"   package {pkg:.0f} W: GPU ~{gpu:.1f} W -> {fps:4.1f} fps native, ~{fps*1.67:4.1f} with XeSS Quality; "
          f"{bw:4.1f} GB/s LPDDR6X ({bw/58.8*100:2.0f}% of peak), memory {bw*8*3.4e-3:4.2f} W")
print("   Casual 3D on A3 (60 fps): WebGL 0.08, light 3D 0.24, mobile-class 0.64 W fit; older AAA at low (1.19 W) fits only at 2 W turbo.")
print("   Cold wake on A3: same as section 3 (D310 L2 6 MB; whole L2 retained under D29).")
