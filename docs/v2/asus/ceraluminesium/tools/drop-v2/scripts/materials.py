"""Literature material data for the V2 drop runs (units: MPa, tonne/mm^3, 1/K). See drop-v2/MATERIALS.md for sources."""
import numpy as np
def vrh_trigonal(C11,C12,C13,C33,C44,C14):
    C=np.zeros((6,6)); C[0,0]=C[1,1]=C11; C[2,2]=C33; C[0,1]=C[1,0]=C12; C[0,2]=C[2,0]=C[1,2]=C[2,1]=C13
    C[3,3]=C[4,4]=C44; C[5,5]=(C11-C12)/2; C[0,3]=C[3,0]=C14; C[1,3]=C[3,1]=-C14; C[4,5]=C[5,4]=C14
    S=np.linalg.inv(C)
    KV=(C[0,0]+C[1,1]+C[2,2]+2*(C[0,1]+C[1,2]+C[0,2]))/9; GV=(C[0,0]+C[1,1]+C[2,2]-(C[0,1]+C[1,2]+C[0,2])+3*(C[3,3]+C[4,4]+C[5,5]))/15
    KR=1/(S[0,0]+S[1,1]+S[2,2]+2*(S[0,1]+S[1,2]+S[0,2])); GR=15/(4*(S[0,0]+S[1,1]+S[2,2])-4*(S[0,1]+S[1,2]+S[0,2])+3*(S[3,3]+S[4,4]+S[5,5]))
    K=(KV+KR)/2; G=(GV+GR)/2; E=9*K*G/(3*K+G); nu=(3*K-2*G)/(2*(3*K+G)); return E,nu
def hs_mean(f_c,Kc,Gc,Km,Gm):
    """Hashin-Shtrikman bounds for a 2-phase composite (c=ceramic, m=metal); returns mean E,nu."""
    fm=1-f_c
    KL=Km+f_c/(1/(Kc-Km)+3*fm/(3*Km+4*Gm)); GL=Gm+f_c/(1/(Gc-Gm)+6*fm*(Km+2*Gm)/(5*Gm*(3*Km+4*Gm)))
    KU=Kc+fm/(1/(Km-Kc)+3*f_c/(3*Kc+4*Gc)); GU=Gc+fm/(1/(Gm-Gc)+6*f_c*(Kc+2*Gc)/(5*Gc*(3*Kc+4*Gc)))
    K=(KL+KU)/2; G=(GL+GU)/2; return 9*K*G/(3*K+G),(3*K-2*G)/(2*(3*K+G))
def KG(E,nu): return E/(3*(1-2*nu)),E/(2*(1+nu))
# sapphire single-crystal constants (GPa), Gieske & Barsch 1968
E_sap,nu_sap=vrh_trigonal(497.6,162.6,115.5,501.6,147.2,-22.5); E_sap*=1e3
E_al2o3,nu_al2o3=416e3,0.231         # Munro 1997, sintered alpha-alumina
E_al,nu_al=69e3,0.33                  # 1100-O, ASM Handbook vol 2
Kc,Gc=KG(E_al2o3,nu_al2o3); Km,Gm=KG(E_al,nu_al)
cer={f:hs_mean(f,Kc,Gc,Km,Gm) for f in (0.30,0.70,0.95)}
LAYERS=[ # name, thickness mm, n elements through thickness
 ('SKIN',0.075,2),('NITI',0.100,2),('L4',0.125,2),('L3',0.175,2),('L2',0.175,1),('AL',0.100,1),('MG',0.900,3)]
