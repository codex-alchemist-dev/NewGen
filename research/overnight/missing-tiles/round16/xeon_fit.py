"""Round 16: Xeon 500 package fit (research only, not V2).
X7: V1 package 58.5 x 51 mm, 19/20 tiles (SKU pages); config from V1 scripts/eventide-sku-model.js (X7: 2 compute tiles 8/6/72,
16 UHE + 16 LPE, D390, E1080 x1 (x2 on HX-class), HNPU 256, LPNPU 88, BionzXR 8, Kache 3 GB, 1 TB ZAM).
X9: locked B6c (floorplan thread, v2-docs read-only): 58.4 x 71.3 mm, footprints from out/tile-node-table.md.
Areas reuse round15/core_fit.py scalings (ASSUMPTIONS, S)."""
import math,sys
sys.path.insert(0,'../round15'); import importlib.util
def usable(n,w,h,ring=0.5,gap=0.15):
    inner=(w-2*ring)*(h-2*ring); side=math.sqrt(inner/n); return inner*(side/(side+gap))**2
def compute(uhp,dp,spe): return max(10.0, 42.7/116*(4*uhp+2*dp+spe))
def lp(uhe,lpe):
    l3=8*0.0217*8*2**20/1e6; unit=(29.8-l3)/48; return unit*(2*uhe+lpe)+l3
ZAM=13.84*12.0
fixed14={'Klangkerne+SoRT':18.0,'2DKR':4.0,'I/O':56.3,'Display':32.1,'Killer S1':37.2,'PSM':19.5,'IPU 8.2':8.7,'MFX':21.5,'GNA':8.7}
COMMON=15.0   # all non-Xeon proposals landing in existing tiles (round 15)
XEON={'A1 accelerator home tile (QAT+DSA+IAA+DLB)':9.09,'C3 photonic external I/O chiplet':66.0,'C4 CXL home agent':1.34,'A8 Ethernet/RDMA NIC':12.18}
# r18: C8 withdrawn (round18/28-SPECULATION-LOOP-2.md); round-16 output kept as xeon_fit_r16.out
def x7(gpus,ktiers,zam_onestack):
    fp={'Compute x2':2*compute(8,6,72),'LP Island 16+16 + LPNPU':lp(16,16)+4.0,'HNPU':7.1,'BionzXR 8':35.1,'Druid D390':13.4,
        'Thread Director (4 director cores)':6.8/8*4+0.6}
    fp.update(fixed14)
    fp['Kache Kore 3 GB (%d tiers)'%ktiers]=553.0*3/4/ktiers
    fp['Elementalist E1080 x%d (2 native 04A tiers)'%gpus]=gpus*154.5
    nz=2 if zam_onestack else 4   # 1 TB: 4 x 256 GB, or 2 taller stacks of 512 GB
    fp['ZAM x%d (1 TB)'%nz]=nz*ZAM
    fp['Memory controller (not a V1 tile)']=14.7*nz+18+ (8 if nz>4 else 0)
    return fp
W,H=58.5,51.0
print(f"== X7 on V1 package {W} x {H} mm")
for gpus in (1,2):
  for kt in (2,4):
    for one in (False,True):
        fp=x7(gpus,kt,one); n=len(fp); u=usable(n+5,W,H)
        F=sum(fp.values()); X=sum(XEON.values())
        print(f" E1080 x{gpus}, Kache {kt} tiers, ZAM {'2 taller stacks' if one else '4 stacks'}: base {F:.0f} mm2 = {F/u*100:.0f}% of ~{u:.0f}; +common {COMMON:.0f} +Xeon adds {X:.0f} -> {(F+COMMON+X)/u*100:.0f}% (without C3: {(F+COMMON+X-66)/u*100:.0f}%)")
fp=x7(2,2,False)
print("  largest (E1080 x2, Kache 2 tiers, 4 ZAM):",', '.join(f"{k} {v:.0f}" for k,v in sorted(fp.items(),key=lambda x:-x[1])[:6]))
# ---- X9 on locked B6c (v2-docs tile-node-table footprints)
b6c={'Compute x4':4*42.7,'E1080 x4 (footprint)':4*154.5,'Kache Kore 4 GB (2 tiers)':276.5,'LP Island':29.8,'Druid':13.4,'HNPU':7.1,'LPNPU':4.0,
     'Thread Director':6.8,'BionzXR':35.1,'Klangkerne+SoRT':18.0,'2DKR':10.8,'I/O':56.3,'Display':32.1,'Killer S1 x2':2*37.2,'PSM':19.5,
     'IPU':8.7,'MFX':21.5,'GNA':8.7,'ZAM x8':8*166.1,'Memory controller':143.2}
F=sum(b6c.values()); n=len(b6c)+8+2
for (w,h,lab) in ((58.4,71.3,'B6c 58.4 x 71.3 (locked, V2)'),(58.5,51.0,'V1 X9 package 58.5 x 51')):
    u=usable(n,w,h); X=sum(XEON.values())+9.09   # A1 x2 on X9
    print(f"== X9 tile set on {lab}: footprint {F:.0f} mm2 = {F/u*100:.0f}% of ~{u:.0f} usable; +common {COMMON:.0f} +Xeon adds {X:.0f} (A1 x2) -> {(F+COMMON+X)/u*100:.0f}% (without C3: {(F+COMMON+X-66)/u*100:.0f}%)")
print("Note: round 2 placed A1/C4/C8-class tiles in B6c's existing slack; this area sum is the cross-check, not a placement.")
