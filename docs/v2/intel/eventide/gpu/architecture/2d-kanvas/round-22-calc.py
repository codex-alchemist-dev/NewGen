"""Round 22: the V2 figures redone per family from the V1 SKU pages (Francis rejected the pitches that assumed ZAM/Kache everywhere).
V1 SKU facts used (Intel/Eventide/SKU/*, Dec 18 2026):
  Atom 500 (A) / Atom Ultra 500 (P): LPDDR6X on-package, NO ZAM, NO Kache Kore ("phone-scale package has no room for the bLLC
     interposer"), ~8 MB SRAM (LP Island L3 8 MB), LP Island present, display max 5,120x2,880 @ 240 Hz x 2.
  Core 500 (C): ZAM + Kache Kore 0.5-3 GB, LP Island only, 5K240 x 2.
  Core i500 (I): DDR6 off-package (no ZAM), Kache Kore 1-4 GB, NO LP Island, NO NPU, 5K240 x 2.
  Core Ultra 500 (U): ZAM (+ optional DDR6), Kache Kore 2-4 GB, 5K240 x 2.
  Xeon 500: X7 ZAM + Kache 3 GB, 7,680x4,320 @ 480 Hz x 4; X9 Kache 4 GB, 15,360x9,600 @ 1,200 Hz x 6.
Memory energy (assumptions, labelled): Kache 0.4 pJ/bit, ZAM 1.8 (as before), LPDDR6X on-package 3.5, DDR6 off-package 10
(LPDDR ~1/3 of DDR5 power per Micron's data-centre brief). Druid and 2DKR always use the same memory on a given part."""
HOP, B = 0.0097e-12, 12
PJ_V2, PJ_D = 5.6e-12, 142e-12
K_LEAK_W, K_RATE, K_WAKE = 0.005*(2.45+0.9+2*0.35), 10e9, 20e-9
D_AWAKE, D_RATE, D_WAKE, D_RES = 3.0, 20e9, 0.5e-6, 3.7e-3
MEM = {"Kache": 0.4e-12, "ZAM": 1.8e-12, "LPDDR6X": 3.5e-12, "DDR6": 10e-12}
# family: (compose memory, kache GB min, panel for the day (w,h), day refresh scale, max display (w,h,hz), retained mW)
FAM = {
 "Atom / Atom Ultra": ("LPDDR6X", 0,   (1440, 3120), (5120, 2880, 240), 0.26e-3 + 0.30e-3),  # + 2 MB LP-L3 glyph partition at 0.15 mW/MB
 "Core 500":          ("Kache",   0.5, (3840, 2160), (5120, 2880, 240), 0.26e-3),
 "Core i500":         ("Kache",   1.0, (3840, 2160), (5120, 2880, 240), 0.05e-3),            # no LP Island: state parked in Kache + 14A-E keeper
 "Core Ultra 500":    ("Kache",   2.0, (3840, 2160), (5120, 2880, 240), 0.26e-3),
 "Xeon X7":           ("Kache",   3.0, (3840, 2160), (7680, 4320, 480), 0.26e-3),
 "Xeon X9":           ("Kache",   4.0, (15360, 9600), (15360, 9600, 1200), 0.26e-3),
}
def mem(px, l, hz, d, r, m): return px*l*d*hz*B/r*8*m + px*d*hz*B*8*HOP
def v2(px, l, hz, d, r, ex, m, ret):
    lp = px*l*d
    return hz*(lp*PJ_V2 + K_LEAK_W*lp/K_RATE + K_WAKE) + ret + mem(px, l, hz, d, r, m) + ex
def druid(px, l, hz, d, r, ex, m):
    lp = px*l*d
    return hz*(max(lp*PJ_D, D_AWAKE*lp/D_RATE) + D_WAKE) + mem(px, l, hz, d, r, m) + px*d*B*2*8*m*hz + ex + D_RES
def panel(px, hz, d): return px*d*hz*(10*4e-12 + 45e-12)
day = {'browse': (4, 120, 0.08, 3.3, 3), 'office': (3, 40, 0.01, 3.3, 3), 'video': (3, 48, 0.5, 3.3, 2)}
print("== 1. Desktop day, 8 h, same mix as round 17, each family on its own memory and panel (Wh)")
rows = {}
for f, (mname, kgb, (w, h), mx, ret) in FAM.items():
    m = MEM[mname]; px = w*h
    t = {'k': 0, 'd': 0, 'p': 0}
    for n, (l, hz, d, r, hh) in day.items():
        ex = px*0.5*1.875*24*8*m if n == 'video' else 0
        t['k'] += v2(px, l, hz, d, r, ex, m, ret)*hh; t['d'] += druid(px, l, hz, d, r, ex, m)*hh; t['p'] += panel(px, hz, d)*hh
    rows[f] = t
    print(f"  {f:18} {w}x{h} on {mname:7}: 2DKR {t['k']:.3f} | Druid {t['d']:.3f} | panel {t['p']:.3f} -> compositor only {t['d']/t['k']:.1f}x, system {(t['d']+t['p'])/(t['k']+t['p']):.1f}x")
