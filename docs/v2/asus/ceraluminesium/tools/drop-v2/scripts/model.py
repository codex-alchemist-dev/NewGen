"""Build CalculiX explicit drop models of the Ceraluminesium V2 wall.
Phone: 150x72x8 mm rounded box = Minkowski(rounded rect, core corner radius 1 mm) + sphere(4 mm):
plan corner radius 5 mm at mid-thickness, side profile radius 4 mm (fully rounded rail). Half model z>=0.
Modes: corner (CoM over corner), edge (CoM over long side; plane-strain slice), flat (CoM over face; 1-D column)."""
import numpy as np, sys, json
sys.path.insert(0,'/opt/sim/dv2/lib')
from hexmesh import Mesh, wrap
from materials import LAYERS, mat_cards, niti_case
import residual
M_PHONE=0.220e-3
MS_L=0.06
DT_TARGET=1.05e-8  # s, element dt estimate floor for selective mass scaling outside the contact zone   # tonne
V0=9900.0          # mm/s (5 m)
def graded(L,x0,h0=0.1,zone=1.5,rate=0.25,hmax=1.0):
    """node positions on [0,L], spacing h0 within zone of x0, growing linearly."""
    def h(x): d=max(abs(x-x0)-zone,0); return min(h0+rate*d,hmax)
    pts=[x0]; x=x0
    while x<L: x=min(x+h(x),L); pts.append(x)
    x=x0
    while x>0: x=max(x-h(x),0); pts.insert(0,x)
    p=np.array(pts)
    if len(p)>2 and p[1]-p[0]<0.3*(p[2]-p[1]): p=np.delete(p,1)
    if len(p)>2 and p[-1]-p[-2]<0.3*(p[-2]-p[-3]): p=np.delete(p,-2)
    return p
def depths():
    d=[0.0]; lay=[]
    for name,t,n in LAYERS:
        for k in range(n): d.append(d[-1]+t/n); lay.append(name)
    return np.array(d),lay
# ---------- core curve near the (+x,+y) corner ----------
LX=10.0; LY=10.0; R=4.0; RC=1.0; CX,CY=70.0,31.0
def curve(sigma):
    """sigma: arc length along the equator curve (offset R from core). returns core point, plan normal."""
    L1=LX; L2=(R+RC)*np.pi/2
    if sigma<=L1: return np.array([CX-LX+sigma,CY+RC]),np.array([0.,1.])
    if sigma<=L1+L2:
        th=np.pi/2-(sigma-L1)/(R+RC); return np.array([CX+RC*np.cos(th),CY+RC*np.sin(th)]),np.array([np.cos(th),np.sin(th)])
    s=sigma-L1-L2; return np.array([CX+RC,CY-s]),np.array([1.,0.])
W=6.0; RCIN=3.0
def inner(sigma):
    L1=LX; L2=(R+RC)*np.pi/2
    if sigma<=L1: f=sigma/L1; return np.array([CX-LX+f*(CX+RC-W-RCIN-(CX-LX)),CY+RC-W])
    if sigma<=L1+L2:
        th=np.pi/2-(sigma-L1)/(R+RC); c=np.array([CX+RC-W-RCIN,CY+RC-W-RCIN]); return c+RCIN*np.array([np.cos(th),np.sin(th)])
    f=(sigma-L1-L2)/LY; return np.array([CX+RC-W,CY+RC-W-RCIN-f*(LY-RCIN+0)*1.0])
def build(mode,case='A',tsf=400.0,granite_plastic=False,t_end=60e-6,out='job',eig=0.0,frq=500,frqf=2660,near_r=3.0,implicit=False,dt0=1e-6,dtmax=4e-6,penalty=1e7,layer_ms=None):
    import materials as _mt
    _rho0=dict(_mt.RHO)
    if layer_ms:
        for k,f in layer_ms.items(): _mt.RHO[k]=_rho0[k]*f
    try:
        return _build(mode,case,tsf,granite_plastic,t_end,out,eig,frq,frqf,near_r,implicit,dt0,dtmax,penalty,layer_ms)
    finally:
        _mt.RHO.clear(); _mt.RHO.update(_rho0)
