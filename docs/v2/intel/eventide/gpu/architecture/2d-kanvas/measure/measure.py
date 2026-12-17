import numpy as np, glob, zstandard as zs, json, sys
from PIL import Image
T=64; cctx=zs.ZstdCompressor(level=3)
def lin(u8):
    c=u8/255.0; return np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4)
def puretone(rgb,variant):
    # returns planes R,G,B,C,M,Y (float 0..1). C=G+B, M=R+B, Y=R+G (idealised complements)
    idx=np.argsort(-rgb,axis=2); s=np.take_along_axis(rgb,idx,2); mx,md,mn=s[...,0],s[...,1],s[...,2]
    out=np.zeros(rgb.shape[:2]+(6,),np.float32)
    imax,imid,imin=idx[...,0],idx[...,1],idx[...,2]
    sec=np.array([[0,5,4],[5,0,3],[4,3,0]])[imax,imid]   # R+G->Y(5), R+B->M(4), G+B->C(3)
    I=np.indices(imax.shape)
    if variant=='a':   # achromatic via R+G+B
        out[I[0],I[1],imax]+=mx-md+mn; out[I[0],I[1],imid]+=mn; out[I[0],I[1],imin]+=mn; out[I[0],I[1],sec]+=md-mn
    else:              # fewest tones: achromatic via secondary + its complement
        out[I[0],I[1],imax]+=mx-md; out[I[0],I[1],imin]+=mn; out[I[0],I[1],sec]+=md
    return out
def measure(img,variant):
    rgb=lin(np.asarray(img.convert('RGB'),np.float64)).astype(np.float32)
    p=np.clip(np.round(puretone(rgb,variant)*65535),0,65535).astype(np.uint16)
    H,W=p.shape[:2]; H-=H%T; W-=W%T; p=p[:H,:W]
    raw=H*W*12; comp=0; zero=[0,0]; tot=[0,0]; rgbc=0; rgbraw=H*W*6
    for y in range(0,H,T):
        for x in range(0,W,T):
            t=p[y:y+T,x:x+T]
            for ch in range(6):
                pl=t[...,ch]; k=0 if ch<3 else 1; tot[k]+=1
                if not pl.any(): zero[k]+=1; comp+=1; 
                else:
                    d=np.diff(pl.astype(np.int32),axis=1,prepend=0).astype(np.int16)
                    n=len(cctx.compress(d.tobytes()))+2; comp+=n
                    if ch<3: rgbc+=n
                if ch<3 and not pl.any(): rgbc+=1
    return dict(ratio96=raw/comp, mcy_zero=zero[1]/tot[1], rgb_zero=zero[0]/tot[0], rgb_ratio=rgbraw/rgbc)
res={}
for f in sorted(glob.glob('/tmp/pt/shots/*.png')):
    im=Image.open(f); n=f.split('/')[-1][:-4]
    res[n]={v:measure(im,v) for v in ('a','b')}
    print(n, {v:{k:round(x,3) for k,x in r.items()} for v,r in res[n].items()}, flush=True)
json.dump(res,open('/tmp/pt/results.json','w'),indent=1)
