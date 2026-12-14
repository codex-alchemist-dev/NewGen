"""Deformed cross-section plot of an edge run (y-z plane), layers coloured, at chosen times."""
import numpy as np, sys, json
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
sys.path.insert(0,'/opt/sim/dv2/lib'); from materials import LAYERS
D=sys.argv[1]; times=[float(x) for x in sys.argv[2].split(',')]; outpng=sys.argv[3]
t=open(f'{D}/job_mesh.inp').read()
nb=t.split('*ELEMENT')[0].split('*NODE\n')[1]; XX=np.loadtxt(nb.strip().splitlines(),delimiter=',')
X=np.zeros((int(XX[:,0].max())+3,3)); X[XX[:,0].astype(int)]=XX[:,1:]
eb=t.split('ELSET=EALL\n')[1].split('*')[0]; E=np.loadtxt(eb.strip().splitlines(),delimiter=',').astype(int)
import re
lay={}
cols={'SKIN':'#3b82f6','NITI':'#a855f7','L4':'#f59e0b','L3':'#f97316','L2':'#84cc16','AL':'#94a3b8','MG':'#475569','GRANITE':'#d6d3d1'}
for nm in [l[0] for l in LAYERS]+['GRANITE']:
    m=re.search(r'\*ELSET,ELSET=E'+nm+r'\n(.*?)\n\*',t,re.S)
    for x in m.group(1).replace('\n',',').split(','):
        if x.strip(): lay[int(x)]=nm
fr=[];cur=None;tc=0
with open(f'{D}/job.frd') as f:
    for line in f:
        if line.startswith('  100CL'): tc=float(line[12:24])
        if line.startswith(' -4'):
            cur={} if 'DISP' in line else None
            if cur is not None: fr.append((tc,cur))
            continue
        if line.startswith(' -1') and cur is not None: cur[int(line[3:13])]=[float(line[13+12*i:25+12*i]) for i in range(3)]
fig,axs=plt.subplots(1,len(times),figsize=(5*len(times),5))
axs=np.atleast_1d(axs)
for ax,tt in zip(axs,times):
    j=int(np.argmin([abs(a-tt*1e-6) for a,_ in fr])); ta,U=fr[j]
    Xd=X.copy()
    for k,v in U.items(): Xd[k]+=v
    polys=[];cc=[]
    for row in E:
        e=row[0]; c=row[1:]
        if lay.get(e)=='GRANITE': continue
        q=Xd[c[[0,3,7,4]]] if abs(X[c[1],0]-X[c[0],0])>1e-9 else Xd[c[[0,1,5,4]]]
        polys.append(q[:,1:3]); cc.append(cols[lay[e]])
    ax.add_collection(PolyCollection(polys,facecolors=cc,edgecolors='k',linewidths=0.1))
    ax.set_xlim(29,37.5); ax.set_ylim(-0.5,5); ax.set_aspect('equal'); ax.set_title(f't = {ta*1e6:.0f} µs'); ax.set_xlabel('y (mm), impact toward +y'); ax.set_ylabel('z (mm), mid-plane at 0')
    ax.axvline(36.0+0.002,c='brown',lw=1)
fig.tight_layout(); fig.savefig(outpng,dpi=120)
