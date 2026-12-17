"""Round 12: fair baselines. Francis (Dec 17): HWTD power-cuts Druid whenever no 3D work is queued.
Baselines: (a) Druid cut and woken per frame (wake + restore + dynamic), (b) V1 2DKR (full-frame recompose, no K1/L5).
Plus sub-1 ms typing at 1,000 Hz with a latency waterfall."""
ZAM,KACHE,LINK=1.8,0.4,0.0097; B=12
# ---- per-unit models ----
PJ_V2=5.6          # V2 2DKR pJ/layer-px with L5 (round 6/7)
PJ_V1=25.0         # V1 2DKR: "~0.8W" peak at 16 layers 8K60 = 31.9 G layer-px/s -> 25 pJ/layer-px all-in
PJ_D=142.0         # Druid dynamic pJ/layer-px (round 6 breakdown)
# Same rule for both units: HWTD cuts each one between frames when it has no work (Francis, Dec 17).
P_RET_14=0.005     # W, 2DKR always-on retained part (command ring, damage table, scan-counter link) on 14A-E (estimate)
P_RET_06=0.002     # W, same on 06E (Q5 split)
P_K_AWAKE=0.08     # W, 2DKR leakage+clock while composing (V1 "<0.1W" used as its awake static)
R_K=10e9           # layer-px/s per Kanvas Core (round 2)
E_K_WAKE=16*3e-9*0.65**2   # 2DKR rail recharge, ~16 mm2 at 14A-E 0.65 V; state lives in the retained part, no restore
STATIC_2DKR=P_RET_14
# Druid wake per frame: rail recharge C*V^2 + context restore + hold before cut, at its V1 active level
DRUID_MM2=23.0     # D390 render box 5.0 x 4.6 mm (tile-sizes.js)
C_PER_MM2=3e-9     # gated capacitance incl. decap, F/mm^2 (range 1-5 nF)
V06=0.45           # 06E rail
P_AWAKE=3.0        # V1 "3W sustained active floor" = awake power at minimum clock
T_RESTORE=5e-6     # context/state restore after a rail cut (range 2-20 us); power-gate itself "<1 us" (V1)
T_HOLD=10e-6       # HWTD hold before re-cut
R_D=20e9           # Druid composition rate, layer-px/s (memory-bound estimate; range 10-40 G)
E_RAIL=DRUID_MM2*C_PER_MM2*V06**2
E_WAKE=E_RAIL+P_AWAKE*(T_RESTORE+T_HOLD)

def mem_link(px,layers,hz,dmg,ratio):
    return (px*layers*B/ratio*hz*dmg)*8*KACHE*1e-12 + px*hz*dmg*B*8*LINK*1e-12

def kanvas(lp_frame,pj,hz,ret):
    return hz*(lp_frame*pj*1e-12 + P_K_AWAKE*lp_frame/R_K + E_K_WAKE) + ret
def v2(px,l,hz,d,r,extra=0,ret=P_RET_14):  return kanvas(px*l*d,PJ_V2,hz,ret) + mem_link(px,l,hz,d,r) + extra*8*KACHE*1e-12
def v1(px,l,hz,d,r,extra=0):  # V1 recomposes the whole frame on any change (no K1/L5); 2:1 storage compression assumed
    return kanvas(px*l,PJ_V1,hz,P_RET_14) + mem_link(px,l,hz,1.0,2.0) + extra*8*KACHE*1e-12
def druid(px,l,hz,d,r,extra=0):
    lp=px*l*d                                   # layer-px per frame
    dyn=lp*PJ_D*1e-12
    # Druid awake power covers its dynamic while composing (20 G/s x 142 pJ = 2.84 W ~ the 3 W floor), so energy/frame = max(dyn, P_AWAKE*t) + wake
    e_frame=max(dyn, P_AWAKE*lp/R_D) + E_WAKE
    out_rw=px*d*B*2*8*KACHE*1e-12*hz            # writes composed output, Display reads it back
    return e_frame*hz + mem_link(px,l,hz,d,r) + out_rw + extra*8*KACHE*1e-12

