"""Round 15b: Core i500 and Core Ultra 500 (U / HX) package fit, 35 x 30 mm (V1 SKU pages).
Tile presence and configs: V1 scripts/eventide-sku-model.js TIER_TABLE (I3-I9, U3-U9).
Areas: floorplan thread's X9 parts-based tile-node table (v2-docs, read-only), scaled. Scalings are ASSUMPTIONS (S).
Stacking: E1080-class logic on 2 native 04A tiers; Kache Kore as stacked 06E dies bonded through FOveros 2.0
(06E has no native monolithic tiers; cross-node/same-node FOveros stacking is allowed)."""
import math
W,H=35,30
def usable(n,w=W,h=H,ring=0.5,gap=0.15):
    inner=(w-2*ring)*(h-2*ring); side=math.sqrt(inner/n); return inner*(side/(side+gap))**2
def compute(uhp,dp,spe): return max(10.0, 42.7/116*(4*uhp+2*dp+spe))       # X9 tile 42.7 mm2 @ 8/6/72; weights 4:2:1; floor 10 for L3
def lp(uhe,lpe):
    l3=8*0.0217*8*2**20/1e6; unit=(29.8-l3)/48; return unit*(2*uhe+lpe)+l3
druid={'D310':7,'D330':9,'D360':11,'D390':14}     # Xe4E counts: D310 7 and D390 14 are V1; D330/D360 ASSUMED
def elem(xe5): s=309.0*xe5/220; return s, s/2       # silicon, footprint on 2 native 04A tiers
def kache(gb,tiers): s=553.0*gb/4; return s, s/tiers  # 553 mm2 06E silicon for 4 GB (floorplan); FOveros-stacked 06E dies
fixed14={'Klangkerne (V1 18; SoRT on top)':18.0,'2DKR (V1 record ~4)':4.0,'I/O':56.3,'Display':32.1,'Killer S1':37.2,'PSM':19.5,'IPU 8.2':8.7,'MFX (6 cores)':21.5,'GNA 5.0':8.7}
ZAM=13.84*12.0     # one NewGen ZAM die size (floorplan thread, Francis)
tiers={'I3':dict(line='I',uhp=4,dp=2,spe=0,uhe=0,lpe=0,dr='D310',xe5=0,hnpu=0,lpnpu=0,bz=0,kgb=1,zam=0),
 'I9':dict(line='I',uhp=8,dp=8,spe=0,uhe=0,lpe=0,dr='D390',xe5=0,hnpu=0,lpnpu=0,bz=0,kgb=4,zam=0),
 'U3':dict(line='U',uhp=2,dp=2,spe=9,uhe=4,lpe=4,dr='D310',xe5=150,hnpu=96,lpnpu=20,bz=2,kgb=2,zam=64),
 'U9':dict(line='U',uhp=8,dp=4,spe=36,uhe=4,lpe=4,dr='D390',xe5=220,hnpu=256,lpnpu=32,bz=4,kgb=4,zam=512)}
def build(k,c,hx,ktiers):
    t={}; fp={}
    t['Compute']=compute(c['uhp'],c['dp'],c['spe'])
    if c['line']=='U': t['LP Island + LPNPU']=lp(c['uhe'],c['lpe'])+4.0*c['lpnpu']/88; t['HNPU']=7.1*c['hnpu']/256; t['BionzXR %d cores'%c['bz']]=35.1*c['bz']/8
    t['Druid '+c['dr']]=13.4*druid[c['dr']]/14
    ndir=1+(1 if hx else 0)+ (1 if c['line']=='U' else 0)
    t['Thread Director (%d director cores)'%ndir]=6.8/8*ndir+0.6
    t.update(fixed14)
    fp.update(t)
    s,f=kache(c['kgb'],ktiers); t['Kache Kore %d GB'%c['kgb']]=s; fp['Kache Kore %d GB'%c['kgb']]=f
    if hx and c['xe5']: s,f=elem(c['xe5']); t['Elementalist (%d Xe5)'%c['xe5']]=s; fp['Elementalist (%d Xe5)'%c['xe5']]=f
    if c['zam']:
        nz=1 if ONESTACK else max(1,math.ceil(c['zam']/256)); fp['ZAM x%d (%d GB)'%(nz,c['zam'])]=nz*ZAM; t['ZAM x%d (%d GB)'%(nz,c['zam'])]=nz*ZAM
        mc=14.7*nz+18.0          # floorplan MC: 82% PHY over 8 PHYs -> ~14.7/PHY; ~18 ctrl logic (1 ZAM ctrl + DDR)
    else: mc=20.0                # DDR6 controller + PHY only (ASSUMPTION)
    t['Memory controller (not a V1 tile)']=mc; fp['Memory controller (not a V1 tile)']=mc
    return t,fp
ADDS=9.8+5.0   # Atom-class adds (9.8) + laptop-only adds sized in fit/: B1 0.66, A5 0.49, C4 1.34, C1 1.23, A7 2.28 ~= 6 -> use ~5 net
for ONESTACK in (False,True):
  print(f"\n######## ZAM {'as ONE taller stack (capacity by stack height, Francis rule)' if ONESTACK else 'at 256 GB per die stack'}")
  for k,c in tiers.items():
    if ONESTACK and c['zam']<=256: continue
    for hx in ([False,True] if c['line']=='U' else [False]):
        for kt in (2,4):
            t,fp=build(k,c,hx,kt); n=len(fp); u=usable(n)
            F=sum(fp.values())
            name=f"{k}{' HX' if hx else ''} (Kache {kt} tiers)"
            print(f"== {name}: {n} dies; silicon {sum(t.values()):.0f} mm2; footprint {F:.0f} mm2 vs usable ~{u:.0f} -> {F/u*100:.0f}%; + adds ~{ADDS:.0f} -> {(F+ADDS)/u*100:.0f}%")
            if kt==2 and not ONESTACK:
                for a,b in sorted(fp.items(),key=lambda x:-x[1])[:6]: print(f"      {b:6.1f}  {a}")
