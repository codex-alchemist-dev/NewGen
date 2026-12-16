# Round 67: mid-pad debris. Uses round 66's model (copied, read-only, in tilt_copy.py).
# A particle props the pad off; contact is lost inside radius r_loss (set by plate stiffness, A: 10-40 mm).
# Round 66: tilted-dock / debris partial contact on the 300 cm2 thermal-gate pad (canon VC-fin dock).
# Two-layer 2D steady model, 5 mm cells, 200 x 150 mm pad:
#  laptop VC (lid->pad, in-plane k_eff 10,000 W/mK x 3 mm (A)), heat 2 kW in over a 60 x 70 mm die footprint at centre
#  contact h = 1/(0.0023 K/W * 0.03 m2) per area where touching (r61 chain), 0 in the gap; tilt = h ramps to 0 linearly
#  dock VC (fin VC, same k_eff (A)) -> coolant/vapor at 37.5 C through 0.0008 K/W spread uniformly (canon base)
import numpy as np
nx,ny,d=40,30,0.005; A=nx*ny*d*d
kt=10000*0.003; h0=1/(0.0023*A); hs=1/(0.0008*A); Tv=37.5; P=2000.0
def idx(l,i,j): return l*nx*ny+j*nx+i
def solve(hmap, k=kt):
    N=2*nx*ny; M=np.zeros((N,N)); b=np.zeros(N)
    src=np.zeros((ny,nx)); src[ny//2-7:ny//2+7, nx//2-6:nx//2+6]=1; src*=P/src.sum()
    for l in (0,1):
        for j in range(ny):
            for i in range(nx):
                r=idx(l,i,j)
                for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
                    ii,jj=i+di,j+dj
                    if 0<=ii<nx and 0<=jj<ny: M[r,r]+=k; M[r,idx(l,ii,jj)]-=k
                g=hmap[j,i]*d*d
                M[r,r]+=g; M[r,idx(1-l,i,j)]-=g
                if l==0: b[r]+=src[j,i]
                else: M[r,r]+=hs*d*d; b[r]+=hs*d*d*Tv
    T=np.linalg.solve(M,b); return T[:nx*ny].reshape(ny,nx), T[nx*ny:].reshape(ny,nx)
def hmap(f,kind):
    h=np.full((ny,nx),h0); cut=int(round(f*nx))
    if cut==0: return h
    if kind=="gap": h[:, :cut]=0
    else:  # tilt: contact pressure ramps from 0 at the edge across 2*cut cells, area-equivalent loss ~ f
        for i in range(min(nx,2*cut)): h[:,i]=h0*i/(2*cut)
    return h

TL0,TD0=solve(hmap(0,"gap")); base=TL0.max()
sens={"centre":(ny//2,nx//2),"N edge":(1,nx//2),"S edge":(ny-2,nx//2),"W edge":(ny//2,1),"E edge":(ny//2,nx-2)}
yy,xx=np.mgrid[0:ny,0:nx]; cx=(xx+0.5)*d; cy=(yy+0.5)*d
for place,(px,py) in (("under die (centre)",(0.100,0.075)),("off-die (60 mm from centre)",(0.160,0.075))):
  for r in (0.010,0.020,0.030,0.040):
    h=np.full((ny,nx),h0); h[(cx-px)**2+(cy-py)**2<r*r]=0
    TL,TD=solve(h); rise=TL.max()-base
    whole=(TL.mean()-TD.mean())/(TL0.mean()-TD0.mean())
    reads=" ".join(f"{n}:{(TL[p]-TD[p])/(TL0[p]-TD0[p]):.2f}x" for n,p in sens.items())
    hit=any(((TL[p]-TD[p])/(TL0[p]-TD0[p]))>(1.5 if n=="centre" else 3.5) for n,p in sens.items()) or whole>2.4
    print(f"{place:28s} r {r*1e3:2.0f} mm ({np.pi*r*r/0.03:5.1%} of pad): VC peak +{rise:5.2f} K -> Tj {94.7+rise:5.1f} ({98.6+rise:5.1f} A4); whole {whole:.2f}x; {reads}; 5-pair rule {'HOLD' if hit else 'pass'}")
