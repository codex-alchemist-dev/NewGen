"""SoRT V2 rev 3.2 (a): error of Neighbourhood-Bounded Traversal + Horizon Tail against full traversal.
Input: trace5 ECHO files (cols: ms, all, inside4, inside15, cross4, cross15). 16 bounces, listener-origin rays.
Horizon Tail model: each ray's energy at its first outside hit feeds an exponential tail, decay = the zone's
baked RT60 (here the T30 of the full echogram), one baked gain per scene g = outside energy / crossing energy,
onset at the crossing time t0 (early rule) or 2*t0 (return-trip rule).
Usage: hz_err.py echo_s0.txt ... """
import sys, numpy as np
def edc(e): s=np.cumsum(e[::-1])[::-1]; return 10*np.log10(s/s[0]+1e-30)
def rt(e,a,b):
    d=edc(e); t=np.arange(len(e))*1e-3; i=np.where((d<=a)&(d>=b))[0]
    if len(i)<5: return float('nan')
    return -60/np.polyfit(t[i],d[i],1)[0]
def C(e,ms): return 10*np.log10(e[:ms].sum()/e[ms:].sum())
def met(e): return dict(T30=rt(e,-5,-35),EDT=rt(e,0,-10),C50=C(e,50),C80=C(e,80))
def tail(cross,g,tau,k):
    t=np.arange(1000); out=np.zeros(1000)
    for t0 in np.nonzero(cross)[0]:
        on=int(k*t0); 
        if on>=1000: continue
        tt=t[on:]-on; out[on:]+=cross[t0]*g*(np.exp(-tt/tau)-np.exp(-(tt+1)/tau))
    return out
names={'0':'rooms','1':'museum','2':'urban','3':'office','4':'forest T8'}
print(f"{'scene':10s} {'N':>3s} {'case':22s} {'far E%':>6s} {'T30 %':>6s} {'EDT %':>6s} {'C50 dB':>7s} {'C80 dB':>7s} {'0-80ms dB':>9s} {'80ms+ dB':>8s}")
for fn in sys.argv[1:]:
    D=np.loadtxt(fn); full=D[:,1]; m0=met(full); tau=m0['T30']*1000/13.82
    sc=names[fn.split('_s')[-1][0]]
    for N,ci,xi in [(15,3,5),(4,2,4)]:
        ins=D[:,ci]; cross=D[:,xi]; far=(full.sum()-ins.sum())/full.sum()*100
        g=(full.sum()-ins.sum())/cross.sum()
        for lab,e in [('truncated, no tail',ins),('+ Horizon Tail, onset t0',ins+tail(cross,g,tau,1)),('+ Horizon Tail, onset 2t0',ins+tail(cross,g,tau,2))]:
            m=met(e)
            de=10*np.log10(e[:80].sum()/full[:80].sum()); dl=10*np.log10(e[80:].sum()/full[80:].sum())
            print(f"{sc:10s} {N:3d} {lab:22s} {far:6.2f} {100*(m['T30']/m0['T30']-1):6.1f} {100*(m['EDT']/m0['EDT']-1):6.1f} {m['C50']-m0['C50']:7.2f} {m['C80']-m0['C80']:7.2f} {de:9.2f} {dl:8.2f}")
    print(f"{sc:10s} full: T30 {m0['T30']:.2f} s EDT {m0['EDT']:.2f} s C50 {m0['C50']:.2f} C80 {m0['C80']:.2f} dB")
print("JND (ISO 3382-1): T30/EDT 5%, C50/C80 1 dB.")
# Baked onset: the Horizon Tail's per-zone delay line is set at bake time. Fit the onset ratio k (1..2) per scene on T30.
print("\nBaked onset ratio k (per scene, fitted at bake on T30), N = 15 and N = 4:")
for fn in sys.argv[1:]:
    D=np.loadtxt(fn); full=D[:,1]; m0=met(full); tau=m0['T30']*1000/13.82; sc=names[fn.split('_s')[-1][0]]
    for N,ci,xi in [(15,3,5),(4,2,4)]:
        ins=D[:,ci]; cross=D[:,xi]; g=(full.sum()-ins.sum())/cross.sum()
        best=min(((abs(met(ins+tail(cross,g,tau,k))['T30']/m0['T30']-1),k) for k in np.arange(1,2.01,0.05)))
        e=ins+tail(cross,g,tau,best[1]); m=met(e)
        print(f"  {sc:10s} N={N:2d} k={best[1]:.2f}: T30 {100*(m['T30']/m0['T30']-1):+5.1f}%  EDT {100*(m['EDT']/m0['EDT']-1):+5.1f}%  C50 {m['C50']-m0['C50']:+.2f}  C80 {m['C80']-m0['C80']:+.2f} dB")