print(f"Druid wake per frame: rail C*V^2 {E_RAIL*1e9:.0f} nJ + restore/hold {P_AWAKE*(T_RESTORE+T_HOLD)*1e6:.0f} uJ = {E_WAKE*1e6:.1f} uJ")
res={'4K':3840*2160,'16K':16384*9600}
day={'browse':(4,120,0.08,3.3,3),'office':(3,40,0.01,3.3,3),'video':(3,48,0.5,3.3,2)}
out={}
for rn,px in res.items():
    print(f"== {rn}  (mW per activity, then 8-hour Wh)")
    t={'V2 2DKR':0,'V2 split':0,'V1 2DKR':0,'Druid cut/frame':0}
    for n,(l,hz,d,r,h) in day.items():
        ex=px*0.5*1.875*24 if n=='video' else 0
        w={'V2 2DKR':v2(px,l,hz,d,r,ex),'V2 split':v2(px,l,hz,d,r,ex,P_RET_06)-px*l*d*hz*PJ_V2*(1-0.45)*1e-12,'V1 2DKR':v1(px,l,hz,d,r,ex),'Druid cut/frame':druid(px,l,hz,d,r,ex)}
        for k in t: t[k]+=w[k]*h
        print(f"  {n:7}"+"".join(f"  {k} {w[k]*1e3:7.0f}" for k in w))
    print("  day   "+"".join(f"  {k} {t[k]:.2f} Wh" for k in t))
    out[rn]=t
    print(f"  Druid / V2 = {t['Druid cut/frame']/t['V2 2DKR']:.1f}x ; V1 / V2 = {t['V1 2DKR']/t['V2 2DKR']:.1f}x")

print("\n== Page load, first byte -> final pixel (round 11 workload; 13 pages; display work only)")
SCR=3840*2160; PAINTS=8; DMG=0.5; L=4; LOAD=1.5
v2_dyn=2.15e-3                                     # round 11 measured-glyph total (mean page)
v1_dyn=v2_dyn - PAINTS*DMG*SCR*L*15e-12 + PAINTS*SCR*L*PJ_V1*1e-12   # V1 recomposes the full frame per paint
d_dyn=22.5e-3; lp=DMG*SCR*L
d_tot=d_dyn + PAINTS*(E_WAKE + max(0,P_AWAKE*lp/R_D - lp*PJ_D*1e-12))
k_aw=lambda lpf: PAINTS*(P_K_AWAKE*lpf/R_K + E_K_WAKE)
rows=[("V2 2DKR",v2_dyn+k_aw(lp),P_RET_14),("V2 2DKR, Q5 split",v2_dyn*0.45+k_aw(lp)*0.39,P_RET_06),
      ("V1 2DKR",v1_dyn+k_aw(SCR*L),P_RET_14),("Druid cut/frame",d_tot,0)]
for name,e,ret in rows:
    print(f"  {name:20} work+wake {e*1e3:6.2f} mJ   + retained part over {LOAD}s {ret*LOAD*1e3:5.1f} mJ   = {(e+ret*LOAD)*1e3:6.2f} mJ")

print("\n== Typing at 1,000 Hz, chip side, beam racing: waterfall (us)")
W=[("HID report into the I/O tile (8 kHz poll, avg)",62.5),
   ("Input path to the CPU (direct, no OS stack): I/O tile -> HWTD -> LPE",35),
   ("App handles the key + issues a glyph run (text editor fast path)",150),
   ("Glyph: cache hit 0.05 / cold raster 0.05 + 1 tile blend",1),
   ("Command to 2DKR over FOveros 2.0 + damage-group commit",2),
   ("Compose lead (band ahead of the beam, 4K1000)",7.4),
   ("Beam reaches the caret row: mean T/2 + lead-window miss",500+7.4*0+0),
]
t=0
for n,v in W: t+=v; print(f"  {n:72} {v:7.1f}  cum {t:7.1f}")
print(f"  total mean {t:.0f} us = {t/1000:.2f} ms ; best (beam just above row) {t-500:.0f} us ; worst (lead miss) {t+500+7.4:.0f} us")
