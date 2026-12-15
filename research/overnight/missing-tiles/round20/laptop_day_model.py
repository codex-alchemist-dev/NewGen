"""Round 20: Core Ultra 9 594H (V1 premium laptop, Druid-only, 512 GB ZAM, 4 GB Kache) day budget.
V1 (SKU/U9-594H): 70 Wh pack; Supersaver 0.5 W / Efficiency 2.5 W on battery; Balanced 14 W, Performance 25 W on adapter;
runtimes 'do not model display or radio power'; ZAM 512 GB, 4,125 GB/s; webcam ingest 'native USB-C / Thunderbolt'.
Assumption: V1 package power includes on-package ZAM while active. Sleep floor is not on V1, so it is modelled (A).
"""
BATT=70.0
DISP=3.0; DISP_HI=3.5; WIFI=0.3
E_ZAM=1.2e-12+0.08e-12          # J/bit external ZAM + fabric (kept V2 / V1)
SR_PER_GB=0.161/256              # W/GB ZAM self-refresh (floorplan round 14, X9 stacks)
ZAM_GB=512
def day(p):
    return dict(work=dict(sleep=15.0,office=5.0,calls=1.5,video=1.5,llm=1.0,build=0.0,game=0.0),
                heavy=dict(sleep=13.0,office=5.0,calls=2.0,video=1.0,llm=1.5,build=1.0,game=0.5))[p], dict(work=40_000,heavy=150_000)[p]
BASE={
 'sleep':{'ZAM self-refresh, 512 GB (A, scaled per GB)':ZAM_GB*SR_PER_GB,'LP retention + PSM + Wi-Fi wake (A)':0.006},
 'office':{'SoC Efficiency (V1)':2.5,'14in OLED (A)':DISP,'Wi-Fi (A)':WIFI},
 'calls':{'SoC Efficiency (V1)':2.5,'IPU + BionzXR + HNPU effects (A)':1.5,'webcam sensor (A)':0.3,'webcam link, USB4/TB-class PHY (A)':0.6,'audio beamform on CPU (A)':0.08,'display (A)':DISP,'Wi-Fi uplink (A)':0.5},
 'video':{'SoC Efficiency + MFX decode (V1/A)':2.8,'display HDR (A)':DISP_HI,'Wi-Fi (A)':WIFI},
 'llm':{'SoC Efficiency while reading (V1)':2.5,'display (A)':DISP,'Wi-Fi (A)':0.1},
 'build':{'Compute tile on battery (A; V1 lists Balanced 14 W on adapter only)':10.0,'display (A)':DISP,'Wi-Fi (A)':WIFI},
 'game':{'Druid on battery (A; V1 Balanced is adapter-only)':10.0,'display (A)':DISP_HI,'Wi-Fi (A)':WIFI},
}
W_GB=4.0; KV32_GB=1.05   # 8B INT4 weights; 32k FP4 KV (kept XMX5-style paging)
def tok_J(c5=False,h1=False,c1=False):
    e_w=W_GB*1e9*8*(0.4e-12 if c5 else E_ZAM)        # C5: internal read 0.4 pJ/bit (S)
    if h1 and not c5: e_w*=1-0.186                    # H1: ~18.6% of ZAM I/O energy (R4 h_items: 6.4/34.4)
    e_kv=(KV32_GB*0.2*1e9*8*(0.15e-12+0.08e-12)) if c1 else KV32_GB*1e9*8*E_ZAM*(1-0.186 if h1 else 1)
    return e_w+e_kv+1.0e-3                            # + HNPU compute ~1 mJ/token (A)
