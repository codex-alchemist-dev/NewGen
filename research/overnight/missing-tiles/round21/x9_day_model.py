"""Round 21: Xeon 9 599HKX (X9) laptop day on battery. V1 (SKU/X9-599HKX): 70 Wh representative pack; Supersaver 0.5 W,
Efficiency 5.7 W on battery; Balanced 55 W / Performance 176 W adapter; Unleashed 2 kW docked; ZAM 2 TB, 5,500 GB/s; Kache 4 GB;
runtimes exclude display and radios. Floorplan round 14 (v2-docs): per 256 GB stack idle 0.80 W, self-refresh 0.161 W.
"""
BATT=70.0; DISP=4.0; WIFI=0.3; STACKS=8
SR=0.161*STACKS; IDLE=0.80*STACKS; E_ZAM=1.28e-12
H=dict(sleep=15.0,office=4.0,calls=1.0,video=1.0,llm=1.0)   # rest of the day on adapter/dock (A)
TOK=40_000
BASE={'sleep':{'ZAM 2 TB self-refresh (floorplan 0.161 W x 8)':SR,'LP retention + PSM + Wi-Fi wake (A)':0.006},
 'office':{'SoC Efficiency (V1)':5.7,'16-18in display (A)':DISP,'Wi-Fi (A)':WIFI},
 'calls':{'SoC Efficiency (V1)':5.7,'IPU + BionzXR + HNPU (A)':1.5,'webcam + USB4/TB-class link (A)':0.9,'display (A)':DISP,'Wi-Fi (A)':0.5},
 'video':{'SoC Efficiency + MFX (V1/A)':6.0,'display HDR (A)':DISP+0.5,'Wi-Fi (A)':WIFI},
 'llm':{'SoC Efficiency (V1)':5.7,'display (A)':DISP,'Wi-Fi (A)':0.1}}
def tok_J(c5=False,c1=False,h1=False):   # 8B INT4 at 32k, as round 20
    w=4e9*8*(0.4e-12 if c5 else E_ZAM*(1-0.186 if h1 else 1))
    kv=1.05e9*0.2*8*0.23e-12 if c1 else 1.05e9*8*E_ZAM
    return w+kv+1e-3
act={a:sum(BASE[a].values())*h for a,h in H.items()}; act['llm']+=TOK*tok_J()/3600; tot=sum(act.values())
active_h=sum(v for k,v in H.items() if k!='sleep')
D=[(-SR*0.9*H['sleep'],'PH1-Z(a)','06E-M >=10x JEDEC retention + TCSR, all 2 TB kept (tile-tech C18)'),
   (-0.186*0.5*active_h,'H1','ZAM row-grain activation, background traffic'),
   (TOK*(tok_J(c5=True)-tok_J())/3600,'C5','GEMV in kept ZAM base-die logic'),
   (TOK*(tok_J(c1=True)-tok_J())/3600,'C1','KV eviction + Kache placement'),
   (-(0.6-0.04)*H['calls'],'CAM1','in-chassis webcam port'),
   (-0.05*DISP*active_h,'C10','attention dimming (S)')]
new=tot+sum(d[0] for d in D)
L=[f"## X9 laptop day on battery ({', '.join(f'{k} {v} h' for k,v in H.items())}; {TOK:,} tokens; rest on adapter/dock)",
"| Activity | Wh (V1 + model) | share |","|---|---|---|"]
for a,wh in sorted(act.items(),key=lambda x:-x[1]): L.append(f"| {a} | {wh:.2f} | {wh/tot*100:.0f}% |")
L.append(f"| **Total** | **{tot:.1f}** | {tot/BATT*100:.0f}% of 70 Wh |\n")
L.append("| Proposal | Wh/day | % of battery |"); L.append("|---|---|---|")
for d,i,n in sorted(D): L.append(f"| {i} {n} | {d:+.2f} | {d/BATT*100:+.1f}% |")
L.append(f"| **All** | **{new-tot:+.1f}** | {(new-tot)/BATT*100:+.1f}% |")
L.append(f"\nSleep alone: {SR*15:.1f} Wh over 15 h = {SR*15/BATT*100:.0f}% of the pack (V1 Supersaver floor is 0.5 W; ZAM SR {SR:.2f} W is {SR/0.5:.1f}x it). With (a): {SR/10*15:.2f} Wh.")
L.append(f"PASR alt (b), 32 GB live: {(SR-32*0.161/256)*15:.1f} Wh saved; needs Francis's ruling.")
L.append(f"Lid-closed days before 0 % from full: V1-style {BATT/(SR+0.006)/24:.1f} days; with (a) {BATT/(SR/10+0.006)/24:.1f} days.")
L.append(f"Active-idle check: floorplan ZAM idle {IDLE:.1f} W (8 x 0.80) alone exceeds V1 Efficiency 5.7 W package power -> ZAM needs a low-power active idle on battery, or V1's 5.7 W excludes ZAM (open).")
s="\n".join(L); print(s); open("x9_day_model.out","w").write(s+"\n")
