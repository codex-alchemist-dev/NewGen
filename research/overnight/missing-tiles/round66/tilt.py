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
TL0,TD0=solve(hmap(0,"gap")); base_peak=TL0.max()
print(f"nominal: laptop VC peak {TL0.max():.2f} C, mean {TL0.mean():.2f}; dock mean {TD0.mean():.2f}; R_est {(TL0.mean()-TD0.mean())/P:.4f} K/W")
sens={"centre":(ny//2,nx//2),"gap-edge mid":(ny//2,1),"far-edge mid":(ny//2,nx-2),"corner gap":(1,1),"corner far":(ny-2,nx-2)}
for kind in ("gap","tilt"):
  for f in (0.1,0.2,0.3,0.5):
    TL,TD=solve(hmap(f,kind)); rise=TL.max()-base_peak
    reads=" ".join(f"{n}:{(TL[p]-TD[p])/(TL0[p]-TD0[p]):.2f}x" for n,p in sens.items())
    print(f"{kind:4s} {f:.0%}: laptop VC peak +{rise:.2f} K -> B6c Tj {94.7+rise:.1f} C ({98.6+rise:.1f} with A4); pair reads vs own nominal: {reads}")

print("model is linear, so each pair's ratio is the same at 1 kW as at 2 kW; round 65's transient estimator applies per pair")
print("4-pair layout = centre + gap-edge mid on each of the 4 edges is symmetric; here one edge is shown, the other 3 behave like far-edge")
