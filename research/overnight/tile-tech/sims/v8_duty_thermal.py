"""V8 HyperBOOST duty-cycle thermal check (axisymmetric r-z finite volume, implicit Euler).
Question: if one UHP core fires for a slot then rests while 7 neighbours take turns,
how much higher can its burst power be than its continuous power for the same peak temperature?
Stack (assumptions, stated in dossier): die 100 um (k=450 W/mK, 3x Si per V1 GaNSi claim),
TIM 25 um k=30 (liquid metal), Cu spreader 2 mm k=390, cold plate h=2e4 W/m2K (dock).
Hot spot = core of area A (disc). Domain radius 12 mm, adiabatic sides."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl, sys, json
def build(A_mm2):
    rc=np.sqrt(A_mm2/np.pi)*1e-3
    layers=[(100e-6,450,1.63e6,10),(25e-6,30,2.0e6,3),(2e-3,390,3.45e6,16)]
    R=12e-3; nr=90
    rf=np.concatenate([np.linspace(0,rc*1.5,40,endpoint=False),np.geomspace(rc*1.5,R,nr-39)])
    rmid=0.5*(rf[1:]+rf[:-1]); dr=np.diff(rf); nr=len(rmid)
    zs=[];ks=[];cs=[]
    for t,k,c,n in layers:
        zs+= [t/n]*n; ks+=[k]*n; cs+=[c]*n
    dz=np.array(zs); kz=np.array(ks); cz=np.array(cs); nz=len(dz)
    N=nr*nz; idx=lambda i,j:j*nr+i
    vol=np.outer(dz,np.pi*(rf[1:]**2-rf[:-1]**2))  # nz x nr
    rows=[];cols=[];vals=[]; diag=np.zeros(N)
    for j in range(nz):
        for i in range(nr):
            p=idx(i,j)
            if i<nr-1:
                Ar=2*np.pi*rf[i+1]*dz[j]; G=Ar/((rf[i+1]-rmid[i])/kz[j]+(rmid[i+1]-rf[i+1])/kz[j])
                q=idx(i+1,j); rows+= [p,q]; cols+=[q,p]; vals+=[G,G]; diag[p]-=G; diag[q]-=G
            if j<nz-1:
                Az=np.pi*(rf[i+1]**2-rf[i]**2); G=Az/(dz[j]/2/kz[j]+dz[j+1]/2/kz[j+1])
                q=idx(i,j+1); rows+=[p,q]; cols+=[q,p]; vals+=[G,G]; diag[p]-=G; diag[q]-=G
            if j==nz-1:
                Az=np.pi*(rf[i+1]**2-rf[i]**2); G=1/(1/(2e4*Az)+dz[j]/2/(kz[j]*Az)); diag[p]-=G
    K=sp.csr_matrix((vals,(rows,cols)),shape=(N,N))+sp.diags(diag)
    C=(vol*cz[:,None]).ravel()
    src=np.zeros(N); hot=rmid<rc
    for i in np.where(hot)[0]: src[idx(i,0)]=np.pi*(rf[i+1]**2-rf[i]**2)
    src/=src.sum()
    probe=idx(0,0)
    return K,C,src,probe
def run(A,period,duty,P=1.0,dt=None,cycles=12):
    K,C,src,probe=build(A)
    dt=dt or period/200
    M=sp.diags(C/dt)-K; solve=spl.factorized(M.tocsc())
    T=np.zeros(len(C)); peak=0
    nsteps=int(round(period/dt))
    for c in range(cycles):
        for s in range(nsteps):
            on = (s < duty*nsteps)
            T=solve(C/dt*T + (P*src if on else 0))
            if c==cycles-1: peak=max(peak,T[probe])
    return peak
def steady(A,P=1.0):
    K,C,src,probe=build(A); T=spl.spsolve(-K.tocsc(),P*src); return T[probe]
out={}
for A in [2.5]:
    s=steady(A); out['A_mm2']=A; out['steady_K_per_W']=s
    for cycle_ms in [8,40]:
        for duty in [1/8,3/8]:
            pk=run(A,cycle_ms*1e-3,duty)
            out[f'cycle{cycle_ms}ms_duty{duty:.3f}']={'peak_K_per_W':pk,'burst_power_multiplier':s/pk}
print(json.dumps(out,indent=1))
