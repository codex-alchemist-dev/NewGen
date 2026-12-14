# CHGNet smoke test: relax alpha-Al2O3, MgO and spinel MgAl2O4 cells (energies only, no conclusions)
from chgnet.model import StructOptimizer
from pymatgen.core import Structure, Lattice
from ase.spacegroup import crystal
from pymatgen.io.ase import AseAtomsAdaptor as A
cor=crystal(['Al','O'],basis=[(0,0,0.352),(0.306,0,0.25)],spacegroup=167,cellpar=[4.759,4.759,12.991,90,90,120],primitive_cell=True)
mgo=crystal(['Mg','O'],basis=[(0,0,0),(0.5,0.5,0.5)],spacegroup=225,cellpar=[4.21]*3+[90]*3,primitive_cell=True)
sp=crystal(['Mg','Al','O'],basis=[(0.125,0.125,0.125),(0.5,0.5,0.5),(0.2624,0.2624,0.2624)],spacegroup=227,setting=2,cellpar=[8.08]*3+[90]*3,primitive_cell=True)
opt=StructOptimizer()
for n,a in [("Al2O3",cor),("MgO",mgo),("MgAl2O4",sp)]:
    r=opt.relax(A.get_structure(a),verbose=False,fmax=0.02)
    s=r["final_structure"]; e=r["trajectory"].energies[-1]
    print(f"RESULT {n}: atoms {len(s)} E/atom {e/len(s):.4f} eV  vol/atom {s.volume/len(s):.3f} A^3")
