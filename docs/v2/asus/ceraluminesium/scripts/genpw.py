import sys, numpy as np
from ase.io import read
PSEUDO_DIR = '/usr/share/espresso/pseudo'
# element -> (pseudo file, mass)
PSEUDOS = {
 'Al': ('Al.pz-vbc.UPF', 26.98), 'O': ('O.pz-kjpaw.UPF', 16.00),
 'Mg': ('Mg.pz-n-vbc.UPF', 24.305), 'Ti': ('Ti.pz-sp-van_ak.UPF', 47.867),
 'Fe': ('Fe.pz-nd-rrkjus.UPF', 55.845), 'Ni': ('Ni.pz-nd-rrkjus.UPF', 58.693),
 'Cr': ('Cr.pbe-spn-kjpaw_psl.1.0.0.UPF', 51.996),
}
def write_pw(atoms, path, calc='scf', kpts=(4,4,4), ecut=50, dual=8, prefix='x',
             outdir='./tmp', extra_system='', extra_ions='', extra_cell='', nbnd=None,
             conv='1.0d-8', nspin=1, starting_mag=None, smearing=None, degauss=0.01, occupations=None, pseudo_dir=PSEUDO_DIR):
    syms = sorted(set(atoms.get_chemical_symbols()), key=lambda s: ['Al','O','Mg','Ti','Fe','Ni','Cr'].index(s))
    lines = []
    lines.append(f"&control\n  calculation='{calc}', prefix='{prefix}', outdir='{outdir}', pseudo_dir='{pseudo_dir}',\n  tprnfor=.true., tstress=.true., forc_conv_thr=1.0d-4, etot_conv_thr=1.0d-6, disk_io='low'\n/")
    occ = occupations or ('smearing' if smearing else 'fixed')
    s = f"&system\n  ibrav=0, nat={len(atoms)}, ntyp={len(syms)}, ecutwfc={ecut}, ecutrho={ecut*dual}, nspin={nspin}, occupations='{occ}'"
    if smearing: s += f", smearing='{smearing}', degauss={degauss}"
    if nbnd: s += f", nbnd={nbnd}"
    if starting_mag:
        for i,sy in enumerate(syms,1):
            if sy in starting_mag: s += f"\n  starting_magnetization({i})={starting_mag[sy]}"
    s += extra_system + "\n/"
    lines.append(s)
    lines.append(f"&electrons\n  conv_thr={conv}, mixing_beta=0.4\n/")
    lines.append("&ions\n  ion_dynamics='bfgs'\n/" if calc in ('relax','vc-relax','md') else "")
    if calc=='vc-relax': lines.append("&cell\n  cell_dynamics='bfgs', press_conv_thr=0.5\n/")
    lines.append("ATOMIC_SPECIES")
    for sy in syms: lines.append(f"  {sy} {PSEUDOS[sy][1]} {PSEUDOS[sy][0]}")
    lines.append("CELL_PARAMETERS angstrom")
    for v in atoms.cell: lines.append("  %.10f %.10f %.10f" % tuple(v))
    lines.append("ATOMIC_POSITIONS angstrom")
    for a in atoms: lines.append("  %s %.10f %.10f %.10f" % ((a.symbol,)+tuple(a.position)))
    lines.append("K_POINTS automatic\n  %d %d %d 0 0 0" % tuple(kpts))
    open(path,'w').write("\n".join(l for l in lines if l!="")+"\n")
if __name__=='__main__':
    at = read(sys.argv[1]); write_pw(at, sys.argv[2], calc=sys.argv[3], kpts=tuple(map(int,sys.argv[4].split(','))) if len(sys.argv)>4 else (4,4,4))
