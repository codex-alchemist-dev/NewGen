"""SoRT V2 round 13: Horizon Tail shapes set by A6 probe rays, with the A7 resident set (N = 15).
Columns as in hz_pos.py. Probe rays are exactly 1 in PROBE listener rays, so probe sums x PROBE estimate the
all-ray sums without using the reference. Tail variants, all set from probes only:
 gk    : gain g and onset ratio k (round 12's A6)
 gkt   : g, k and the decay time constant tau, fitted to the probes' outside-only echogram (EDC -5..-25 dB)
 env   : the probes' outside-only echogram itself, x64, smoothed with a 15 ms moving average (Horizon Tail plays the
         measured far-return envelope; delay lines hold it)
 env+x : env, with the late part (where the probe envelope falls below 1e-3 of its peak) continued as an exponential
         at the probe-fitted tau
Usage: PROBE=4 hz_tail.py DIR   (PROBE = the trace5 PROBE value used; 4 = 1 in 64 averaged over 32 blocks)"""
import sys, os, numpy as np
PS=float(os.environ.get("PROBE","64"))
np.seterr(all='ignore')
def edc(e): s=np.cumsum(e[::-1])[::-1]; return 10*np.log10(s/s[0]+1e-30)
def rt(e,a,b):
    d=edc(e); t=np.arange(len(e))*1e-3; i=np.where((d<=a)&(d>=b))[0]
    return -60/np.polyfit(t[i],d[i],1)[0] if len(i)>=5 else float('nan')
def C(e,ms): return 10*np.log10(e[:ms].sum()/e[ms:].sum())
def met(e): return dict(T30=rt(e,-5,-35),EDT=rt(e,0,-10),C50=C(e,50),C80=C(e,80))
def err(e,ref):
    m,r=met(e),met(ref); return (100*(m['T30']/r['T30']-1),100*(m['EDT']/r['EDT']-1),m['C50']-r['C50'],m['C80']-r['C80'])
def ok(e): return abs(e[0])<=5 and abs(e[1])<=5 and abs(e[2])<=1 and abs(e[3])<=1
def tail(cross,g,tau,k):
    t=np.arange(1000); out=np.zeros(1000)
    for t0 in np.nonzero(cross)[0]:
        on=int(round(k*t0))
        if on>=1000: continue
        tt=t[on:]-on; out[on:]+=cross[t0]*g*(np.exp(-tt/tau)-np.exp(-(tt+1)/tau))
    return out
def smooth(x,w=15): return np.convolve(x,np.ones(w)/w,mode='same')
names={'0':'rooms','1':'museum','2':'urban','3':'office','4':'forest T8'}
d=sys.argv[1]; ks=np.arange(0.5,2.51,0.05); res={}
for sc in '01234':
    P={p:np.loadtxt(f"{d}/echo_s{sc}_p{p}.txt") for p in '12345'}
    tau0=met(sum(P.values())[:,1])['T30']*1000/13.82
    for p,A in P.items():
        f=A[:,1]; ins=A[:,3]; cr=A[:,5]; pall=A[:,6]; pin=A[:,8]; pcr=A[:,10]; pout=pall-pin
        g=pout.sum()/max(pcr.sum(),1e-30)
        tp=rt(pout,-5,-25)*1000/13.82 if pout.sum()>0 else tau0
        if not np.isfinite(tp) or tp<=0: tp=tau0
        V={}
        k=min(ks,key=lambda k:abs(err(pin+tail(pcr,g,tau0,k),pall)[0])) if g>0 else 1
        V['gk']=ins+tail(cr,g,tau0,k)
        k2=min(ks,key=lambda k:abs(err(pin+tail(pcr,g,tp,k),pall)[0])) if g>0 else 1
        V['gkt']=ins+tail(cr,g,tp,k2)
        env=smooth(pout)*PS; V['env']=ins+env
        e2=env.copy(); pk=env.max() if env.max()>0 else 1; idx=np.where(env>1e-3*pk)[0]
        if len(idx): j=idx[-1]; e2[j:]=env[j]*np.exp(-(np.arange(1000-j))/tp)
        V['env+x']=ins+e2
        res[(names[sc],p)]=(100*(f.sum()-ins.sum())/f.sum(),{v:err(e,f) for v,e in V.items()},err(ins,f))
vs=['gk','gkt','env','env+x']
print(f"{'scene':10s} pos  far%  | none T30  | "+' | '.join(f'{v:>5s}: T30  EDT  C80' for v in vs))
for (sc,p),(far,E,n) in res.items():
    print(f"{sc:10s} p{p} {far:5.2f} | {n[0]:+6.1f}%   | "+' | '.join(f"{E[v][0]:+5.1f} {E[v][1]:+4.1f} {E[v][3]:+.2f}{'' if ok(E[v]) else '*'}" for v in vs))
for v in vs:
    print(f"{v:6s}: {sum(ok(E[v]) for _,E,_ in res.values())}/25 inside JND; worst |T30| {max(abs(E[v][0]) for _,E,_ in res.values()):.1f}%, |EDT| {max(abs(E[v][1]) for _,E,_ in res.values()):.1f}%, |C80| {max(abs(E[v][3]) for _,E,_ in res.values()):.2f} dB")
print("* = outside JND (T30/EDT 5%, C50/C80 1 dB). A7 resident set, N = 15.")
