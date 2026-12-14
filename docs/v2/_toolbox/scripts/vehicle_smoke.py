"""Vehicle dynamics smoke test: CommonRoad single-track (bicycle) model, Ford Escort parameter set (vehicle 1),
step-steer at 20 m/s, integrated with scipy. Saves the path. Usage: python vehicle_smoke.py OUTDIR"""
import sys, os, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.integrate import odeint
from vehiclemodels.parameters_vehicle1 import parameters_vehicle1
from vehiclemodels.init_st import init_st
from vehiclemodels.vehicle_dynamics_st import vehicle_dynamics_st
out = sys.argv[1]; os.makedirs(out, exist_ok=True); p = parameters_vehicle1()
x0 = init_st([0, 0, 0, 20.0, 0, 0, 0])
def f(x, t): return vehicle_dynamics_st(x, [0.15 if t < 1.0 else 0.0, 0.0], p)  # steer rate rad/s for 1 s, no accel
t = np.linspace(0, 5, 501); X = odeint(f, x0, t)
plt.plot(X[:, 0], X[:, 1]); plt.axis("equal"); plt.title("single-track model, step steer at 20 m/s"); plt.savefig(f"{out}/st_path.png", dpi=120)
print("final pos", X[-1, :2].round(2), "yaw rate [rad/s]", round(float(X[-1, 5]), 4), "slip angle", round(float(X[-1, 6]), 4))