ACT_ZAM_W=0.5   # average background ZAM traffic while active ~50 GB/s x 1.28 pJ/bit x8 (A) -> H1 saves 18.6 %
def run(p):
    h,tok=day(p); act={}; tot=0
    for a,hr in h.items():
        wh=sum(BASE[a].values())*hr
        if a=='llm': wh+=tok*tok_J()/3600
        act[a]=wh; tot+=wh
    active_h=sum(v for k,v in h.items() if k!='sleep')
    D=[]
    D.append((-(ZAM_GB*SR_PER_GB*(1-1/10))*h['sleep'],'PH1-Z(a)','06E-M ZAM cells retain >=10x JEDEC + temperature-compensated SR; all contents kept (tile-tech C18/C29/C65)','S; keeps never-gate rule'))
    PASR_ALT=-(ZAM_GB*SR_PER_GB-32*SR_PER_GB)*h['sleep']
    D.append((-0.186*ACT_ZAM_W*active_h,'H1','ZAM row-grain activation on background traffic','R4 ~18.6 % of ZAM I/O'))
    D.append((tok*(tok_J(h1=True)-tok_J())/3600,'H1(llm)','ZAM row-grain activation on LLM decode traffic','R4'))
    D.append((tok*(tok_J(c5=True)-tok_J())/3600,'C5','GEMV in the kept ZAM base-die logic (LLM decode)','S: 0.4 pJ/bit internal'))
    D.append((tok*(tok_J(c1=True)-tok_J())/3600,'C1','KV eviction + Kache placement (32k context)','R18'))
    D.append((-(0.6-0.04)*h['calls'],'CAM1','In-chassis camera port instead of USB4/TB-class webcam link','A'))
    D.append((-(0.08-0.01)*h['calls'],'AUD1','Call beamforming on GNA','A'))
    scr=h['office']+h['calls']+h['video']+h['llm']+h['build']+h['game']
    D.append((-0.05*DISP*scr,'C10','Event-sensor attention dimming (5 % of screen-on time)','S'))
    D.append((36e-6*24,'C10cost','Event sensor always on','G'))
    return h,tok,act,tot,D
L=[]
for p in ('work','heavy'):
    h,tok,act,tot,D=run(p)
    # avoid double count: C5 supersedes H1 on LLM weights; report both, sum uses C5 + C1 + others (not H1(llm))
    use=[d for d in D if d[1]!='H1(llm)']
    pasr=-(ZAM_GB*SR_PER_GB-32*SR_PER_GB)*h['sleep']
    new=tot+sum(d[0] for d in use)
    L.append(f"## {p.title()} day ({', '.join(f'{k} {v} h' for k,v in h.items())}; {tok:,} LLM tokens)")
    L.append("| Activity | Wh (V1) | share |"); L.append("|---|---|---|")
    for a,wh in sorted(act.items(),key=lambda x:-x[1]): L.append(f"| {a} | {wh:.2f} | {wh/tot*100:.0f}% |")
    L.append(f"| **Total** | **{tot:.2f}** | {tot/BATT*100:.0f}% of 70 Wh |\n")
    L.append("| Proposal | Wh/day | % of battery |"); L.append("|---|---|---|")
    for d,pid,name,note in sorted(D): L.append(f"| {pid} {name} ({note}) | {d:+.3f} | {d/BATT*100:+.2f}% |")
    L.append(f"| **All (C5 replaces H1 on LLM traffic)** | **{new-tot:+.2f}** | {(new-tot)/BATT*100:+.1f}% |")
    L.append(f"| (alt) PH1-Z(b) partial-array self-refresh, 32 GB live; needs Francis's ruling on never-gate (not in total) | {pasr:+.3f} | {pasr/BATT*100:+.2f}% |")
    L.append(f"\nV1 {tot:.1f} Wh -> {new:.1f} Wh; left at bedtime {BATT-tot:.1f} -> {BATT-new:.1f} Wh; = {(tot-new)/sum(BASE['office'].values())*60:.0f} min more office use.\n")
L.append(f"LLM per token (8B INT4, 32k ctx): V1 {tok_J()*1e3:.1f} mJ; +H1 {tok_J(h1=True)*1e3:.1f}; +C1 {tok_J(c1=True)*1e3:.1f}; +C5 {tok_J(c5=True)*1e3:.1f}; C5+C1 {tok_J(c5=True,c1=True)*1e3:.1f} mJ.")
L.append(f"Sleep floor: V1-style full ZAM self-refresh {ZAM_GB*SR_PER_GB*1e3:.0f} mW -> 15 h = {ZAM_GB*SR_PER_GB*15:.2f} Wh ({ZAM_GB*SR_PER_GB*15/BATT*100:.1f}% of 70 Wh); 2 TB X9 {2048*SR_PER_GB*1e3:.0f} mW.")
s="\n".join(L); print(s); open("laptop_day_model.out","w").write(s+"\n")
