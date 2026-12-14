"""Post-process a drop run directory: raw numbers to results.json + plots."""
import numpy as np, json, re, sys, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,'/opt/sim/dv2/lib'); from materials import LAYERS
D=sys.argv[1]; meta=json.load(open(f'{D}/job_meta.json')); n=np.array(meta['n']); P0=np.array(meta['P0'])
# ---- mesh
t=open(f'{D}/job_mesh.inp').read()
nb=t.split('*ELEMENT')[0].split('*NODE\n')[1]; XX=np.loadtxt(nb.strip().splitlines(),delimiter=',')
X=np.zeros((int(XX[:,0].max())+1,3)); X[XX[:,0].astype(int)]=XX[:,1:]
eb=t.split('ELSET=EALL\n')[1].split('*')[0]; EE=np.loadtxt(eb.strip().splitlines(),delimiter=',').astype(int)
C=np.zeros((EE[:,0].max()+1,8),int); C[EE[:,0]]=EE[:,1:]
def elset(name):
    m=re.search(r'\*ELSET,ELSET='+name+r'\n(.*?)\n\*',t,re.S); return np.array([int(x) for x in m.group(1).replace('\n',',').split(',') if x.strip()]) if m else np.array([],int)
nk=sum(l[2] for l in LAYERS); layer_of={}
for nm,_,_ in LAYERS:
    for e in elset('E'+nm): layer_of[e]=nm
NRM=np.zeros((C.shape[0],3)); P=X[C]; v=P[:,:4].mean(1)-P[:,4:].mean(1); NRM=v/np.maximum(np.linalg.norm(v,axis=1),1e-30)[:,None]
CEN=P.mean(1)
# ---- dat
blocks={}; cur=None
with open(f'{D}/job.dat') as f:
    for line in f:
        if 'for set' in line or 'forset' in line:
            m=re.search(r'^\s*(\w[\w ]*?)\s*\(.*?for ?set (\S+) and time\s+(\S+)',line)
            q=m.group(1).strip(); s=m.group(2); tt=float(m.group(3)); cur=[]; blocks.setdefault((q,s),[]).append((tt,cur)); continue
        sp=line.split()
        if cur is not None and sp and re.match(r'^-?\d',sp[0]): cur.append([float(x) for x in sp])
        elif cur is not None and line.strip()=='' : pass
def series(q,s):
    out=[]
    for tt,rows in blocks.get((q,s),[]):
        a=np.array(rows)
        if a.size: out.append((tt,a))
    return out
def tens(a):  # rows: elem,ip,s11,s22,s33,s12,s13,s23
    S=np.zeros((len(a),3,3)); S[:,0,0]=a[:,2];S[:,1,1]=a[:,3];S[:,2,2]=a[:,4];S[:,0,1]=S[:,1,0]=a[:,5];S[:,0,2]=S[:,2,0]=a[:,6];S[:,1,2]=S[:,2,1]=a[:,7]; return S
