from ase.spacegroup import crystal; from ase.io import write
a=crystal(['Al','O'],basis=[(0,0,0.352),(0.306,0,0.25)],spacegroup=167,cellpar=[4.759,4.759,12.991,90,90,120])
s=a.repeat((4,4,1)); write("corundum.data",s,format="lammps-data",atom_style="charge",specorder=["Al","O"],masses=True); print(len(s), s.get_chemical_formula())
