"""SoRT V2 rev 3 (Dec 18 2026): Atom without ZAM or Kache Kore. Prices trace runs at several LPDDR6X energies.
E/path = nodes*(8*NODEB*p + logic) + leaves*320*p, p = (L0%*0.02 + store%*0.05 + DRAM%*X)/100 pJ/bit (rounds 3-8 model).
Inputs: atom_store_sweep_t9.out (full trace, T9, stores 1/2/4 MB) and hz_sweep.out (trace4: Neighbourhood-bounded,
HZCLIP=1, HZEND=1 -> N=4 zones, 2 -> N=15; stores 0.5/1/2 MB)."""
import re,sys
V1=210e-3*(128/48000)/6144*1e12  # 91.1 nJ per path
NB,LOG=48,2.5
SC={'0':'rooms','1':'museum','2':'urban','3':'office','4':'forest T8'}
def rows(fn,kind):
    out=[]
    for ln in open(fn):
        sc=re.search(r'scene=(\d)',ln)[1]; st=int(re.search(r'ASTKB=(\d+)',ln)[1])
        hz=re.search(r'HZEND=(\d)',ln); hz=int(hz[1]) if hz else 0
        n,l,a,b,c,d,e,f=map(float,re.search(r'nodes/path ([\d.]+) leaves/path ([\d.]+) \| R4 L0 ([\d.]+) S5 ([\d.]+) bLLC ([\d.]+) \| Atom L0 ([\d.]+) store ([\d.]+) DRAM ([\d.]+)',ln).groups())
        out.append(dict(sc=SC[sc],st=st,hz=hz,n=n,l=l,L0=d,store=e,dram=f,kind=kind))
    return out
R=rows(sys.argv[1],'full')+rows(sys.argv[2],'nbhd')
def E(r,X): p=(r['L0']*.02+r['store']*.05+r['dram']*X)/100; return r['n']*(8*NB*p+LOG)+r['l']*320*p
def Eio(r,X): return (r['n']*8*NB+r['l']*320)*r['dram']*X/100
XS=[3.75,5,8,10]
print(f"V1 = {V1/1000:.1f} nJ/path. Gain = V1 energy per path / Atom energy per path, per die.")
for kind,hzs,sts in [('full',[0],[1024,2048,4096]),('nbhd',[1,2],[512,1024,2048,4096])]:
  for hz in hzs:
    for st in sts:
        sel=[r for r in R if r['kind']==kind and r['hz']==hz and r['st']==st]
        if not sel: continue
        lab=f"{'full trace' if kind=='full' else 'Neighbourhood N='+('4' if hz==1 else '15')} store {st/1024:g} MB"
        print(f"\n{lab}")
        print(f"{'scene':10s} {'nodes':>5s} {'DRAM%':>6s} "+' '.join(f'{x:>5g}pJ' for x in XS))
        worst={x:1e9 for x in XS}
        for r in sorted(sel,key=lambda r:r['sc']):
            g=[V1/E(r,x) for x in XS]
            for x,gg in zip(XS,g): worst[x]=min(worst[x],gg)
            print(f"{r['sc']:10s} {r['n']:5.1f} {r['dram']:6.2f} "+' '.join(f'{gg:6.0f}x' for gg in g))
        print(f"{'WORST':10s} {'':5s} {'':6s} "+' '.join(f'{worst[x]:6.0f}x' for x in XS))
# power at 5 pJ/bit, worst scene, for the chosen configs
print("\nAtom traversal power per die at 5 pJ/bit (worst of five scenes):")
for kind,hz,st in [('full',0,1024),('full',0,2048),('full',0,4096),('nbhd',1,1024),('nbhd',1,2048),('nbhd',1,4096),('nbhd',2,2048),('nbhd',2,4096)]:
    sel=[r for r in R if r['kind']==kind and r['hz']==hz and r['st']==st]
    w=max(sel,key=lambda r:E(r,5)); e=E(w,5)
    v1=6144*e/(128/48000)*1e-12*1e3; cap=210e-3*(128/48000)/(e*1e-12)
    io=Eio(w,5)/e*100
    print(f"  {kind} hz={hz} {st/1024:g} MB: {e/1000:.2f} nJ/path ({w['sc']}), DRAM I/O {io:.0f}% of it | V1 budget 6,144 paths: {v1:.2f} mW | at V1's 210 mW TE share: {cap/1000:.0f}k paths/block")

# ---- rev 3 default: Atom uses its die's own 4 MB S5 as the store, Neighbourhood-bounded traversal (N=15, the same
# resident set as Kache tiers), Horizon Tail beyond. Whole-SoRT reference scene (6,144 paths per die per block) and
# latency hiding (Little's law). Non-traversal lines from the itemised model (pipeline_model.py R12b): resolvers 0.12,
# DU+IRA+BDU 0.11, leakage 1.35, always-on 0.70 mW; 30% clock/control overhead on on-die dynamic only (not on LPDDR I/O).
print("\nRev 3 default (Atom, 4 MB S5 as store, N=15 neighbourhood), worst of five scenes:")
sel=[r for r in R if r['kind']=='nbhd' and r['hz']==2 and r['st']==4096]
for X in [3.75,5,8,10,20,35]:  # 20 = plain LPDDR5 SoC (PIM-AI A17 row); 35 = DDR5 (NVIDIA slide via MemExplorer ref 18), DDR6-without-Kache proxy
    w=max(sel,key=lambda r:E(r,X)); e=E(w,X); io=Eio(w,X)
    trav=6144*e/(128/48000)*1e-9; ion=6144*io/(128/48000)*1e-9
    tot=trav+0.23+0.3*(trav-ion+0.23)+1.35+0.70
    cap=210e-3*(128/48000)/(e*1e-12)
    print(f"  {X:>5g} pJ/bit: worst {w['sc']}, {V1/e:.0f}x, {e/1000:.2f} nJ/path; traversal at V1 budget {trav:.2f} mW; whole SoRT ref scene {tot:.2f} mW; energy cap {cap/1000:.0f}k paths/block/die")
lane=0.26e9; vis=max(r['n']+r['l'] for r in sel)
lanecap=36*lane*(128/48000)/vis
print(f"  lane cap (36 lanes x 0.26 G visits/s, {vis:.1f} visits+leaves/path): {lanecap/1000:.0f}k paths/block/die")
w=max(sel,key=lambda r:r['dram'])
for Lns in [100,150,200]:
    rate=lanecap*vis/(128/48000)*w['dram']/100
    per_lane=1+w['dram']/100*Lns/(1e9/lane)
    print(f"  LPDDR6X latency {Lns} ns: {rate/1e6:.0f} M fetches/s/die ({rate*48/1e9:.1f} GB/s), {rate*Lns*1e-9:.1f} fetches in flight; rays in flight per lane {per_lane:.2f} -> {36*per_lane:.0f} per die (~{36*per_lane*64/1024:.1f} KB state)")
