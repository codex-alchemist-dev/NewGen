"""Metrics for dynacc.c echograms (1 ms bins): energy in room B, early/late split, C50, EDT. Usage: dyn_metrics.py ref case..."""
import sys, numpy as np
def m(e):
    t0 = np.nonzero(e)[0][0]; x = e[t0:]
    s = np.cumsum(x[::-1])[::-1]; d = 10*np.log10(s/s[0] + 1e-30); t = np.arange(len(x))*1e-3
    i = np.where(d >= -10)[0]; edt = -60/np.polyfit(t[i], d[i], 1)[0]
    return dict(t0=t0, early=x[:50].sum(), late=x[50:].sum(), total=x.sum(), C50=10*np.log10(x[:50].sum()/x[50:].sum()), EDT=edt)
def db(a, b): return 10*np.log10(a/b)
ref = m(np.loadtxt(sys.argv[1]))
print(f"{'case':16s} {'onset ms':>8s} {'total dB':>8s} {'early dB':>8s} {'late dB':>8s} {'C50 dB':>7s} {'EDT s':>6s}   (dB relative to {sys.argv[1].split('/')[-1]})")
for p in sys.argv[1:]:
    r = m(np.loadtxt(p))
    print(f"{p.split('/')[-1]:16s} {r['t0']:8d} {db(r['total'],ref['total']):+8.2f} {db(r['early'],ref['early']):+8.2f} {db(r['late'],ref['late']):+8.2f} {r['C50']:7.2f} {r['EDT']:6.3f}")
