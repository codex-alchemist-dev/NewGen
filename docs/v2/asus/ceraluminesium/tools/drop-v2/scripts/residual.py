"""Laminate residual stress: equal-biaxial in-plane strain common to all layers, no net in-plane force,
bending restrained (closed shell). sigma_i = E_i/(1-nu_i)*(eps0 - alpha_i*dT - eig_i), capped at yield
(metals, NiTi plateau) by iteration. Stress-free temperature T_SF is an assumption."""
import numpy as np, sys; sys.path.insert(0,'/opt/sim/dv2/lib')
from materials import *
T_SF=400.0
def laminate(case,eig_skin=0.0,T=None):
    n=niti_case(case); T=n['T'] if T is None else T; dT=T-T_SF
    E={'SKIN':(E_sap,nu_sap),'NITI':(n['E'],n['nu']),'L4':cer[0.95],'L3':cer[0.70],'L2':cer[0.30],'AL':(E_al,nu_al),'MG':(45e3,0.35)}
    a=dict(CTE); a['NITI']=n['cte']
    cap={'AL':34.,'MG':160.,'L2':150.,'NITI':(n['s0'] if n['kind']=='SE' else 120.)}
    names=[l[0] for l in LAYERS]; t=np.array([l[1] for l in LAYERS]); M=np.array([E[k][0]/(1-E[k][1]) for k in names])
    th=np.array([a[k]*dT for k in names]); th[0]+=eig_skin
    fixed={}  # capped layers
    for it in range(50):
        free=[i for i,k in enumerate(names) if k not in fixed]
        F=sum(fixed[k]*t[names.index(k)] for k in fixed)
        eps0=(sum(M[i]*th[i]*t[i] for i in free)-F)/sum(M[i]*t[i] for i in free)
        s=np.array([fixed[k] if k in fixed else M[i]*(eps0-th[i]) for i,k in enumerate(names)])
        new=False
        for i,k in enumerate(names):
            if k in cap and k not in fixed and abs(s[i])>cap[k]: fixed[k]=np.sign(s[i])*cap[k]; new=True
        if not new: break
    return dict(zip(names,s)),eps0
def eig_for_target(case,target=-500.0,T=23.0):
    lo,hi=0.0,0.02
    for _ in range(80):
        mid=(lo+hi)/2; s,_=laminate(case,mid,T)
        if s['SKIN']>target: lo=mid
        else: hi=mid
    return (lo+hi)/2
if __name__=='__main__':
    eA=eig_for_target('A',-500.0,23.0)
    print('CTE-only, case A 23C:',{k:round(v,1) for k,v in laminate('A',0,23)[0].items()})
    print('eigenstrain for -500 MPa skin at 23C (case A stack):',eA)
    for c in 'ABC':
        s,e=laminate(c,eA); print(c,{k:round(v,1) for k,v in s.items()}, 'CTE-only skin:',round(laminate(c,0)[0]['SKIN'],1))
