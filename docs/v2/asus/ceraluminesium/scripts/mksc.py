import numpy as np, sys
sys.path.insert(0,'/tmp/cer')
from ase.io import read
from genpw import write_pw
sc = read('/tmp/cer/work/sc120_relaxed80.xyz')
al = [i for i,a in enumerate(sc) if a.symbol=='Al']
center = sc.cell.sum(axis=0)/2
dc = [np.linalg.norm(sc.positions[i]-center) for i in al]
site = al[int(np.argmin(dc))]
dists = sc.get_distances(site, al, mic=True)
nn = al[int(np.argsort(dists)[1])]
print('site', site, 'partner', nn, 'Al-Al', round(float(dists[np.argsort(dists)[1]]),3))
def variant(name, subs, tot_mag=None):
    a = sc.copy()
    for idx,sym in subs: a[idx].symbol = sym
    write_pw(a, f'/tmp/cer/work/{name}.in', calc='scf', kpts=(1,1,1), ecut=60, dual=8, prefix=name,
             outdir='/tmp/cer/work/tmp', occupations='smearing', smearing='mv', degauss=0.01,
             nspin=(2 if tot_mag is not None else 1), starting_mag={'Ti':0.0,'Fe':0.5,'Ni':0.5,'Cr':0.5},
             extra_system=(f",\n  tot_magnetization={tot_mag}" if tot_mag is not None else ""), conv='1.0d-7')
    p=f'/tmp/cer/work/{name}.in'; s = open(p).read().replace('K_POINTS automatic\n  1 1 1 0 0 0', 'K_POINTS gamma')
    open(p,'w').write(s)
variant('sc_undoped', [])
variant('sc_Cr_site', [(site,'Cr')], tot_mag=3)
variant('sc_Fe3_site', [(site,'Fe')], tot_mag=5)
variant('sc_TiFe_pair', [(site,'Ti'),(nn,'Fe')], tot_mag=4)
variant('sc_NiTi_pair', [(site,'Ni'),(nn,'Ti')], tot_mag=2)
print('ok')