def _build(mode,case,tsf,granite_plastic,t_end,out,eig,frq,frqf,near_r,implicit,dt0,dtmax,penalty,layer_ms):
    m=Mesh(); d,lay=depths(); nd=len(d)
    Lphi=R*np.pi/2
    if mode=='corner':
        L1=LX; L2=(R+RC)*np.pi/2; Ltot=L1+L2+LY
        th0=np.arctan2(CY,CX); s0=L1+(np.pi/2-th0)*(R+RC)
        S=graded(Ltot,s0)
        U=graded(Lphi+W,0.0,zone=1.2)
    elif mode=='edge':
        S=np.array([0.0,0.1]); U=graded(Lphi+W,0.0,zone=1.2)
    else:
        S=np.array([0.0,0.1]); U=np.array([0.0,0.1])
    G=np.zeros((len(S),len(U),nd,3)); NRM=np.zeros_like(G)
    for i,s in enumerate(S):
        if mode=='corner': c,N=curve(s); ci=inner(s)
        elif mode=='edge': c,N=np.array([s,32.0]),np.array([0.,1.]); ci=np.array([s,32.0-W])
        for j,u in enumerate(U):
            for k,dd in enumerate(d):
                r=R-dd
                if mode=='flat':
                    G[i,j,k]=[s,u,4.0-dd]; NRM[i,j,k]=[0,0,1]; continue
                if u<=Lphi:
                    ph=u/R; G[i,j,k,:2]=c+r*np.cos(ph)*N; G[i,j,k,2]=r*np.sin(ph); NRM[i,j,k]=[np.cos(ph)*N[0],np.cos(ph)*N[1],np.sin(ph)]
                else:
                    f=(u-Lphi)/W; G[i,j,k,:2]=(1-f)*c+f*ci; G[i,j,k,2]=r; NRM[i,j,k]=[0,0,1]
    # orientation check (k = depth, outward->inward)
    def jac(G):
        a=G[1,0,0]-G[0,0,0]; b=G[0,1,0]-G[0,0,0]; c=G[0,0,1]-G[0,0,0]; return np.dot(np.cross(a,b),c)
    flipj=jac(G)<0
    if flipj: G=G[:,::-1]; NRM=NRM[:,::-1]; U=U[::-1]
    pid,peid=m.add_block('PHONE',G)
    # contact frame
    if mode=='corner': n=np.array([np.cos(th0),np.sin(th0),0.]); P0=np.array([CX+5*np.cos(th0),CY+5*np.sin(th0),0.])
    elif mode=='edge': n=np.array([0.,1.,0.]); P0=np.array([0.,36.,0.])
    else: n=np.array([0.,0.,1.]); P0=np.array([0.,0.,4.])
    gap=0.002
    # granite block
    if mode=='corner':
        tvec=np.cross(np.array([0,0,1.]),n); A=graded(15.0,0.0,h0=0.12,zone=1.0,rate=0.6,hmax=3.0); B=graded(20.0,10.0,h0=0.15,zone=1.6,rate=0.6,hmax=3.0)-10.0; Cc=graded(10.0,0.0,h0=0.15,zone=1.6,rate=0.6,hmax=3.0)
        GG=P0+gap*n+A[None,None,:,None]*n+B[:,None,None,None]*tvec+Cc[None,:,None,None]*np.array([0,0,1.])
    elif mode=='edge':
        A=graded(20.0,0.0,zone=1.0,rate=0.45,hmax=2.5); Cc=graded(12.0,0.0,zone=1.5,rate=0.45,hmax=2.5); B=S
        GG=np.zeros((len(B),len(Cc),len(A),3)); GG[...,0]=B[:,None,None]; GG[...,1]=36.0+gap+A[None,None,:]; GG[...,2]=Cc[None,:,None]
    else:
        A=np.concatenate([np.linspace(0,1,21),np.geomspace(1,300,160)[1:]]); GG=np.zeros((2,2,len(A),3))
        GG[...,0]=S[:,None,None]; GG[...,1]=U[None,:,None]; GG[...,2]=4.0+gap+A[None,None,:]
    if jac(GG)<0: GG=GG[:,::-1]
    gid,geid=m.add_block('GRANITE',GG)
    # sets
    li=np.array(lay)
    for name,_,_ in LAYERS: m.elsets['E'+name]=peid[:,:,li==name]
    _X=m.coords(); _C=m.conn()
    m.elsets['EGRANITE']=geid
    m.face_surface('SPH',peid[:,:,0],'kmin'); m.face_surface('SGR',geid[:,:,0],'kmin')
    m.nsets['NPHONE']=pid; m.nsets['GFIX']=gid[:,:,-1]; m.nsets['NGRANITE']=gid
    X=m.coords()
    if mode=='corner':
        cut=np.concatenate([pid[0].ravel(),pid[-1].ravel(),pid[:,(0 if flipj else -1)].ravel()])
        m.nsets['ZSYM']=np.concatenate([pid[:,(-1 if flipj else 0)].ravel(),gid[:,0,:].ravel()])
    elif mode=='edge':
        cut=pid[:,(0 if flipj else -1)].ravel(); m.nsets['ZSYM']=np.concatenate([pid[:,(-1 if flipj else 0)].ravel(),gid[:,0,:].ravel()])
        m.nsets['XSYM']=np.concatenate([pid.ravel(),gid.ravel()])
    else:
        cut=pid[:,:,-1].ravel(); m.nsets['XYSYM']=np.concatenate([pid.ravel(),gid.ravel()])
    m.nsets['CUT']=cut
    for k in ('ZSYM','XSYM','XYSYM'):
        if k in m.nsets: m.nsets[k]=np.setdiff1d(np.unique(np.asarray(m.nsets[k]).ravel()),cut)
    # near-contact element set (centroid within near_r of P0)
    C=m.conn(); cent=X[C[1:]].mean(1); dist=np.linalg.norm(cent-P0,axis=1)
    pe=peid.ravel(); near=pe[dist[pe-1]<near_r]
    m.elsets['NEAR']=near
    outer_nodes=np.unique(pid[:,:,0].ravel()); m.nsets['NFRD']=outer_nodes[np.linalg.norm(X[outer_nodes]-P0,axis=1)<4.0] if mode=='corner' else np.unique(pid.ravel())
    for nm in ['NITI','L2','AL','MG']: m.elsets['NEAR_'+nm]=np.intersect1d(np.asarray(m.elsets['E'+nm]).ravel(),near)
    gnear=geid.ravel(); m.elsets['GNEAR']=gnear[dist[gnear-1]<near_r][:4000]
    # selective mass scaling of small elements away from the contact zone
    P=X[C[1:]]
    def _ar(a,b,c,d): return 0.5*np.linalg.norm(np.cross(P[:,c]-P[:,a],P[:,d]-P[:,b]),axis=1)
    Amax=np.stack([_ar(*f) for f in [(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]],1).max(1)
    Vol=np.abs(np.einsum('ij,ij->i',np.cross(P[:,1]-P[:,0],P[:,3]-P[:,0]),P[:,4]-P[:,0])); Lch=Vol/Amax
    import materials as _mt
    nc=niti_case(case); Emod={'SKIN':_mt.E_sap,'NITI':nc['E'],'L4':_mt.cer[0.95][0],'L3':_mt.cer[0.70][0],'L2':_mt.cer[0.30][0],'AL':_mt.E_al,'MG':45e3}
    lay_e={}
    for nm,_,_ in LAYERS:
        for e in np.asarray(m.elsets['E'+nm]).ravel(): lay_e[e]=nm
    dte={e:Lch[e-1]/np.sqrt(Emod[lay_e[e]]/_mt.RHO[lay_e[e]]) for e in pe}
    DT_T=DT_TARGET
    BK=[1,1.5,2,3,4,6,9,12,16,25,36,50,100,200,400,1000,3000]; scale={}
    for e in pe:
        f=1.0
        if dist[e-1]>=near_r and dte[e]<DT_T: f=(DT_T/dte[e])**2
        scale[e]=min([b for b in BK if b>=f-1e-9] or [BK[-1]])
    m.mscale=scale
    for name,_,_ in LAYERS:
        es=np.asarray(m.elsets['E'+name]).ravel()
        for b in BK:
            sel=[e for e in es if scale[e]==b]
            if sel: m.elsets[f'E{name}_MS{BK.index(b)}']=sel
    m.write(out+'_mesh.inp')
    # masses
    vol=0; rho={'SKIN':3.98e-9,'NITI':6.45e-9,'L4':3.9e-9,'L3':3.5e-9,'L2':3.1e-9,'AL':2.70e-9,'MG':1.81e-9}
    def hexvol(c):
        p=X[c]; return abs(np.dot(np.cross(p[1]-p[0],p[3]-p[0]),p[4]-p[0]))  # approx (parallelepiped)
    mshell=sum(hexvol(C[e])*rho[l] for e,l in zip(peid.reshape(-1,peid.shape[2]).ravel(),np.tile(li,peid.shape[0]*peid.shape[1])))
    if mode=='corner': mref=M_PHONE/2
    elif mode=='edge': mref=M_PHONE/2*(S[-1]-S[0])/140.0
    else: mref=M_PHONE*abs(S[-1]-S[0])*abs(U[-1]-U[0])/9088.0
    mmass=max(mref-mshell,1e-12)
    # residual stresses
    residual.T_SF=tsf; T=niti_case(case)['T']; sres,_=residual.laminate(case,eig,T)
    BKUSED={k[1:]:[1,1.5,2,3,4,6,9,12,16,25,36,50,100,200,400,1000,3000][int(k.split('_MS')[1])] for k in m.elsets if '_MS' in k}
    ref=m.nn+1; rot=m.nn+2
    Xc=X; nrm_el=NRM[:-1,:-1,:-1]  # approx normal per element (corner node)
    lines=[]
    eflat=peid.ravel(); nflat=nrm_el.reshape(-1,3); lflat=np.tile(li,peid.shape[0]*peid.shape[1])
    for e,nv,l in zip(eflat,nflat,lflat):
        s=sres[l]; nv=nv/np.linalg.norm(nv); T_=s*(np.eye(3)-np.outer(nv,nv))
        lines.append(f"{e},1,{T_[0,0]:.5g},{T_[1,1]:.5g},{T_[2,2]:.5g},{T_[0,1]:.5g},{T_[0,2]:.5g},{T_[1,2]:.5g}\n")
    bcs="GFIX,1,3\n"
    if 'ZSYM' in m.nsets: bcs+="ZSYM,3,3\n"
    if mode=='edge': bcs+="XSYM,1,1\n"
    if mode=='flat': bcs+="XYSYM,1,2\n"
    if mode in('corner','edge'): bcs+=f"{ref},3,3\n"
    if mode=='edge': bcs+=f"{ref},1,1\n"
    if mode=='flat': bcs+=f"{ref},1,2\n"
    bcs+=f"{rot},1,3\n"
    v=V0*n
    deck=f"""*INCLUDE,INPUT={out}_mesh.inp
*NODE,NSET=REF
{ref},{P0[0]-10*n[0]:.6g},{P0[1]-10*n[1]:.6g},{P0[2]-10*n[2]:.6g}
*NODE,NSET=ROT
{rot},{P0[0]-10*n[0]:.6g},{P0[1]-10*n[1]:.6g},{P0[2]-10*n[2]:.6g}
*ELEMENT,TYPE=MASS,ELSET=EMASS
{m.ne+1},{ref}
*MASS,ELSET=EMASS
{mmass:.6g}
{mat_cards(case,granite_plastic,BKUSED)}"""+''.join(f"*SOLID SECTION,ELSET={k},MATERIAL={k[1:]}\n" for k in m.elsets if '_MS' in k)+f"""*SOLID SECTION,ELSET=EGRANITE,MATERIAL=GRANITE
*RIGID BODY,NSET=CUT,REF NODE={ref},ROT NODE={rot}
*SURFACE INTERACTION,NAME=SI
*SURFACE BEHAVIOR,PRESSURE-OVERCLOSURE=LINEAR
{penalty:.3g}
*CONTACT PAIR,INTERACTION=SI,TYPE=NODE TO SURFACE
SPH,SGR
*INITIAL CONDITIONS,TYPE=VELOCITY
NPHONE,1,{v[0]:.6g}
NPHONE,2,{v[1]:.6g}
NPHONE,3,{v[2]:.6g}
REF,1,{v[0]:.6g}
REF,2,{v[1]:.6g}
REF,3,{v[2]:.6g}
*INITIAL CONDITIONS,TYPE=STRESS
{''.join(lines)}*BOUNDARY
{bcs}*STEP,INC=100000000{',NLGEOM' if implicit else ''}
{'*DYNAMIC,ALPHA=-0.05' if implicit else '*DYNAMIC,EXPLICIT'}
{(f'{dt0:.3g},{t_end:.4g},1e-9,{dtmax:.3g}') if implicit else f'1.e-9,{t_end:.4g}'}
*NODE PRINT,NSET=REF,FREQUENCY=FRQ
U,V
*EL PRINT,ELSET=ESKIN,FREQUENCY=FRQ
S
*EL PRINT,ELSET=EL4,FREQUENCY=FRQ
S
*EL PRINT,ELSET=EL3,FREQUENCY=FRQ
S
*EL PRINT,ELSET=NEAR_NITI,FREQUENCY=FRQ
S,E
*EL PRINT,ELSET=NEAR_NITI,FREQUENCY=FRQ
PEEQ
*EL PRINT,ELSET=NEAR_L2,FREQUENCY=FRQ
S,PEEQ
*EL PRINT,ELSET=NEAR_AL,FREQUENCY=FRQ
S,PEEQ
*EL PRINT,ELSET=NEAR_MG,FREQUENCY=FRQ
S,PEEQ
*EL PRINT,ELSET=GNEAR,FREQUENCY=FRQ
S
*NODE FILE,NSET=NFRD,FREQUENCY=FRQ
U
*END STEP
"""
    deck=deck.replace("FRQF",str(1 if implicit else frqf)).replace("FRQ",str(1 if implicit else frq))
    open(out+'.inp','w').write(deck)
    madd=sum((scale[e]-1)*hexvol(C[e])*rho[l] for e,l in zip(peid.reshape(-1,peid.shape[2]).ravel(),np.tile(li,peid.shape[0]*peid.shape[1])))
    meta=dict(layer_mass_scaling=layer_ms,mass_scaling_added_tonne=float(madd),mass_scaled_elems=int(sum(1 for v in scale.values() if v>1)),mode=mode,case=case,tsf=tsf,granite_plastic=granite_plastic,ne=int(m.ne),nn=int(m.nn),mref=mref,mshell=float(mshell),mmass=mmass,P0=P0.tolist(),n=n.tolist(),residual={k:float(v) for k,v in sres.items()},ref=int(ref),t_end=t_end)
    json.dump(meta,open(out+'_meta.json','w'),indent=1); return meta
if __name__=='__main__':
    import argparse; p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('--case',default='A'); p.add_argument('--tsf',type=float,default=400.)
    p.add_argument('--gp',action='store_true'); p.add_argument('--tend',type=float,default=60e-6); p.add_argument('--out',default='job')
    a=p.parse_args(); print(build(a.mode,a.case,a.tsf,a.gp,a.tend,a.out))
