"""Metrics for foliage_acc.c echograms (1 ms bins). Times measured from the direct arrival (30 m, ~87 ms)."""
import sys, numpy as np
def m(e):
    t0 = np.nonzero(e)[0][0]; x = e[t0:]
    s = np.cumsum(x[::-1])[::-1]; d = 10*np.log10(s/s[0] + 1e-30); t = np.arange(len(x))*1e-3
    i = np.where(d >= -10)[0]; edt = -60/np.polyfit(t[i], d[i], 1)[0]
    j = np.where((d <= -5) & (d >= -25))[0]; t20 = -60/np.polyfit(t[j], d[j], 1)[0]
    return dict(first=x[:5].sum(), early=x[5:50].sum(), late=x[50:400].sum(), total=x.sum(), C50=10*np.log10(x[:50].sum()/x[50:].sum()), EDT=edt, T20=t20)
ref = m(np.loadtxt(sys.argv[1]))
print(f"{'case':12s} {'0-5 ms':>8s} {'5-50 ms':>8s} {'50-400':>8s} {'total':>8s} {'C50 dB':>7s} {'EDT s':>7s} {'T20 s':>7s}")
for p in sys.argv[1:]:
    r = m(np.loadtxt(p)); f = lambda k: f"{100*(r[k]/ref[k]-1):+7.1f}%"
    print(f"{p.split('/')[-1]:12s} {f('first')} {f('early')} {f('late')} {f('total')} {r['C50']:7.2f} {r['EDT']:7.3f} {r['T20']:7.3f}")
