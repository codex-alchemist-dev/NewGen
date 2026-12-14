"""PyBaMM smoke test: DFN model, Chen2020 parameter set, 1C discharge, saves voltage curve. Usage: python pybamm_smoke.py OUTDIR"""
import sys, os, pybamm, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
model = pybamm.lithium_ion.DFN(); p = pybamm.ParameterValues("Chen2020")
exp = pybamm.Experiment(["Discharge at 1C until 2.5 V", "Rest for 10 minutes", "Charge at 0.5C until 4.2 V"])
sol = pybamm.Simulation(model, parameter_values=p, experiment=exp).solve()
t = sol["Time [h]"].entries; v = sol["Voltage [V]"].entries
plt.plot(t, v); plt.xlabel("time [h]"); plt.ylabel("V"); plt.title("PyBaMM DFN, Chen2020 cell"); plt.savefig(f"{out}/pybamm_dfn_cycle.png", dpi=120)
print("pybamm", pybamm.__version__, "discharge capacity [A.h]:", round(float(sol.cycles[0]["Discharge capacity [A.h]"].entries[-1]), 3))
