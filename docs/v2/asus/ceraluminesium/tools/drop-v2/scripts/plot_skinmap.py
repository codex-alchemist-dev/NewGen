"""Map of skin outer-surface max principal stress (extrapolated) at the frame of its peak, corner runs."""
import numpy as np, json, re, sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,'/opt/sim/dv2/lib'); from materials import LAYERS
D=sys.argv[1]; title=sys.argv[2] if len(sys.argv)>2 else D
meta=json.load(open(f'{D}/job_meta.json')); n=np.array(meta['n']); P0=np.array(meta['P0'])
t=open(f'{D}/job_mesh.inp').read()
nb=t.split('*ELEMENT')[0].split('*NODE\n')[1]; XX=np.loadtxt(nb.strip().splitlines(),delimiter=',')
X=np.zeros((int(XX[:,0].max())+1,3)); X[XX[:,0].astype(int)]=XX[:,1:]
eb=t.split('ELSET=EALL\n')[1].split('*')[0]; E=np.loadtxt(eb.strip().splitlines(),delimiter=',').astype(int)
CEN=np.zeros((E[:,0].max()+1,3)); CEN[E[:,0]]=X[E[:,1:]].mean(1)
nk=sum(l[2] for l in LAYERS)
frames=[];cur=None
with open(f'{D}/job.dat') as f:
    for line in f:
        if 'for set' in line:
            m=re.search(r'stresses .*for set ESKIN and time\s+(\S+)',line)
            cur=[] if m else None
            if m: frames.append((float(m.group(1)),cur))
            continue
        if cur is not None and line.strip(): cur.append([float(x) for x in line.split()])
def tens(a):
    S=np.zeros((len(a),3,3)); S[:,0,0]=a[:,2];S[:,1,1]=a[:,3];S[:,2,2]=a[:,4];S[:,0,1]=S[:,1,0]=a[:,5];S[:,0,2]=S[:,2,0]=a[:,6];S[:,1,2]=S[:,2,1]=a[:,7]; return S
best=None
for tt,rows in frames:
    a=np.array(rows); ids=a[:,0].astype(int); S=tens(a); k=(ids-1)%nk; pos={e:i for i,e in enumerate(ids)}
    i0=np.where(k==0)[0]; i1=np.array([pos.get(e+1,-1) for e in ids[i0]]); ok=i1>=0; i0=i0[ok]; i1=i1[ok]
    eo=np.linalg.eigvalsh(1.5*S[i0]-0.5*S[i1])[:,2]
    if best is None or eo.max()>best[0]: best=(eo.max(),tt,ids[i0],eo)
_,tt,ids,eo=best
c=CEN[ids]
fig=plt.figure(figsize=(12,5))
ax=fig.add_subplot(121,projection='3d'); p=ax.scatter(c[:,0],c[:,1],c[:,2],c=eo,cmap='coolwarm',vmin=-max(abs(eo)),vmax=max(abs(eo)),s=3)
ax.scatter(*P0,c='k',s=30,marker='x'); ax.set_title(f'skin outer-surface max principal, t = {tt*1e6:.0f} µs'); fig.colorbar(p,ax=ax,shrink=.6,label='MPa')
ax2=fig.add_subplot(122); d=np.linalg.norm(c-P0,axis=1); ax2.scatter(d,eo,s=2); ax2.axhline(700,c='r',ls='--',lw=.8,label='0.7 GPa'); ax2.axhline(3000,c='k',ls='--',lw=.8,label='3 GPa'); ax2.set_xlabel('distance from first-contact point (mm)'); ax2.set_ylabel('MPa'); ax2.legend(); ax2.grid(alpha=.3)
fig.suptitle(title); fig.tight_layout(); fig.savefig(f'{D}/skin_map.png',dpi=110)
