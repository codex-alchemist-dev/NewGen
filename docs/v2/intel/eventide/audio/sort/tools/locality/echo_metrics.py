"""Room-acoustic metrics from accuracy.c echograms (1 ms energy bins). Usage: echo_metrics.py ref.txt case.txt [...]"""
import sys, numpy as np
def load(p): return np.loadtxt(p)
def edc_db(e):
    s = np.cumsum(e[::-1])[::-1]; return 10*np.log10(s/s[0] + 1e-30)
def slope_rt(e, a, b):
    d = edc_db(e); t = np.arange(len(e))*1e-3
    i = np.where((d <= a) & (d >= b))[0]; k = np.polyfit(t[i], d[i], 1)[0]; return -60/k
def clarity(e, ms): return 10*np.log10(e[:ms].sum()/e[ms:].sum())
def met(e): return dict(T30=slope_rt(e,-5,-35), EDT=slope_rt(e,0,-10), C50=clarity(e,50), C80=clarity(e,80))
ref = load(sys.argv[1]); mr = met(ref)
print(f"{'case':14s} {'T30 s':>7s} {'EDT s':>7s} {'C50 dB':>7s} {'C80 dB':>7s} {'early%':>7s} {'late%':>7s} {'corr0-50':>8s} {'corr50-400':>10s}")
for p in sys.argv[1:]:
    e = load(p); m = met(e)
    ee = (e[:50].sum()/ref[:50].sum()-1)*100; le = (e[80:400].sum()/ref[80:400].sum()-1)*100
    c1 = np.corrcoef(e[:50], ref[:50])[0,1]; c2 = np.corrcoef(e[50:400], ref[50:400])[0,1]
    print(f"{p.split('/')[-1]:14s} {m['T30']:7.3f} {m['EDT']:7.3f} {m['C50']:7.2f} {m['C80']:7.2f} {ee:7.1f} {le:7.1f} {c1:8.4f} {c2:10.4f}")
