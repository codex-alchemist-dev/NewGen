"""Per-drop raw numbers for a multi-drop run (see multidrop.py)."""
import numpy as np, json, re, sys
sys.path.insert(0,'/opt/sim/dv2/lib'); from materials import LAYERS
D=sys.argv[1]; T1,T2,TIMP=[float(x) for x in sys.argv[2:5]]
meta=json.load(open(f'{D}/job_meta.json')); n=np.array(meta['n']); P0=np.array(meta['P0'])
t=open(f'{D}/job_mesh.inp').read()
nb=t.split('*ELEMENT')[0].split('*NODE\n')[1]; XX=np.loadtxt(nb.strip().splitlines(),delimiter=',')
X=np.zeros((int(XX[:,0].max())+1,3)); X[XX[:,0].astype(int)]=XX[:,1:]
nk=sum(l[2] for l in LAYERS)
blocks={}; cur=None
with open(f'{D}/job.dat') as f:
    for line in f:
        if 'for set' in line or 'forset' in line:
            m=re.search(r'^\s*(\w[\w ]*?)\s*\(.*?for ?set (\S+) and time\s+(\S+)',line); cur=[]; blocks.setdefault((m.group(1).strip(),m.group(2)),[]).append((float(m.group(3)),cur)); continue
        sp=line.split()
        if cur is not None and sp and re.match(r'^-?\d',sp[0]): cur.append([float(x) for x in sp])
def ser(q,s): return [(tt,np.array(r)) for tt,r in blocks.get((q,s),[]) if r]
def tens(a):
    S=np.zeros((len(a),3,3)); S[:,0,0]=a[:,2];S[:,1,1]=a[:,3];S[:,2,2]=a[:,4];S[:,0,1]=S[:,1,0]=a[:,5];S[:,0,2]=S[:,2,0]=a[:,6];S[:,1,2]=S[:,2,1]=a[:,7]; return S
V=ser('velocities','REF'); U=ser('displacements','REF')
tv=np.array([x for x,_ in V]); vn=np.array([a[0,1:4]@n for _,a in V]); un=np.array([a[0,1:4]@n for _,a in U])
# windows
win=[(0.0,TIMP)]; t0=TIMP
while t0<tv.max()-1e-9:
    s=t0+T1+T2; win.append((s,s+TIMP)); t0=s+TIMP
# frd for dent
def frd(fn):
    res=[];cur=None;tc=0
    with open(fn) as f:
        for line in f:
            if line.startswith('  100CL'): tc=float(line[12:24])
            if line.startswith(' -4'): cur={}; res.append((tc,cur)) if 'DISP' in line else None; cur=cur if 'DISP' in line else None; continue
            if line.startswith(' -1') and cur is not None: cur[int(line[3:13])]=[float(line[13+12*i:25+12*i]) for i in range(3)]
    return res
FR=frd(f'{D}/job.frd')
skin=ser('stresses','ESKIN')
rows=[]
for k,(a,b) in enumerate(win):
    sel=(tv>a-1e-9)&(tv<=b+1e-9)
    if sel.sum()<3: break
    pre=(tv<=a+2e-6)&(tv>a-6e-6)
    vin=float(vn[(tv<=a+1.5e-6)&(tv>=a-1e-6)].max()) if ((tv<=a+1.5e-6)&(tv>=a-1e-6)).any() else float('nan')
    r={'drop':k+1,'t_start_us':a*1e6,'impact_v_mps':vin/1e3,'rebound_v_mps':float(-vn[sel][-1]/1e3)}
    # skin surfaces
    best_o=best_i=-1e9
    for tt,arr in skin:
        if not (a<=tt<=b): continue
        ids=arr[:,0].astype(int); S=tens(arr); kk=(ids-1)%nk; pos={e:i for i,e in enumerate(ids)}
        i0=np.where(kk==0)[0]; i1=np.array([pos.get(e+1,-1) for e in ids[i0]]); ok=i1>=0
        So=1.5*S[i0[ok]]-0.5*S[i1[ok]]; Si=1.5*S[i1[ok]]-0.5*S[i0[ok]]
        best_o=max(best_o,np.linalg.eigvalsh(So)[:,2].max()); best_i=max(best_i,np.linalg.eigvalsh(Si)[:,2].max())
    r['skin_outer_max_principal_MPa']=float(best_o); r['skin_inner_max_principal_MPa']=float(best_i)
    for nm,sn in (('L4','EL4'),('L3','EL3')):
        r[f'{nm}_max_principal_MPa']=float(max(np.linalg.eigvalsh(tens(arr))[:,2].max() for tt,arr in ser('stresses',sn) if a<=tt<=b))
    for nm in ('NITI','L2','AL','MG'):
        pe=[(tt,arr) for tt,arr in ser('equivalent plastic strain','NEAR_'+nm) if tt<=b]
        if pe: r[f'{nm}_PEEQ_max_end']=float(pe[-1][1][:,2].max())
    # dent at end of window (frd frame closest to b)
    if FR:
        j=int(np.argmin([abs(tt-b) for tt,_ in FR])); tt,Ud=FR[j]
        ur=U[int(np.argmin(abs(tv-tt)))][1][0,1:4]
        ids=np.array(list(Ud.keys())); d=np.linalg.norm(X[ids]-P0,axis=1); cn=ids[np.argsort(d)[:3]]
        r['dent_proxy_mm']=float(np.mean([-(np.array(Ud[i])-ur)@n for i in cn]))
    rows.append(r)
json.dump(rows,open(f'{D}/per_drop.json','w'),indent=1)
for r in rows: print({k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items()})
