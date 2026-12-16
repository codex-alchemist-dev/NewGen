# Round 22: which assumption (A) could break the 0.8 W reading route (C75) or the 5.7 W Efficiency ledger (C70-C74)? Each A swung 0.5x..2x (some to a stated worst).
read={"LPE core (E1 NTV)":0.09,"LPNPU retention (A)":0.03,"TD R15-1":0.08,"IPU IGZO (A)":0.005,"Killer+SONAR+Klang+GNA (V1)":0.063,"ZAM SR @10x (R4-4)":0.129,"Kache IGZO (A)":0.005,"fabric Ember+seed":0.007}
eff={"ZAM R10-12":1.32,"fabric R13":0.033,"CPU 2 cores":0.30,"Druid retention (A)":0.05,"TD R15-1":0.09,"I/O+Killer (A)":0.25,"Kache+PMIC (A)":0.30,"LP/sensing+display":0.14}
def tornado(led,limit,name,worst=None):
    base=sum(led.values()); print(f"== {name}: base {base:.2f} W vs limit {limit} W")
    rows=[]
    for k,v in led.items():
        hi=v*2 if not (worst and k in worst) else worst[k]
        rows.append((hi-v,k,v,hi))
    for d,k,v,hi in sorted(rows,reverse=True):
        print(f"  {k:30s} {v:.3f} -> {hi:.3f}: total {base+d:.2f} W {'BREAKS' if base+d>limit else 'ok'}")
    allx2=base*2; print(f"  every line 2x at once: {allx2:.2f} W {'BREAKS' if allx2>limit else 'ok'}")
tornado(read,0.8,"0.8 W reading route",worst={"ZAM SR @10x (R4-4)":1.29*0.5,"TD R15-1":0.3})
tornado(eff,5.7,"5.7 W Efficiency ledger",worst={"ZAM R10-12":6.4,"Druid retention (A)":3.0,"fabric R13":1.0})
print("== break-even ==")
others=sum(v for k,v in read.items() if not k.startswith("ZAM"))
for lim in (0.8,0.5):
    z=lim-others; print(f"  {lim} W: ZAM SR may use {z:.3f} W -> retention needed >= {1.29/z:.1f}x JEDEC (was stated >=10x)")
o2=sum(v for k,v in eff.items() if not k.startswith("ZAM"))
print(f"  5.7 W Efficiency: ZAM may use {5.7-o2:.2f} W -> R10-1 alone (1.76 W) is enough; R11-1/R12-1 are margin, not needed")
