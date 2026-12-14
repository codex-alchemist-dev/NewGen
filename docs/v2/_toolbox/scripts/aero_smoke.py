"""Aero/propulsion smoke test: Cantera H2/air constant-pressure ignition delay + adiabatic flame T (GRI-Mech 3.0 bundled),
and an OpenMDAO paraboloid optimisation to prove the MDO stack. Usage: python aero_smoke.py"""
import cantera as ct, numpy as np
g = ct.Solution("gri30.yaml"); g.TPX = 1000.0, ct.one_atm, "H2:2, O2:1, N2:3.76"
r = ct.IdealGasConstPressureReactor(g); net = ct.ReactorNet([r]); t, T0 = 0.0, r.T
while r.T < T0 + 400 and t < 0.1: t = net.step()
print(f"cantera {ct.__version__}: H2/air phi=1, 1000 K, 1 atm, ignition delay ~ {t*1e6:.1f} us")
g.TPX = 300.0, ct.one_atm, "H2:2, O2:1, N2:3.76"; g.equilibrate("HP"); print(f"adiabatic flame T {g.T:.0f} K")
import openmdao.api as om
p = om.Problem(); p.model.add_subsystem("f", om.ExecComp("y=(x-3)**2 + x*z + (z+4)**2 - 3"), promotes=["*"])
p.driver = om.ScipyOptimizeDriver(optimizer="SLSQP", disp=False); p.model.add_design_var("x", -50, 50); p.model.add_design_var("z", -50, 50); p.model.add_objective("y")
p.setup(); p.run_driver(); print("openmdao", om.__version__ if hasattr(om, "__version__") else "", "optimum x,z =", p.get_val("x").round(3), p.get_val("z").round(3))
