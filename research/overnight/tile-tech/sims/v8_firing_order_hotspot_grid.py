#!/usr/bin/env python3
"""V8 HyperBOOST firing-order check with HotSpot 7 (block model, transient).
8 Solar Eclipse cores (2 mm x 2 mm each, assumption) in two 'banks' of 4 (row A = cyl 1-4, row B = cyl 5-8),
center of a 12 x 8 mm compute die. One core fires at a time (duty 1/8), burst P_b, idle 0.3 W.
Compare: Ford Coyote firing order 1-3-7-2-6-5-4-8, Ford 5.0 HO 1-5-4-2-6-3-7-8, sequential snake 1-2-3-4-8-7-6-5,
and the same average power spread evenly (no bursting)."""
import subprocess, os, sys, json
HS="/opt/arch/HotSpot/hotspot"; W=os.path.dirname(os.path.abspath(sys.argv[0])) if False else "/tmp/v8hs"
mm=1e-3; cw=2*mm
blocks=[]
for i in range(4):   # bank A: cyl 1..4 left->right, top row
    blocks.append((f"c{i+1}",cw,cw,(2+2*i)*mm,4*mm))
for i in range(4):   # bank B: cyl 5..8, bottom row
    blocks.append((f"c{i+5}",cw,cw,(2+2*i)*mm,2*mm))
blocks+= [("fbot",12*mm,2*mm,0,0),("ftop",12*mm,2*mm,0,6*mm),("fl",2*mm,4*mm,0,2*mm),("fr",2*mm,4*mm,10*mm,2*mm)]
with open(f"{W}/die.flp","w") as f:
    for b in blocks: f.write("%s\t%.6f\t%.6f\t%.6f\t%.6f\n"%b)
names=[b[0] for b in blocks]
orders={"coyote_13726548":[1,3,7,2,6,5,4,8],"ho50_15426378":[1,5,4,2,6,3,7,8],"snake_12348765":[1,2,3,4,8,7,6,5]}
Pb=float(os.environ.get("PB","40")); idle=0.3; fill=2.0  # W
def run(tag,rows,dt):
    p=f"{W}/{tag}.ptrace"
    with open(p,"w") as f:
        f.write("\t".join(names)+"\n")
        for r in rows: f.write("\t".join(f"{x:.4f}" for x in r)+"\n")
    cfg=["-c",f"{W}/example.config","-materials_file",f"{W}/example.materials","-f",f"{W}/die.flp","-model_type",os.environ.get("MODEL","block"),"-grid_rows","64","-grid_cols","64","-sampling_intvl",str(dt)]
    subprocess.run([HS,*cfg,"-p",p,"-steady_file",f"{W}/{tag}.steady"],check=True,capture_output=True)
    subprocess.run([HS,*cfg,"-p",p,"-init_file",f"{W}/{tag}.steady","-o",f"{W}/{tag}.ttrace"],check=True,capture_output=True)
    lines=open(f"{W}/{tag}.ttrace").read().split("\n")
    hdr=lines[0].split(); data=[list(map(float,l.split())) for l in lines[1:] if l.strip()]
    tail=data[len(data)//2:]
    core_idx=[hdr.index(f"c{i}") for i in range(1,9)]
    peak=max(max(r[j] for j in core_idx) for r in tail)-273.15
    return peak
res={}
fills={"fbot":fill/4,"ftop":fill/4,"fl":fill/4,"fr":fill/4}
for period_ms in [float(x) for x in os.environ.get("PERIODS","40 8 1 0.2").split()]:
    slot=period_ms/8/1000; sub=10; dt=slot/sub; nper=int(os.environ.get("NPER","0")) or max(40,int(0.4/(period_ms/1000)))
    nper=min(nper,400)
    for name,order in orders.items():
        rows=[]
        for _ in range(nper):
            for cyl in order:
                row=[Pb if n==f"c{cyl}" else (idle if n.startswith("c") else fills[n]) for n in names]
                rows+= [row]*sub
        res[(period_ms,name)]=run(f"{name}_{period_ms}",rows,dt)
    avg=Pb/8+idle*7/8
    rows=[[avg if n.startswith("c") else fills[n] for n in names]]*200
    res[(period_ms,"even_avg")]=run(f"even_{period_ms}",rows,dt)
    print(period_ms, {k[1]:round(v,2) for k,v in res.items() if k[0]==period_ms}, flush=True)
