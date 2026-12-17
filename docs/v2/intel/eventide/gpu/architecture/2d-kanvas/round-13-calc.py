"""Round 13: speculative echo latency, Event Scan, retained power <= 1 mW, page load > 10x, vector burst leakage."""
import math
print("== 1. Shader warm, bottom-up (replaces the 3 uJ guess)")
ISA_KB, STATE_KB, PJ_BIT = 8, 4, 1.0      # compositor/raster shader code + constants/descriptors per Xe core; L2->L1 refill incl. wires
warm_core_derived = (ISA_KB+STATE_KB)*1024*8*PJ_BIT*1e-12
warm_core = 39e-9      # MEASURED by the Druid thread (PR 565, GPGPU-Sim + AccelWattch): ~39 nJ per core (28-59)
MIN_CORES = 4          # Druid D14: a cut Druid wakes at least 4 cores (one per layer)
print(f"  derived {warm_core_derived*1e9:.0f} nJ/core (round 13) -> measured {warm_core*1e9:.0f} nJ/core (Druid PR 565)")
print(f"  per Xe core woken: {warm_core*1e9:.0f} nJ ; all 20 cores (V2 Druid, D10 Go wide): {20*warm_core*1e6:.2f} uJ  (range 0.5-3 uJ with 0.5-2 pJ/bit and 4-16 KB)")

print("\n== 2. Vector burst vs power-cut Druid, with finer 2DKR gating during the burst")
D_WAKE=0.5e-6; D_PJ=100e-12
LEAK_PER_MM2=0.08/16          # 2DKR awake leakage 0.08 W over ~16 mm2 (1-core part)
ACTIVE_MM2=1.2+2.45+0.9+0.35  # 1 vector engine + 1 Kanvas Core + front end + 1 layer pipe
K_WAKE=20e-9
shapes=[("icon 48 px",1810,5.3e-12,0.12e-6,MIN_CORES),("button 400x96",38400,4.4e-12,3.44e-6,MIN_CORES),("card 1200x800",960000,4.1e-12,94.4e-6,20),("full-screen 4K SVG",3840*2160,4.0e-12,821e-6,20)]
print(f"  {'shape':20}{'Druid total uJ':>15}{'2DKR whole-tile leak':>22}{'ratio':>7}{'2DKR fine-gated':>17}{'leak part':>10}{'ratio':>7}")
for n,px,pj,t,cores in shapes:
    d=D_WAKE+cores*warm_core+D_WAKE*cores/20+px*D_PJ  # wake + warm + hold (break-even, scaled to woken cores) + dynamic
    k_old=K_WAKE+0.08*t+px*pj
    leak=LEAK_PER_MM2*ACTIVE_MM2*t; k_new=K_WAKE+leak+px*pj
    print(f"  {n:20}{d*1e6:>15.2f}{k_old*1e6:>22.3f}{d/k_old:>6.0f}x{k_new*1e6:>17.3f}{leak*1e6:>10.2f}{d/k_new:>6.0f}x")

print("\n== 3. Retained power <= 1 mW (no offload of work)")
items=[("damage table + layer descriptors + ring pointers, 4K: ~16 KB in 06E 0.2 V retention cells (0.15 mW/MB)",16/1024*0.15),
       ("same at 16K: ~170 KB",170/1024*0.15),
       ("always-on micro-core at 0.2 V (wake FSM, HWTD/scan-counter listener), ~0.02 mm2",0.05),
       ("config registers in retention flops (~4 KB)",0.01),
       ("FOveros 2.0 links dark between bands (V1: dark links leak nothing)",0.0),
       ("on-tile glyph cache (0.7 MB): written back to its Kache tier on cut, refilled on demand",0.0),
       ("line buffers: not retained, first band refills from Kache (normal read)",0.0),
       ("retained rail regulator + clock gating overhead",0.2)]
tot4=tot16=0
for n,mw in items:
    print(f"  {mw:6.3f} mW  {n}")
    if '16K' not in n: tot4+=mw
    if '4K:' not in n: tot16+=mw
print(f"  total retained: 4K {tot4:.2f} mW, 16K {tot16:.2f} mW (was ~5 mW on 14A-E, ~2 mW Q5 split)")
# office 4K: 3 layers, 40 Hz, 1% damage, ratio 3.3
px=3840*2160; lp=px*3*0.01
work=40*(lp*5.6e-12 + LEAK_PER_MM2*(2.45+0.9+3*0.35)*lp/10e9 + K_WAKE)
mem=40*(px*3*12/3.3*0.01*8*0.4e-12 + px*0.01*12*8*0.0097e-12)
druid_office=6.0e-3
for ret,nm in [(5e-3,"old 5 mW"),(tot4*1e-3,"new")]:
    k=work+mem+ret; print(f"  office 4K, retained {nm}: 2DKR {k*1e3:.2f} mW vs Druid cut-per-frame 6 mW -> {druid_office/k:.1f}x")

print("\n== 4. Page load > 10x")
SCR=3840*2160; P=8
druid={"fills+paths":3.3,"images":0.25,"text":0.1,"composition (4 layers)":18.8,"wake+warm 8x":8*(D_WAKE*2+20*warm_core)*1e3,"residual 3.7 mW x 1.5 s":5.55}
k_now={"fills+paths":0.14,"images":0.015,"text":0.01,"composition (4 layers, 15 pJ)":1.99,"leakage while composing":1.06,"retained 5 mW x 1.5 s":7.5}
k_new={"fills+paths":0.14,"images":0.015,"text":0.01,"composition (L5 5.6 pJ, L3 pre-flatten -> 2 layers)":0.74/2,"leakage, fine-gated (1 core active)":8*(SCR*0.5*2/10e9)*LEAK_PER_MM2*(2.45+0.9+2*0.35)*1e3,"retained 0.4 mW x 1.5 s":tot4*1.5}
d_l3=dict(druid); d_l3["composition (4 layers)"]=18.8/2
for nm,dct in [("Druid cut per paint",druid),("Druid, also with L3 pre-flatten",d_l3),("2DKR round 12",k_now),("2DKR round 13",k_new)]:
    t=sum(dct.values()); print(f"  {nm:32} total {t:6.2f} mJ   "+"; ".join(f"{k} {v:.2f}" for k,v in dct.items()))
T=lambda d: sum(d.values())
print(f"  ratio: Druid/2DKR13 = {T(druid)/T(k_new):.0f}x ; Druid(L3)/2DKR13 = {T(d_l3)/T(k_new):.0f}x ; was {T(druid)/T(k_now):.1f}x")

print("\n== 5. Typing waterfalls at 1,000 Hz (us), with Display Event Scan (on-demand block update, D14 hot standby)")
EV=30   # Event Scan block update, 10-50 us
wf={"app path, beam racing (round 12)":[("8 kHz poll",62.5),("input -> LPE",35),("app",150),("glyph",1),("commit",2),("lead",7.4),("beam to row",500)],
    "app path + Event Scan":[("8 kHz poll",62.5),("input -> LPE",35),("app",150),("glyph",1),("commit",2),("lead",7.4),("Event Scan block",EV)],
    "speculative echo + Event Scan":[("8 kHz poll",62.5),("input -> 2DKR direct",35),("keymap + glyph from cache",1),("commit",2),("lead",7.4),("Event Scan block",EV)]}
for n,steps in wf.items():
    print(f"  {n:34} total {sum(v for _,v in steps):6.1f} us : "+" + ".join(f"{k} {v}" for k,v in steps))
print("  Event Scan range 10-50 us -> echo total 118-158 us; app path 268-308 us")
