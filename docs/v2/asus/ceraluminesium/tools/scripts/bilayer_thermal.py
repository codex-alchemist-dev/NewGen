# FEniCSx smoke test: plane-strain bilayer (metal bottom / ceramic top) cooled by dT; placeholder properties.
import numpy as np, ufl
from mpi4py import MPI
from dolfinx import mesh, fem
from dolfinx.fem.petsc import LinearProblem
L,H=10.0,1.65  # mm
msh=mesh.create_rectangle(MPI.COMM_WORLD,[[0,0],[L,H]],[200,66])
Q=fem.functionspace(msh,("DG",0)); E=fem.Function(Q); nu=fem.Function(Q); al=fem.Function(Q)
c=Q.tabulate_dof_coordinates()[:,1]; top=c>1.35   # 0.3 mm ceramic skin on metal
E.x.array[:]=np.where(top,400e3,45e3); nu.x.array[:]=np.where(top,0.23,0.35); al.x.array[:]=np.where(top,7.5e-6,26e-6)  # MPa, 1/K
dT=-400.0
V=fem.functionspace(msh,("Lagrange",1,(2,)))
u,w=ufl.TrialFunction(V),ufl.TestFunction(V)
lam=E*nu/((1+nu)*(1-2*nu)); mu=E/(2*(1+nu))
eps=lambda u: ufl.sym(ufl.grad(u)); I=ufl.Identity(2)
sig=lambda u: lam*ufl.tr(eps(u))*I+2*mu*eps(u)
sth=(3*lam+2*mu)*al*dT*I
a=ufl.inner(sig(u),eps(w))*ufl.dx; Lf=ufl.inner(sth,eps(w))*ufl.dx
# pin: x=0 symmetry (ux=0), plus one point uy=0
V0,m0=V.sub(0).collapse(); V1,m1=V.sub(1).collapse()
d0=fem.locate_dofs_geometrical((V.sub(0),V0),lambda x: np.isclose(x[0],0))
d1=fem.locate_dofs_geometrical((V.sub(1),V1),lambda x: np.isclose(x[0],0)&np.isclose(x[1],0))
z0=fem.Function(V0); z1=fem.Function(V1)
bcs=[fem.dirichletbc(z0,d0,V.sub(0)),fem.dirichletbc(z1,d1,V.sub(1))]
uh=LinearProblem(a,Lf,bcs=bcs,petsc_options={"ksp_type":"preonly","pc_type":"lu"},petsc_options_prefix="th_").solve()
T=fem.functionspace(msh,("DG",0,(2,2))); s=fem.Function(T)
s.interpolate(fem.Expression(sig(uh)-sth,T.element.interpolation_points))
sxx=s.x.array.reshape(-1,4)[:,0]; xm=Q.tabulate_dof_coordinates()[:,0]; mid=(xm>3)&(xm<7)
print("RESULT mean sigma_xx in ceramic skin (mid-span) MPa: %.0f ; in metal: %.0f"%(sxx[top&mid].mean(),sxx[(~top)&mid].mean()))
