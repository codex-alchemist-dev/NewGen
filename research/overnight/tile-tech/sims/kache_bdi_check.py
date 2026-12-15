#!/usr/bin/env python3
"""K6 compressed residency check: Base-Delta-Immediate (Pekhimenko PACT 2012) + zero-line detection on 64 B lines of real data.
Inputs are real files on this machine (binaries, libraries, a Python heap snapshot via pickle, float arrays).
Reports mean compressed size and effective capacity multiplier with 8 B-granular segments (BDI's practical packing)."""
import sys, struct, os, numpy as np, pickle, glob
def bdi_size(line):
    if line==b"\0"*64: return 1
    if len(set(line[i:i+8] for i in range(0,64,8)))==1: return 8
    best=64
    for base in (8,4,2):
        n=64//base; fmt={8:'<q',4:'<i',2:'<h'}[base]
        vals=[struct.unpack_from(fmt,line,i*base)[0] for i in range(n)]
        for d in (1,2,4):
            if d>=base: continue
            lim=1<<(8*d-1)
            b0=vals[0]
            if all((-lim<=v-b0<lim) or (-lim<=v<lim) for v in vals):
                best=min(best, base+ n*d + (n+7)//8)
    return best
def seg(sz): return -(-sz//8)*8
def run(name,data):
    data=data[:len(data)//64*64][:4<<20]
    sizes=[seg(bdi_size(data[i:i+64])) for i in range(0,len(data),64)]
    r=64*len(sizes)/sum(sizes)
    print(f"{name:40s} lines {len(sizes):7d}  BDI ratio {r:4.2f}x",flush=True); return r
rs=[]
for p in ["/usr/bin/python3.12","/usr/lib/x86_64-linux-gnu/libc.so.6","/usr/lib/x86_64-linux-gnu/libstdc++.so.6"]:
    p=os.path.realpath(p)
    if os.path.exists(p): rs.append(run(os.path.basename(p),open(p,'rb').read()))
heap=pickle.dumps([{"id":i,"name":f"obj{i}","pos":(i*0.5,i*1.5,0.0),"hp":100} for i in range(60000)])
rs.append(run("python object heap (pickled entities)",heap))
rs.append(run("int32 index buffer (mesh-like)",np.repeat(np.arange(0,400000,dtype=np.int32),3).tobytes()))
rs.append(run("fp32 vertex positions (noisy)",np.cumsum(np.random.default_rng(1).normal(0,0.01,1<<20)).astype(np.float32).tobytes()))
rs.append(run("fp16 weights (random normal)",np.random.default_rng(2).normal(0,0.02,1<<21).astype(np.float16).tobytes()))
z=np.zeros(1<<20,np.float32); z[::7]=1.0; rs.append(run("sparse fp32 buffer (1/7 nonzero)",z.tobytes()))
print(f"geomean {np.exp(np.mean(np.log(rs))):.2f}x")

# --- round 4b: add zero-value bitmap (ZVC, 4 B words) and a 1 KB-block LZ (zlib level 1) proxy for the cold IGZO tiers ---
import zlib
def zvc_size(line):
    nz=sum(1 for i in range(0,64,4) if line[i:i+4]!=b"\0\0\0\0"); return 2+4*nz
def best_line(line): return min(seg(bdi_size(line)), seg(zvc_size(line)), 64)
def run2(name,data):
    data=data[:len(data)//1024*1024][:4<<20]
    hot=64*(len(data)//64)/sum(best_line(data[i:i+64]) for i in range(0,len(data),64))
    cold=len(data)/sum(min(1024,len(zlib.compress(data[i:i+1024],1))) for i in range(0,len(data),1024))
    print(f"{name:40s} hot BDI+ZVC {hot:4.2f}x | cold 1KB-LZ {cold:4.2f}x",flush=True); return hot,cold
print("--- 4b ---")
ins=[]
for p in ["/usr/bin/python3.12","/usr/lib/x86_64-linux-gnu/libc.so.6"]:
    ins.append((os.path.basename(p),open(os.path.realpath(p),'rb').read()))
ins+= [("python object heap (pickled)",heap),("int32 index buffer",np.repeat(np.arange(0,400000,dtype=np.int32),3).tobytes()),
 ("fp32 vertex positions",np.cumsum(np.random.default_rng(1).normal(0,0.01,1<<20)).astype(np.float32).tobytes()),
 ("fp16 weights",np.random.default_rng(2).normal(0,0.02,1<<21).astype(np.float16).tobytes()),("sparse fp32 (1/7)",z.tobytes())]
H=[];C=[]
for n,d in ins:
    h,c=run2(n,d); H.append(h); C.append(c)
print(f"geomean hot {np.exp(np.mean(np.log(H))):.2f}x  cold {np.exp(np.mean(np.log(C))):.2f}x")
