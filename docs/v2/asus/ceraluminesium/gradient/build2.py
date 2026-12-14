import numpy as np, json
from ase.io import read
from ase import Atoms
sc=read('/mnt/project-files/ceraluminesium/structures/sc120_relaxed80.xyz')
cell=sc.cell.array; a1,a2=cell[0],cell[1]
out={}
out['corundum']={'cell':cell.round(4).tolist(),'atoms':[[s,*np.round(p,3).tolist()] for s,p in zip(sc.get_chemical_symbols(),sc.positions)]}
m=(sc.positions[:,2]>0.0)&(sc.positions[:,2]<10.6)
slab=sc[m]
print(slab.get_chemical_formula())
ztop=slab.positions[:,2].max()
# Al(111) on 2x2 corundum: (sqrt3 x sqrt3)R30 per corundum cell
A1,A2=a1/2,a2/2  # single corundum hex vectors
b1=(2*A1+A2)/3; b2=(-A1+A2)/3
nn=np.linalg.norm(b1); d=nn*np.sqrt(2/3)
print('Al nn',nn,'strain',nn/2.864-1,'layer d',d)
off=(b1+b2)/3  # ABC shift
# pick lateral origin: first Al layer above an O hollow; just use the top-Al-site offset
alpos=[]
for L in range(4):
    sh=L%3
    for i in range(-8,9):
        for j in range(-8,9):
            p=i*b1+j*b2+sh*off
            f=np.linalg.solve(np.array([a1[:2],a2[:2]]).T,p[:2])
            if 0<=f[0]<1-1e-6 and 0<=f[1]<1-1e-6:
                alpos.append([p[0],p[1],ztop+2.3+L*d])
alpos=np.array(alpos)
print(len(alpos))
iface=slab+Atoms('Al'*len(alpos),positions=alpos)
z0=iface.positions[:,2].min()
iface.positions[:,2]-=z0
icell=cell.copy(); icell[2,2]=iface.positions[:,2].max()+2
out['interface']={'cell':icell.round(4).tolist(),'nmetal':len(alpos),'atoms':[[s,*np.round(p,3).tolist()] for s,p in zip(iface.get_chemical_symbols(),iface.positions)]}
iface.cell=icell; iface.pbc=True
iface.write('/tmp/cvis/interface_built.xyz')
json.dump(out,open('atoms.json','w'),separators=(',',':'))
print(iface.get_chemical_formula(), len(iface))
