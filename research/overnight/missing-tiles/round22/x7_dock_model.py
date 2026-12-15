"""Round 22: Xeon 7 579HKX docked workstation day. V1 (SKU/X7-579HKX): Unleashed 1,100 W docked (NOT 2 kW; 2 kW is X9),
Performance 116 W / Balanced 45 W adapter; 2x Elementalist E1080 (33,792 AI TOPS); ZAM 1 TB, 5,500 GB/s (V1); Kache 3 GB; V8 10 GHz.
Kept V2 inputs: ZAM ladder X7 = 6 stacks x ~5.3 TB/s peak (Elementalist targets.md), ~half clock in sustained use; 1.2 pJ/bit + 0.08 fabric.
R11: Si VR chain loss 13.65 % of load vs DrGaN 8.7 % (273 vs 174 W at 2 kW). R4: H1 saves ~18.6 % of ZAM I/O energy.
"""
E=1.28e-12
ZAM_BW=6*5.3e12/2          # ~15.9 TB/s sustained (A: half clock, as kept for X9)
H=dict(render=3.0,build=2.0,serve=3.0,office=4.0,sleep=12.0)
P=dict(render=1100.0,build=400.0,serve=750.0,office=45.0,sleep=0.64+0.5)   # W package (V1 ceilings / A)
ZAM_TBs=dict(render=10e12,build=3e12,serve=ZAM_BW,office=0.3e12,sleep=0)    # traffic (A)
kwh={a:P[a]*H[a]/1000 for a in H}; tot=sum(kwh.values())
L=[f"## X7 579HKX docked day ({', '.join(f'{k} {v} h' for k,v in H.items())})","| Activity | W | kWh | share |","|---|---|---|---|"]
for a in sorted(kwh,key=lambda a:-kwh[a]): L.append(f"| {a} | {P[a]:.0f} | {kwh[a]:.2f} | {kwh[a]/tot*100:.0f}% |")
L.append(f"| **Total package** | | **{tot:.2f}** | |\n")
# --- LLM serving: 70B INT4, batch 32, 8k context per sequence, FP4 paged KV (kept XMX5) ---
W=35e9; B=32; kv_seq=2*80*8*128*0.5*8000; KV=B*kv_seq
K_BW=10e12; C5x=3.2   # Kache ~10 TB/s (floorplan budget); C5 power-matched internal 3.2x (R18, S)
def step(c1=False,c5=False):
    kv=KV*(0.2 if c1 else 1)
    tw=W/(ZAM_BW*(C5x if c5 else 1))
    if c1: return max(tw, kv/K_BW)            # KV from Kache in parallel
    if c5: return max(tw, kv/ZAM_BW)          # weights internal, KV over external I/O in parallel
    return (W+kv)/ZAM_BW
base=step(); L.append(f"LLM serving 70B INT4, batch {B}, 8k ctx: weights {W/1e9:.0f} GB + KV {KV/1e9:.1f} GB per step; ZAM {ZAM_BW/1e12:.1f} TB/s")
rows=[]
for lab,c1,c5 in (("kept XMX5 baseline",0,0),("+C1 eviction + Kache",1,0),("+C5 ZAM-base-die GEMV",0,1),("+C1+C5",1,1)):
    s=step(c1,c5); rows.append((lab,s)); L.append(f"  {lab}: {s*1e3:.2f} ms/step -> {B/s:,.0f} tok/s ({base/s:.1f}x); same tokens cost {kwh['serve']*s/base:.2f} kWh")
L.append("")
D=[]
D.append((-(0.1365-0.087)*sum(kwh[a] for a in ('render','build','serve','office')),'PW2+A4','DrGaN stages in the 48 V on-package chain (R11)'))
zam_kwh=sum(ZAM_TBs[a]*8*E*H[a]/1000 for a in H)
D.append((-0.186*zam_kwh,'H1','ZAM row-grain activation (R4)'))
D.append((kwh['serve']*(step(1,1)/base-1),'C1+C5','KV eviction/Kache placement + ZAM-base-die GEMV, same tokens served (S for C5)'))
D.append((-kwh['build']*0.05,'A4 burst','schedule-aware regulators, +2.5-8 % V8 burst -> ~5 % less build energy (loops)'))
D.append((-(0.64*0.9)*H['sleep']/1000,'PH1-Z(a)','06E-M >=10x retention in docked sleep (1 TB)'))
new=tot+sum(d[0] for d in D)
L.append("| Proposal | kWh/day | % of day |"); L.append("|---|---|---|")
for d,i,n in sorted(D): L.append(f"| {i} {n} | {d:+.3f} | {d/tot*100:+.1f}% |")
L.append(f"| **All** | **{new-tot:+.2f}** | {(new-tot)/tot*100:+.1f}% |")
L.append(f"\nZAM I/O energy in the day: {zam_kwh:.2f} kWh ({zam_kwh/tot*100:.0f}%).")
# --- heat freed at the ceiling ---
for lab,pk,zt in (("X7 1,100 W",1100,ZAM_BW),("X9 2,000 W (floorplan: ZAM 20 TB/s)",2000,20e12)):
    pw2=(0.1365-0.087)*pk; h1=0.186*zt*8*E
    L.append(f"{lab}: PW2 frees {pw2:.0f} W of conversion heat, H1 frees {h1:.0f} W of ZAM power -> {pw2+h1:.0f} W ({(pw2+h1)/pk*100:.1f}% of the ceiling) back to CPU/GPU")
s="\n".join(L); print(s); open("x7_dock_model.out","w").write(s+"\n")
