"""SoRT V2 round 12: does a Horizon Tail baked once per scene hold across listener positions, and does a runtime
probe calibration fix it? Input: trace5 ECHO files echo_s<scene>_p<1..5>.txt (5 listener positions per scene; p2 is
0.3-0.5 m from a zone boundary or doorway, p3 is the scene's far corner). Columns 1-5: all rays; 6-10: probe rays
(1 in 64 listener rays, which ignore the bound).
 Baked:  gain g = pooled outside energy / pooled crossing energy over the 5 positions, RT60 = T30 of the pooled full
         echogram, onset ratio k chosen to minimise the worst |T30 error| over the 5 positions.
 Probe (A6): per position, g and k are estimated from the probe rays alone (they see the far return), RT60 as baked.
Usage: hz_pos.py DIR"""
import sys, numpy as np
np.seterr(all='ignore')
def edc(e): s=np.cumsum(e[::-1])[::-1]; return 10*np.log10(s/s[0]+1e-30)
def rt(e,a,b):
    d=edc(e); t=np.arange(len(e))*1e-3; i=np.where((d<=a)&(d>=b))[0]
    return -60/np.polyfit(t[i],d[i],1)[0] if len(i)>=5 else float('nan')
def C(e,ms): return 10*np.log10(e[:ms].sum()/e[ms:].sum())
def met(e): return dict(T30=rt(e,-5,-35),EDT=rt(e,0,-10),C50=C(e,50),C80=C(e,80))
def tail(cross,g,tau,k):
    t=np.arange(1000); out=np.zeros(1000)
    for t0 in np.nonzero(cross)[0]:
        on=int(round(k*t0))
        if on>=1000: continue
        tt=t[on:]-on; out[on:]+=cross[t0]*g*(np.exp(-tt/tau)-np.exp(-(tt+1)/tau))
    return out
def err(e,ref):
    m,r=met(e),met(ref); return (100*(m['T30']/r['T30']-1),100*(m['EDT']/r['EDT']-1),m['C50']-r['C50'],m['C80']-r['C80'])
def ok(e): return 'ok' if abs(e[0])<=5 and abs(e[1])<=5 and abs(e[2])<=1 and abs(e[3])<=1 else 'OVER'
names={'0':'rooms','1':'museum','2':'urban','3':'office','4':'forest T8'}
d=sys.argv[1]; ks=np.arange(0.5,2.51,0.05); summ=[]
for sc in '01234':
    P={p:np.loadtxt(f"{d}/echo_s{sc}_p{p}.txt") for p in '12345'}
    pool=sum(P.values()); tau=met(pool[:,1])['T30']*1000/13.82
    for N,ci,xi,pci,pxi in [(15,3,5,8,10),(4,2,4,7,9)]:
        g=(pool[:,1].sum()-pool[:,ci].sum())/max(pool[:,xi].sum(),1e-30)
        def berr(k): return {p:err(P[p][:,ci]+tail(P[p][:,xi],g,tau,k),P[p][:,1]) for p in P}
        kb=min(ks,key=lambda k:max(abs(x[0]) for x in berr(k).values())); B=berr(kb)
        print(f"{names[sc]:10s} N={N:2d}  baked: g={g:.3f} RT60={tau*13.82/1000:.2f} s k={kb:.2f}")
        for p in P:
            A=P[p]; f=A[:,1]; far=(f.sum()-A[:,ci].sum())/f.sum()*100; tr=err(A[:,ci],f)
            pg=(A[:,6].sum()-A[:,pci].sum())/max(A[:,pxi].sum(),1e-30)
            pk=min(ks,key=lambda k:abs(err(A[:,pci]+tail(A[:,pxi],pg,tau,k),A[:,6])[0]) if pg>0 else 0)
            pe=err(A[:,ci]+tail(A[:,xi],pg,tau,pk),f)
            b=B[p]; summ.append((names[sc],N,p,tr,b,pe))
            print(f"   p{p} far {far:5.2f}% | none: T30 {tr[0]:+6.1f}% EDT {tr[1]:+5.1f}% C80 {tr[3]:+.2f} {ok(tr):4s} | baked: T30 {b[0]:+6.1f}% EDT {b[1]:+5.1f}% C80 {b[3]:+.2f} {ok(b):4s} | probe g={pg:.3f} k={pk:.2f}: T30 {pe[0]:+6.1f}% EDT {pe[1]:+5.1f}% C50 {pe[2]:+.2f} C80 {pe[3]:+.2f} {ok(pe)}")
print("JND (ISO 3382-1): T30/EDT 5%, C50/C80 1 dB. p2 = next to a zone boundary or doorway, p3 = far corner.")
for N in (15,4):
    for j,lab in ((3,'no tail'),(4,'baked per scene'),(5,'probe-calibrated')):
        r=[s for s in summ if s[1]==N]; n=sum(ok(s[j])=='ok' for s in r)
        print(f"N={N:2d} {lab:17s}: {n}/25 positions inside JND on all four metrics; worst |T30| {max(abs(s[j][0]) for s in r):.1f}%, worst |EDT| {max(abs(s[j][1]) for s in r):.1f}%, worst |C80| {max(abs(s[j][3]) for s in r):.2f} dB")
