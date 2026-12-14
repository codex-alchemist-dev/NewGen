from ase.spacegroup import crystal
from ase.io import write
a, c = 4.759, 12.991   # alpha-Al2O3 hexagonal setting, R-3c, LDA-ish experimental start
atoms = crystal(['Al','O'], basis=[(0,0,0.3523),(0.3064,0,0.25)], spacegroup=167, cellpar=[a,a,c,90,90,120], primitive_cell=True)
print(len(atoms), atoms.get_chemical_formula(), atoms.cell.lengths(), atoms.cell.angles())
write('/tmp/cer/work/host_prim.xyz', atoms)
