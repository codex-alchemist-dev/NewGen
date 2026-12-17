import numpy as np, glob, json, sys
sys.path.insert(0,'/tmp/ptsrc')
from measure_lib import lin, puretone, cctx, T
from PIL import Image
rng=np.random.default_rng(1)
def stats(p):
    H,W=p.shape[:2]; H-=H%T; W-=W%T; p=p[:H,:W]; raw=H*W*12; comp=0; const=0; n=0; mz=0; mn=0
    for y in range(0,H,T):
        for x in range(0,W,T):
            t=p[y:y+T,x:x+T]
            for ch in range(6):
                pl=t[...,ch]; n+=1
                if ch>=3: mn+=1
                if (pl==pl.flat[0]).all():
                    const+=1; comp+=3
                    if ch>=3 and pl.flat[0]==0: mz+=1
                else:
                    d=np.diff(pl.astype(np.int32),axis=1,prepend=0).astype(np.int16); comp+=len(cctx.compress(d.tobytes()))+2
    return raw/comp, const/n, mz/mn
out={}
for f in sorted(glob.glob('/tmp/pt/shots/*_0.png')):
    n=f.split('/')[-1][:-6]; rgb=lin(np.asarray(Image.open(f).convert('RGB'),np.float64)).astype(np.float32)
    r={}
    for v in ('a','b'):
        p=np.clip(np.round(puretone(rgb,v)*65535),0,65535).astype(np.uint16)
        r[v]=stats(p)
        noisy=p.astype(np.int32)+np.where(p>0,rng.integers(-32,33,p.shape),0)
        r[v+'_noise']=stats(np.clip(noisy,0,65535).astype(np.uint16))
    out[n]=r; print(n,{k:tuple(round(x,3) for x in v) for k,v in r.items()},flush=True)
json.dump(out,open('/tmp/pt/results2.json','w'),indent=1)