print("\n== 2. Strict worst (worst measured real frame 5.67:1, 4 full layers, every tile changing) at each family's max display")
for f, (mname, kgb, _, (w, h, hz), ret) in FAM.items():
    px = w*h; pj = 15*(1-0.30)*0.91
    rs = px*4*B/5.67/1e9                  # read set GB
    for rate, tag in ((60, "60 Hz content"), (hz, f"{hz} Hz, every frame new")):
        rd = rs*rate
        if mname == "LPDDR6X": mm = rd*8*MEM["LPDDR6X"]*1e9
        else:
            fk = min(1, kgb/rs); main = MEM["DDR6"] if f == "Core i500" else MEM["ZAM"]
            mm = rd*8*(fk*MEM["Kache"] + (1-fk)*main)*1e9
        lg = px*4*rate*pj*1e-12; lk = px*rate*B*8*HOP
        print(f"  {f:18} {w}x{h} {tag:26}: read set {rs*1e3:6.0f} MB, {rd:6.1f} GB/s -> {mm+lg+lk:6.2f} W")
print("  Atom on its phone panel 1440x3120 @ 120 Hz: ", end="")
px = 1440*3120; rs = px*4*B/5.67; rd = rs*120
print(f"read {rd/1e9:.1f} GB/s -> {rd*8*3.5e-12 + px*4*120*15*0.7*0.91e-12 + px*120*B*8*HOP:.2f} W")
print("\n== 3. Video hour (4K or panel-native source in a window covering 44% of the screen), system, Druid warm-cut vs HWTD policy")
for f, (mname, kgb, (w, h), mx, ret) in FAM.items():
    if f == "Xeon X9": continue
    m = MEM[mname] if mname == "LPDDR6X" else MEM["Kache"]
    src = min(w*h, 3840*2160); win = 0.444*w*h
    for fps in (60, 24):
        shared = src*1.875*8*m*fps + win*1.875*8*m*fps + win*10*4e-12*fps + win*45e-12*fps
        ctl = 0.2*(0.12*win*10*(5.6e-12+8e-12) + 10*20e-9)
        dctl = 0.2*(0.12*win*10*142e-12 + 10*(0.5e-6+4*39e-9+0.1e-6))
        k = shared + ctl + ret + 0.05e-3
        dw = shared + dctl + 3.7e-3; dp = shared + dctl + 0.2*3.7e-3 + 0.8*0.05e-3
        print(f"  {f:18} {fps} fps: shared {shared*1e3:5.2f} mW | 2DKR system {k*1e3:5.2f} | Druid warm-cut {dw/k:.2f}x, HWTD policy {dp/k:.2f}x")
print("\n== 4. Scroll per frame, family max display, 2 screens/s, plane path (no Panel Scroll Store) vs Druid, system (uJ)")
for f, (mname, kgb, _, (w, h, hz), ret) in FAM.items():
    px = w*h; m = MEM[mname] if mname == "LPDDR6X" else MEM["Kache"]
    rows = 2*h/hz
    drive = px*45e-12; link = px*10*4e-12
    plane = px*1.2*5.6e-12 + px*1.2*12/5*8*m + px*12*8*HOP + w*rows*(8e-12+5.6e-12+12/5*8*m)
    dru = px*2*142e-12 + D_WAKE + px*B*2*8*m + px*2*B/5*8*m
    print(f"  {f:18} {hz:4} Hz: 2DKR plane {(plane+link+drive)*1e6:6.0f} | Druid {(dru+link+drive)*1e6:6.0f} -> {(dru+link+drive)/(plane+link+drive):.1f}x; drive {drive*1e6:.0f}")
print("\n== 5. Typing, input to photon at the caret (ms): echo/app path use Event Scan (on-demand block, needs a hot-standby panel);")
print("   beam racing only waits for the scan: mean T/2 + lead, plus input 0.1 ms")
for f, (mname, kgb, _, (w, h, hz), ret) in FAM.items():
    wake = 0.017 if f == "Core i500" else 0.0          # i500: 2DKR state restored from Kache (cold wake up to ~17 us)
    T = 1000/hz
    print(f"  {f:18} {hz:4} Hz: echo {0.14+wake:.2f} | app path {0.29+wake:.2f} | beam racing only {0.1+T/2+0.0074+wake:.2f}")