CTE={'SKIN':7.2e-6,'L4':8e-6,'L3':14e-6,'L2':19e-6,'AL':23e-6,'MG':26e-6,'NITI_A':11.0e-6,'NITI_M':6.6e-6}  # 1.0 page spec; NiTi: nitinol.com / Johnson Matthey
RHO={'SKIN':3.98e-9,'NITI':6.45e-9,'L4':3.9e-9,'L3':3.5e-9,'L2':3.1e-9,'AL':2.70e-9,'MG':1.81e-9,'GRANITE':2.65e-9}
NITI_MODEL='PLASTIC_SURROGATE'   # loading curve of superelastic NiTi; unloading recovery NOT modelled
def niti_case(case):
    """A: 23C, Af=-40 superelastic; B: -30C, Af=-40 superelastic; C: -30C, Af=+10 (martensite)."""
    C_cc=6.5   # MPa/K Clausius-Clapeyron slope (Otsuka & Ren 2005; Duerig 1999: 6-7 MPa/K)
    if case in('A','B'):
        T={'A':23,'B':-30}[case]; Ms=-40-25; s0=C_cc*(T-Ms)
        return dict(kind='SE',E=75e3,nu=0.33,s0=s0,n=20.,alpha=0.5,T=T,cte=CTE['NITI_A'])
    return dict(kind='M',E=40e3,nu=0.33,T=-30,cte=CTE['NITI_M'],table=[(120,0),(150,0.05),(400,0.07),(1000,0.10),(1500,0.3)])
def mat_cards(case,granite_plastic=False,variants=None):
    import re
    base=_mat_cards(case,granite_plastic)
    if not variants: return base
    out=[]
    for blk in base.split('*MATERIAL,NAME=')[1:]:
        name=blk.split('\n')[0]
        if name=='GRANITE': out.append('*MATERIAL,NAME='+blk); continue
        for v,f in variants.items():
            if v.split('_MS')[0]!=name: continue
            b=blk.replace(name+'\n',v+'\n',1)
            b=re.sub(r'\*DENSITY\n([0-9.eE+-]+)',lambda mm:'*DENSITY\n%.5g'%(float(mm.group(1))*f),b)
            out.append('*MATERIAL,NAME='+b)
    return ''.join(out)
def _mat_cards(case,granite_plastic=False):
    n=niti_case(case); out=[]
    def el(name,E,nu,rho,extra=''):
        out.append(f"*MATERIAL,NAME={name}\n*ELASTIC\n{E:.6g},{nu:.4g}\n*DENSITY\n{rho:.4g}\n{extra}")
    el('SKIN',E_sap,nu_sap,RHO['SKIN'])
    if n['kind']=='SE' and NITI_MODEL=='PLASTIC_SURROGATE':
        s0=n['s0']; tab=[(s0,0),(s0*1.05,0.06),(s0*1.05+600,0.075),(1500,0.15),(1550,1.0)]
        el('NITI',n['E'],n['nu'],RHO['NITI'],"*PLASTIC\n"+''.join(f"{a:.5g},{b}\n" for a,b in tab))
    elif n['kind']=='SE':
        out.append(f"*MATERIAL,NAME=NITI\n*DEFORMATION PLASTICITY\n{n['E']:.6g},{n['nu']},{n['s0']:.5g},{n['n']},{n['alpha']}\n*DENSITY\n{RHO['NITI']}\n")
    else:
        el('NITI',n['E'],n['nu'],RHO['NITI'],"*PLASTIC\n"+''.join(f"{a},{b}\n" for a,b in n['table']))
    el('L4',*cer[0.95],RHO['L4']); el('L3',*cer[0.70],RHO['L3'])
    el('L2',*cer[0.30],RHO['L2'],"*PLASTIC\n150,0\n250,0.05\n260,1.0\n")
    el('AL',E_al,nu_al,RHO['AL'],"*PLASTIC\n34,0\n60,0.05\n80,0.15\n95,0.3\n100,1.0\n")
    el('MG',45e3,0.35,RHO['MG'],"*PLASTIC\n160,0\n230,0.02\n250,0.03\n255,1.0\n")
    el('GRANITE',50e3,0.25,RHO['GRANITE'],"*PLASTIC\n200,0\n200,1.0\n" if granite_plastic else "")
    return ''.join(out)
if __name__=='__main__':
    print('sapphire VRH E,nu',E_sap,nu_sap); print({k:(round(v[0]),round(v[1],3)) for k,v in cer.items()})
    for c in 'ABC': print(c,niti_case(c))
