"""Round 15: Atom 12 x 10 mm package fit check (research only, not V2).
Package 12 x 10 mm and tile lists: V1 SKU pages A3-533U (13 tiles) and P9-599HF (14 tiles).
Per-tile silicon: X9 parts-based areas from the floorplan thread's tile-node table
(v2-docs, read-only), scaled to the Atom configs in V1 scripts/eventide-sku-model.js.
Every scaling rule below is an ASSUMPTION unless marked V1."""
import math
PKG=12*10                      # V1: "Package Size 12mm x 10mm"
def lp(uhe,lpe):               # X9 LP Island 29.8 mm2 for 16 UHE + 16 LPE; ASSUME UHE = 2x LPE area, 8 MB L3 kept
    sram_mm2_per_MB=0.0217e-6*8*2**20/1e0  # 06E SRAM eff. 0.0217 um2/bit (22nm ~0.2 um2/bit eff / 9.2x)
    l3=8*0.0217*8*2**20/1e6
    core_unit=(29.8-l3)/(16*2+16)
    return core_unit*(2*uhe+lpe)+l3
tiles={
 'P9-599HF':{
  'LP Island (3 UHE + 6 LPE, V1 HF)':lp(3,6),'LPNPU 88 TOPS':4.0,'Druid D390':13.4,'BionzXR 1 core':35.1/8+0.6,
  'Klangkerne (V1: 18 mm2, SoRT stacked)':18.0,'2DKR (V1 record ~4)':4.0,'I/O compact':56.3*0.31,'Display (2 ports)':32.1*0.38,
  'Killer S1 compact':37.2*0.45,'PSM':19.5,'IPU 8.2':8.7,'MFX 2 cores':21.5/3,'GNA 5.0':8.7,'Thread Director (1 director core)':6.8/8+0.6},
 'A3-533U':{
  'LP Island (0 UHE + 6 LPE)':lp(0,6),'LPNPU 88 TOPS':4.0,'Druid D310 (7 Xe4E)':13.4*7/14,
  'Klangkerne (V1: 18 mm2, SoRT stacked)':18.0,'2DKR (V1 record ~4)':4.0,'I/O compact':56.3*0.31,'Display (2 ports)':32.1*0.38,
  'Killer S1 compact':37.2*0.45,'PSM':19.5,'IPU 8.2':8.7,'MFX 2 cores':21.5/3,'GNA 5.0':8.7,'Thread Director (1 director core)':6.8/8+0.6}}
adds={'CAM1 camera PHYs (IPU)':1.5,'B4 UWB+Thread+NFC (Killer S1)':2.0,'C6 GNSS+NB-NTN (Killer S1)':1.27,'C9 Wi-Fi 8 ready (Killer S1)':1.34,
 'B5 iSIM (PSM)':0.2,'C2 PQC (PSM)':0.4,'A3 lifecycle monitor (PSM)':0.8,'A2 sensor front-end (LP Island)':0.75,'A9 camera privacy (IPU)':0.08,
 'B6/AUD2 haptics+speaker DSP (Klangkerne)':0.3,'ST4/ST5 inline storage crypto (I/O)':0.5,'MF/DBG test+trace hooks (all)':0.6,'XB6 Wi-Fi audio queue':0.05}
GAP=0.15                       # ASSUMPTION die-to-die keep-out per side, mm
def usable(n):                 # planar: package minus 0.5 mm edge ring, minus gaps for n roughly-square dies
    inner=(12-1.0)*(10-1.0)
    side=math.sqrt(inner/n)
    return inner*(side/(side+GAP))**2
A=sum(adds.values())
for sku,t in tiles.items():
    S=sum(t.values()); n=len(t)
    print(f"== {sku}: {n} logic dies (+SoRT stacked)")
    for k,v in sorted(t.items(),key=lambda x:-x[1]): print(f"   {v:6.1f}  {k}")
    u=usable(n)
    n14=sum(v for k,v in t.items() if any(x in k for x in ['Klang','2DKR','I/O','Display','Killer','PSM','MFX','GNA']))
    print(f"  silicon {S:.1f} mm2 vs planar usable ~{u:.0f} mm2 of the {PKG} mm2 package -> fill {S/u*100:.0f}%")
    print(f"  + all proposed Atom adds {A:.1f} mm2 (+{A/S*100:.1f}%) -> {S+A:.1f} mm2, fill {(S+A)/u*100:.0f}%")
    print(f"  14A-E share {n14:.1f} mm2; 06E/04A share {S-n14:.1f} mm2")
    print(f"  2-level option: 14A-E base tier {n14+A*0.8:.1f} mm2 under 06E/04A top tier {S-n14+A*0.2:.1f} mm2 -> footprint {max(n14+A*0.8,S-n14+A*0.2):.1f} mm2 ({max(n14+A*0.8,S-n14+A*0.2)/u*100:.0f}% of usable)")
print("\nPhone power density check (ASSUMPTION ~8 W sustained peak on P9 HF): 8 W / 100 mm2 = 0.08 W/mm2, two orders below the X9 CPU 2-tier case (5.6 W/mm2), so stacking is thermally easy here.")
print("LPDDR6X (V1: 'Foveros-stacked directly on the Atom package') must also sit somewhere: on top of the logic stack (PoP-like) or beside it.")

print("\n== Ways to close it (P9-599HF + all adds; all ASSUMPTIONS, Francis's call)")
t=tiles['P9-599HF']; S=sum(t.values()); u=usable(14)
n14=103.8; top=S-n14; adds_base=A*0.8; adds_top=A*0.2
# (a) two 14A-E tiers (always-on PSM/GNA/Klangkerne/Killer base; I/O/Display/MFX/2DKR second) under the 06E/04A tier
base=(n14+adds_base)/2
print(f" (a) 3-level stack: 14A-E split into 2 tiers of ~{base:.0f} mm2 + 06E/04A top {top+adds_top:.0f} mm2 -> footprint ~{max(base,top+adds_top):.0f} mm2 = {max(base,top+adds_top)/u*100:.0f}% of usable; LPDDR6X stays on top (PoP-like) or beside in the ~{u-max(base,top+adds_top):.0f} mm2 left")
# (b) Atom-only re-node: move the digital part of 14A-E tiles to 06E; 14A-E is mostly analog/RF/PHY (floorplan MC ~82% PHY) -> digital share 20-40% (coordinator range); 06E/14A-E logic density 60/14
for share in (0.2,0.3,0.4):
    dig=n14*share; ana=n14-dig; dig06=dig*14/60
    tot_b=ana+dig06+top+A
    print(f" (b) re-node {share*100:.0f}% digital: 14A-E {n14:.0f} -> {ana:.0f} analog/PHY + {dig06:.1f} 06E logic; total {tot_b:.0f} mm2 = {tot_b/u*100:.0f}% planar fill (saves {dig-dig06:.0f} mm2); 2-level {max(ana+A*0.8, dig06+top+A*0.2)/u*100:.0f}%")
print("     (b) saves only ~16-32 mm2 and still needs a stack, while bending the node rule: it gains little over (a).")
