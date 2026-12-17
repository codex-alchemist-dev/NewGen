# L6 noise lever: per-tile noise detector; noisy tile-planes go (a) raw planar, or (b) bit-plane split: k low bits raw + high bits delta+zstd
import numpy as np, glob, json, sys
sys.path.insert(0,'/tmp/ptsrc')
from measure_lib import lin, puretone, cctx, T
from PIL import Image
rng=np.random.default_rng(1)
def code(pl):
    if (pl==pl.flat[0]).all(): return 3,'const'
    d=np.diff(pl.astype(np.int32),axis=1,prepend=0).astype(np.int16)
    base=len(cctx.compress(d.tobytes()))+2
    r=np.abs(np.diff(pl.astype(np.int32),axis=1)).mean()      # detector: mean |delta|
    if r<24: return base,'clean'
    raw=pl.size*2+2
    best=base
    for k in (4,5,6,7):
        hi=(pl>>k).astype(np.int32); dh=np.diff(hi,axis=1,prepend=0).astype(np.int16)
        split=len(cctx.compress(dh.tobytes()))+(pl.size*k+7)//8+3
        best=min(best,split)
    return (base,raw,best),'noisy'
out={}
for f in sorted(glob.glob('/tmp/pt/shots/*_0.png')):
    n=f.split('/')[-1][:-6]; rgb=lin(np.asarray(Image.open(f).convert('RGB'),np.float64)).astype(np.float32)
    p=np.clip(np.round(puretone(rgb,'b')*65535),0,65535).astype(np.uint16)
    p=np.clip(p.astype(np.int32)+np.where(p>0,rng.integers(-32,33,p.shape),0),0,65535).astype(np.uint16)
    H,W=p.shape[:2]; H-=H%T; W-=W%T; raw=H*W*12
    tot={'zstd':0,'rawpath':0,'split':0}; noisy=0; n_tp=0
    for y in range(0,H,T):
        for x in range(0,W,T):
            for ch in range(6):
                c,kind=code(p[y:y+T,x:x+T,ch]); n_tp+=1
                if kind=='noisy':
                    noisy+=1; b,rw,sp=c; tot['zstd']+=b; tot['rawpath']+=rw; tot['split']+=sp
                else:
                    for k in tot: tot[k]+=c
    out[n]={k:raw/v for k,v in tot.items()}; out[n]['noisy_share']=noisy/n_tp
    print(n,{k:round(v,3) for k,v in out[n].items()},flush=True)
json.dump(out,open('/tmp/pt/results3.json','w'),indent=1)
