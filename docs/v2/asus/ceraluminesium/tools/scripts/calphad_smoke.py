import pycalphad, os
from pycalphad import Database, equilibrium, variables as v
D=os.path.join(os.path.dirname(pycalphad.__file__),"tests","databases")
db=Database(os.path.join(D,"Al-Mg_Zhong.tdb")); ph=list(db.phases)
eq=equilibrium(db,["AL","MG","VA"],ph,{v.X("MG"):0.3,v.T:600,v.P:101325})
print("Al-Mg x(Mg)=0.30 600K stable:",[p for p in eq.Phase.values.ravel() if p])
db2=Database(os.path.join(D,"zrlayalo.tdb")); ph2=[p for p in db2.phases]
# Al2O3-ZrO2 50/50 mol at 1500 K: Al 2/5*.5 ... build overall composition
x_al=0.5*2/(0.5*5+0.5*3); x_zr=0.5*1/(0.5*5+0.5*3)
eq2=equilibrium(db2,["AL","ZR","O","VA"],ph2,{v.X("AL"):x_al,v.X("ZR"):x_zr,v.T:1500,v.P:101325})
print("Al2O3-ZrO2 1:1 1500K stable:",[p for p in eq2.Phase.values.ravel() if p])
