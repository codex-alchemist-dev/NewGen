"""Round 19: Atom Ultra 9 599HF (V1 foldable phone flagship) 'day in the life' energy budget.
V1 facts (SKU/P9-599HF): 18.5 Wh battery; Supersaver 0.05 W, Efficiency 0.3 W on battery; Balanced 6 W and
Performance 10 W listed as charger contexts; V1 battery figures exclude display and radios; LPDDR6X-9800 28 GB dual-channel;
Druid D390 0.3-3 W; LPNPU 88 TOPS <1.5 W; IPU 8.2 ingests sensors over 'native USB-C / Thunderbolt'; no GNSS on Killer S1.
Labels: V1 = V1 page; R = earlier overnight round output; A = my assumption; G = sourced; S = speculative.
"""
BATT=18.5
# activity: hours, then component watts (V1 baseline)
DISP=1.3; DISP_OUT=2.0; RADIO=0.4; R5G=0.6
def acts(profile):
    h=dict(typical=dict(standby=17.0,light=3.5,camera=0.4,gaming=0.0,llm=0.6,nav=0.5,music=2.0),
           heavy=dict(standby=14.5,light=3.5,camera=0.75,gaming=1.5,llm=1.0,nav=1.25,music=1.5))[profile]
    tokens=dict(typical=20_000,heavy=60_000)[profile]
    return h,tokens
BASE={ # W per activity (V1 baseline, component split)
 'standby':{'platform floor (R7 L1: LPDDR SR, modem DRX, Wi-Fi beacon, LP retention, hub)':0.0189},
 'light':{'SoC Efficiency profile (V1)':0.30,'inner OLED ~7.8in (A)':DISP,'radios (A)':RADIO},
 'camera':{'IPU 8.2 + BionzXR 4K60 (A)':1.5,'sensors (A)':0.5,'viewfinder (A)':DISP,'sensor link, USB4/TB-class PHY both ends (A)':0.6,'audio capture on CPU (A)':0.08},
 'gaming':{'SoC skin-limited (R11: ~5 W skin budget)':5.0,'display high refresh (A)':1.5,'Wi-Fi (A)':0.3,'asset streaming on Druid shaders (R10: ~1.1 W, 10% of time) (A)':0.11},
 'llm':{'SoC idle-active while reading (V1 Efficiency)':0.30,'display (A)':DISP,'radios (A)':0.2},
 'nav':{'SoC (A)':0.4,'display outdoor (A)':DISP_OUT,'5G (A)':R5G,'external GNSS module (V1 has none) (A)':0.025},
 'music':{'LPE + Klangkerne playback (V1 Darkmont page ~0.4 W)':0.40,'BT/Wi-Fi audio link (A)':0.05},
}
E_MEM=4e-12   # LPDDR6X read incl. I/O, J/bit (A)
TOK_BYTES=1.5e9  # 3B INT4 weights per token (A)
E_COMP=0.6e-3    # J/token on LPNPU (A)
def llm_tok_J(pim=False):
    mem=TOK_BYTES*8*E_MEM*(0.3 if pim else 1.0)   # Samsung PIM ~70% energy saving (G, vendor claim)
    return mem+E_COMP
# Proposals: (id, name, activity, delta W (negative saves), note)  -- applied to V1 baseline
PROPS=[
 ('PH1+A2','Connected Standby floor via partial-array SR + MRAM retention + sensor hub','standby',-(0.0189-0.0102),'R7: 18.9 -> 10.2 mW'),
 ('CAM1','In-chassis camera ports (C-PHY) instead of USB4/TB-class sensor links','camera',-(0.6-0.04),'C-PHY ~2-3 pJ/bit at 15 Gbps (A)'),
 ('AUD1','Capture path beamform on GNA, not CPU','camera',-(0.08-0.01),'(A)'),
 ('ST1b','Decoder IP for Druid-only SKUs (asset decompression)','gaming',-(0.11-0.01),'R10: ~0.1 vs ~1.1 W while streaming'),
 ('G1','On-die dual-frequency GNSS vs external module','nav',-(0.025-0.015),'R9: 15 mW continuous'),
 ('XB6','Killer S1 -> Klangkerne direct audio (LP cores stay gated; NewGen headphones only)','music',-0.25,'(A, S)'),
 ('C10','Event-sensor attention dimming (display off when not looked at, 5% of screen-on time)','light',-0.05*DISP,'(S)'),
 ('C10cost','Event sensor always on (GenX320 ULP)','standby',+36e-6,'R18 (G)'),
 ('OX3cost','Gas sensor ULP','standby',+0.16e-3,'R17 (G)'),
]
def run(profile):
    h,tok=acts(profile)
    out=[]; tot=0; act_wh={}
    for a,hrs in h.items():
        w=sum(BASE[a].values()); wh=w*hrs
        if a=='llm': wh+=tok*llm_tok_J()/3600
        act_wh[a]=wh; tot+=wh
    deltas=[]
    for pid,name,a,dw,note in PROPS:
        deltas.append((dw*h[a],pid,name,note))
    tok_save=tok*(llm_tok_J(True)-llm_tok_J())/3600
    deltas.append((tok_save,'H2','LPDDR6-PIM for on-device LLM decode (3B INT4)','memory term -70% (G vendor)'))
    new=tot+sum(d[0] for d in deltas)
    return h,tok,act_wh,tot,deltas,new
L=[]
for prof in ('typical','heavy'):
    h,tok,act_wh,tot,deltas,new=run(prof)
    L.append(f"## {prof.title()} day ({', '.join(f'{k} {v} h' for k,v in h.items())}; {tok:,} LLM tokens)")
    L.append("| Activity | Wh (V1) | share |"); L.append("|---|---|---|")
    for a,wh in sorted(act_wh.items(),key=lambda x:-x[1]): L.append(f"| {a} | {wh:.2f} | {wh/tot*100:.0f}% |")
    L.append(f"| **Total** | **{tot:.2f}** | {tot/BATT*100:.0f}% of 18.5 Wh |")
    L.append(""); L.append("| Proposal | Wh/day | % of battery |"); L.append("|---|---|---|")
    for d,pid,name,note in sorted(deltas):
        L.append(f"| {pid} {name} ({note}) | {d:+.3f} | {d/BATT*100:+.2f}% |")
    L.append(f"| **All proposals** | **{new-tot:+.2f}** | {(new-tot)/BATT*100:+.1f}% |")
    L.append(f"\nV1 baseline {tot:.2f} Wh -> with proposals {new:.2f} Wh. Battery left at bedtime: {BATT-tot:+.2f} -> {BATT-new:+.2f} Wh. Equivalent extra screen-on light use: {(tot-new)/sum(BASE['light'].values())*60:.0f} min.\n")
L.append(f"LLM energy per token: V1 {llm_tok_J()*1e3:.1f} mJ, with H2 {llm_tok_J(True)*1e3:.1f} mJ (3B INT4, {E_MEM*1e12:.0f} pJ/bit LPDDR6X assumed).")
s="\n".join(L); print(s); open("day_model.out","w").write(s+"\n")
