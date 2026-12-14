from ase.spacegroup import crystal
from ase.io import write
a, c = 4.759, 12.991
atoms = crystal(['Al','O'], basis=[(0,0,0.3523),(0.3064,0,0.25)], spacegroup=167, cellpar=[a,a,c,90,90,120], primitive_cell=True)
write('/tmp/cer/work/host_exp.xyz', atoms)