R={'meta':meta}
# REF motion
vref=series('velocities','REF'); uref=series('displacements','REF')
tv=np.array([x[0] for x in vref]); vn=np.array([x[1][0,1:4]@n for x in vref]); un=np.array([x[1][0,1:4]@n for x in uref])
m_eff=meta['mref']
F=-m_eff*np.gradient(vn,tv) if len(tv)>2 else np.zeros_like(tv)   # N (half model for corner/edge)
sym=2.0 if meta['mode'] in ('corner','edge') else 1.0
R['time_us']=(tv*1e6).round(3).tolist(); R['v_n_mps']=(vn/1e3).round(3).tolist()
R['peak_force_N_full_phone_equiv']=float(F.max()*sym) if meta['mode']=='corner' else None
R['peak_force_N_model']=float(F.max())
R['rebound_v_mps']=float(vn[-1]/1e3); R['max_intrusion_mm']=float(un.max()- (tv*9900.0).min()*0) 
# granite contact pressure (near-surface granite elements)
g=series('stresses','GNEAR'); pmax=[];gcomp=[];gmis=[]
for tt,a in g:
    S=tens(a); sn=np.einsum('i,eij,j->e',n,S,n); ev=np.linalg.eigvalsh(S)
    dep=(CEN[a[:,0].astype(int)]-P0)@n
    top=dep<0.12
    pmax.append(-sn[top].min()); gcomp.append(-ev[:,0].min())
    dev=S-np.trace(S,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3; gmis.append(np.sqrt(1.5*np.einsum('eij,eij->e',dev,dev)).max())
if g:
    R['peak_contact_pressure_MPa (granite surface elements, sigma_nn)']=float(max(pmax)); R['t_peak_contact_us']=float(g[int(np.argmax(pmax))][0]*1e6)
    R['granite_max_compressive_principal_MPa']=float(max(gcomp)); R['granite_max_mises_MPa']=float(max(gmis))
# skin, L4, L3 principal stresses
def layer_stats(setname,label):
    s=series('stresses',setname); out={}
    if not s: return out
    t0,a0=s[0]; ids=a0[:,0].astype(int)
    hist=[];histd=[]; res0=None
    # residual (first print) vs impact
    best=(-1e9,None,None)
    for tt,a in s:
        S=tens(a); ev=np.linalg.eigvalsh(S)[:,2]; i=np.argmax(ev)
        hist.append(ev.max())
        if ev.max()>best[0]: best=(ev.max(),tt,int(a[i,0]))
    out['max_principal_MPa_centroid']=float(best[0]); out['t_us']=float(best[1]*1e6); out['elem']=best[2]
    out['elem_dist_from_contact_mm']=float(np.linalg.norm(CEN[best[2]]-P0)); out['elem_depth_mm']=float(-((CEN[best[2]]-P0)@NRM[best[2]]))
    return out,np.array(hist),np.array([x[0] for x in s])
SK=layer_stats('ESKIN','skin'); R['skin']=SK[0]
# skin surface extrapolation (2 elements through skin: k=0 outer, k=1 inner)
s=series('stresses','ESKIN'); outer_max=[];inner_max=[]; best_o=(-1e9,);best_i=(-1e9,)
initial=None
for tt,a in s:
    ids=a[:,0].astype(int); S=tens(a); k=(ids-1)%nk; pos={e:i for i,e in enumerate(ids)}
    i0=np.where(k==0)[0]; i1=np.array([pos.get(e+1,-1) for e in ids[i0]]); ok=i1>=0; i0=i0[ok]; i1=i1[ok]
    So=1.5*S[i0]-0.5*S[i1]; Si=1.5*S[i1]-0.5*S[i0]
    eo=np.linalg.eigvalsh(So)[:,2]; ei=np.linalg.eigvalsh(Si)[:,2]
    if initial is None: initial=(So.copy(),Si.copy(),ids[i0].copy())
    outer_max.append(eo.max()); inner_max.append(ei.max())
    if eo.max()>best_o[0]: best_o=(eo.max(),tt,ids[i0][eo.argmax()])
    if ei.max()>best_i[0]: best_i=(ei.max(),tt,ids[i0][ei.argmax()])
    # impact-only (minus residual at first print)
for nm,b in (('outer_surface',best_o),('inner_surface',best_i)):
    R['skin'][f'{nm}_max_principal_MPa']=float(b[0]); R['skin'][f'{nm}_t_us']=float(b[1]*1e6); R['skin'][f'{nm}_dist_from_contact_mm']=float(np.linalg.norm(CEN[b[2]]-P0))
R['skin']['residual_in_plane_MPa']=meta['residual']['SKIN']
R['skin']['vs_strength']={'0.7 GPa':float(max(best_o[0],best_i[0])/700.),'3.0 GPa':float(max(best_o[0],best_i[0])/3000.)}
R['L4']=layer_stats('EL4','L4')[0]; R['L3']=layer_stats('EL3','L3')[0]
# NiTi strain
ns=series('strains','NEAR_NITI')
if ns:
    mx=0;tm=0
    for tt,a in ns:
        E=tens(a); dev=E-np.trace(E,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3; eq=np.sqrt(2/3*np.einsum('eij,eij->e',dev,dev))
        if eq.max()>mx: mx=eq.max();tm=tt
    R['NiTi_max_equiv_strain']=float(mx); R['NiTi_t_us']=float(tm*1e6)
    E=tens(ns[-1][1]); dev=E-np.trace(E,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3; R['NiTi_equiv_strain_at_end']=float(np.sqrt(2/3*np.einsum('eij,eij->e',dev,dev)).max())
ss=series('stresses','NEAR_NITI')
if ss:
    R['NiTi_max_mises_MPa']=float(max(np.sqrt(1.5*np.einsum('eij,eij->e',S-np.trace(S,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3,S-np.trace(S,axis1=1,axis2=2)[:,None,None]*np.eye(3)/3)).max() for S in [tens(a) for _,a in ss]))
for nm in ('NITI','L2','AL','MG'):
    pe=series('equivalent plastic strain','NEAR_'+nm)
    if pe: R[f'{nm}_PEEQ_max_end']=float(pe[-1][1][:,2].max()); R[f'{nm}_PEEQ_max_any']=float(max(a[:,2].max() for _,a in pe))
# interfaces
names=[l[0] for l in LAYERS]; kstart=np.cumsum([0]+[l[2] for l in LAYERS])
allS={}
for nm,sn in (('SKIN','ESKIN'),('NITI','NEAR_NITI'),('L4','EL4'),('L3','EL3'),('L2','NEAR_L2'),('AL','NEAR_AL'),('MG','NEAR_MG')):
    allS[nm]=series('stresses',sn)
IF={}
for li in range(len(names)-1):
    A,B=names[li],names[li+1]; ka=kstart[li+1]-1
    if not allS[A] or not allS[B]: continue
    best_n=-1e9;best_s=0;tn=ts=0
    for (tt,a),(tt2,b) in zip(allS[A],allS[B]):
        ida=a[:,0].astype(int); idb=b[:,0].astype(int); pb={e:i for i,e in enumerate(idb)}
        sel=np.where((ida-1)%nk==ka)[0]; j=np.array([pb.get(e+1,-1) for e in ida[sel]]); ok=j>=0; sel=sel[ok]; j=j[ok]
        if not len(sel): continue
        nearm=np.linalg.norm(CEN[ida[sel]]-P0,axis=1)<3.0; sel=sel[nearm]; j=j[nearm]
        S=0.5*(tens(a[sel])+tens(b[j])); nv=NRM[ida[sel]]; tr=np.einsum('eij,ej->ei',S,nv); sn=np.einsum('ei,ei->e',tr,nv); sh=np.linalg.norm(tr-sn[:,None]*nv,axis=1)
        if sn.max()>best_n: best_n=sn.max();tn=tt
        if sh.max()>best_s: best_s=sh.max();ts=tt
    IF[f'{A}/{B}']={'max_normal_tension_MPa':float(best_n),'t_us':float(tn*1e6),'max_shear_MPa':float(best_s),'t_shear_us':float(ts*1e6)}
R['interfaces_within_3mm']=IF
# frd: final displacement -> dent, final PEEQ
def frd_blocks(fn):
    res={};cur=None;times={}
    with open(fn) as f:
        for line in f:
            if line.startswith('    1PSTEP'): pass
            if line.startswith('  100CL'): tcur=float(line[12:24])
            if line.startswith(' -4'):
                name=line.split()[1]; cur={}; res.setdefault(name,[]).append((tcur,cur)); continue
            if line.startswith(' -1') and cur is not None:
                nid=int(line[3:13]); vals=[float(line[13+12*i:25+12*i]) for i in range((len(line.rstrip())-13)//12)]; cur[nid]=vals
            elif line.startswith(' -3'): cur=None
    return res
try:
    fb=frd_blocks(f'{D}/job.frd')
    tl,U=fb['DISP'][-1]; ur=np.array(uref[-1][1][0,1:4])
    outer=np.unique(C[[e for e in layer_of if (e-1)%nk==0]][:, :4])
    dd=np.linalg.norm(X[outer]-P0,axis=1); cn=outer[np.argsort(dd)[:5]]
    dent=[-(np.array(U[i])-ur)@n for i in cn if i in U]
    R['dent_proxy_mm_at_end (surface vs rigid body, incl. elastic ringing)']=float(np.mean(dent)); R['frd_last_time_us']=tl*1e6
    if 'PE' in fb:
        tl,PE=fb['PE'][-1]; byl={}; nodelay={}
        for e,l in layer_of.items():
            for i in C[e]: nodelay.setdefault(i,set()).add(l)
        for i,ls in nodelay.items():
            if len(ls)==1 and i in PE:
                l=next(iter(ls)); byl[l]=max(byl.get(l,0),PE[i][0])
        R['PEEQ_max_end_by_layer (frd nodes interior to one layer)']=byl
except Exception as ex: R['frd_error']=str(ex)
json.dump(R,open(f'{D}/results.json','w'),indent=1,default=float)
# plots
fig,ax=plt.subplots(1,3,figsize=(15,4))
ax[0].plot(tv*1e6,vn/1e3); ax[0].set_xlabel('t (µs)'); ax[0].set_ylabel('phone velocity along impact normal (m/s)'); ax[0].grid(alpha=.3)
ax[1].plot(tv*1e6,F*sym/1e3); ax[1].set_xlabel('t (µs)'); ax[1].set_ylabel('contact force, whole phone (kN)'); ax[1].grid(alpha=.3)
ts=np.array([x[0] for x in s])*1e6; ax[2].plot(ts,outer_max,label='skin outer surface'); ax[2].plot(ts,inner_max,label='skin inner surface')
if g: ax[2].plot(np.array([x[0] for x in g])*1e6,-np.array(pmax),label='−contact pressure (granite σnn)')
ax[2].axhline(700,ls='--',c='r',lw=.8); ax[2].axhline(3000,ls='--',c='k',lw=.8); ax[2].set_ylabel('MPa'); ax[2].set_xlabel('t (µs)'); ax[2].legend(fontsize=8); ax[2].grid(alpha=.3)
fig.suptitle(f"{meta['mode']} drop, NiTi case {meta['case']}, stress-free T {meta['tsf']} °C, granite {'crushable' if meta['granite_plastic'] else 'elastic'}")
fig.tight_layout(); fig.savefig(f'{D}/history.png',dpi=110)
print(json.dumps(R,indent=1,default=float)[:6000])
