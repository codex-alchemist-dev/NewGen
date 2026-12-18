"""P7 per-thread energy metering accuracy (round 4, Dec 17 2026). Model, not measurement.

Ground truth per rail: the per-island regulator's current sense, with a gain
error (precedent: smart power stages state +-3% IMON accuracy, e.g. Renesas
ISL99227), 16-bit quantization over 60 A, and a voltage setpoint error of 1-2 mV
at 0.25 V (04A ELECTRICAL fine steps).

Per-thread share on an SMT-shared core: rail energy x each thread's
event-weighted share. Weights per event type are re-fitted every 1 ms by
non-negative least squares against the rail. The true per-event energies drift
+-15% with program phase, and each thread's energy per event differs by a
hidden +-20% factor that changes every 50 ms (unknown to the model), plus 5%
per-sample noise. Gain and voltage errors are fixed per part.
Static leakage is split by time share.

Reports the error of each thread's 1 s energy against its true energy.
"""
import numpy as np
from scipy.optimize import nnls

rng = np.random.default_rng(3)
SAMPLES_PER_MS = 100          # rail samples per calibration window (10 us each)
MS = 1000                     # 1 s
N_EV = 4                      # event types: int ops, vector ops, L2 misses, branches


import os
TRIMMED = os.environ.get("TRIMMED") == "1"   # round 10: gain trimmed at test, rail voltage measured
GAIN = 0.005 if TRIMMED else 0.03
VERR = 0.002 if TRIMMED else 0.008


def rail_error(true_e, gain, v_err):
    q = 0.92e-3 * 0.25 * 1e-5 * rng.uniform(-0.5, 0.5, size=true_e.shape)  # 0.92 mA step, 10 us sample
    return true_e * (1 + gain) * (1 + v_err) + q


def trial(smt):
    nthreads = 2 if smt else 1
    base_w = rng.uniform(0.5, 2.0, size=N_EV) * 1e-9     # J per event (relative)
    leak = 4e-3 * 1e-5                                    # 4 mW cluster leakage x 10 us
    true_thread = np.zeros(nthreads)
    est_thread = np.zeros(nthreads)
    w_est = base_w.copy()
    gain = rng.uniform(-GAIN, GAIN)          # +-3% IMON (precedent), fixed per part; +-0.5% after test trim
    v_err = rng.uniform(-VERR, VERR)         # 1-2 mV at 0.25 V -> +-0.4-0.8%; +-0.2% with a measured rail voltage
    tf = np.ones(nthreads)
    for ms in range(MS):
        if ms % 50 == 0:                      # per-thread energy-per-event mismatch, new each 50 ms phase
            tf = rng.uniform(0.8, 1.2, size=nthreads)
        drift = base_w * (1 + rng.uniform(-0.15, 0.15, size=N_EV))
        ev = rng.poisson(lam=rng.uniform(200, 2000, size=(SAMPLES_PER_MS, nthreads, N_EV)))
        per_thread_dyn = (ev * drift).sum(2) * tf * (1 + rng.normal(0, 0.05, size=(SAMPLES_PER_MS, nthreads)))
        busy = rng.uniform(0.3, 1.0, size=(SAMPLES_PER_MS, nthreads))
        per_thread_leak = leak * busy / busy.sum(1, keepdims=True)
        true = per_thread_dyn + per_thread_leak
        rail = rail_error(true.sum(1), gain, v_err)
        true_thread += true.sum(0)
        if nthreads == 1:
            est_thread += rail.sum()
            continue
        # split each sample's rail energy by the current weights
        dyn_est = (ev * w_est).sum(2)
        rail_dyn = np.maximum(rail - leak, 0)
        share = dyn_est / dyn_est.sum(1, keepdims=True)
        est_thread += (rail_dyn[:, None] * share + per_thread_leak).sum(0)
        # recalibrate weights against the rail every 1 ms
        X = ev.sum(1).astype(float)
        w_fit, _ = nnls(X, rail_dyn)
        if np.all(w_fit > 0):
            w_est = w_fit
    return (est_thread - true_thread) / true_thread


for smt in [False, True]:
    errs = np.concatenate([trial(smt) for _ in range(60)])
    print(f"{'SMT-shared core' if smt else 'single-thread core'}: "
          f"mean |error| {100*np.mean(np.abs(errs)):.2f}%, 95th pct {100*np.percentile(np.abs(errs), 95):.2f}%, "
          f"max {100*np.max(np.abs(errs)):.2f}%")
