"""Round 23: first budget-arithmetic estimate of X7 579HKX at its V1 1,100 W Unleashed ceiling on the canon VC-fin dock.
Read-only inputs, copied to /tmp/x7fp (floorplan files untouched): scenarios_x9.json 'unleashed2000' + 'dock_vcfin_lhp_base';
floorplan out/round14/README.md B6c 2 kW block peaks (E1080 92.5, CPU 94.7, ZAM 83.3, MC 66.4 C). No HotSpot run.
Method: block peak = dock base + local rise. Dock base = T_vapor + P*R_chain, T_vapor = 25 + P/(hA), hA = 160 W/K, R_chain 0.0023 K/W
(both from the preset label). Local rise from X9 at 2 kW, held (upper) or with a crosstalk share scaled by total power (lower, A)."""
import json
S=json.load(open('/tmp/x7fp/scenarios_x9.json'))
u=S['scenarios']['unleashed2000']; me=S['memory_energy']
def total(sc,stacks):
    z=sc['zam_TBps']*1e12*8*me['dram_pJ_per_bit']*1e-12 + stacks*me['stack_idle_W']*0   # dynamic only (idle folded in, small)
    mc=sc['zam_TBps']*1e12*8*me['mc_pJ_per_bit']*1e-12 + me['mc_idle_W']
    t=sum(sc['compute'])+sum(sc['gpu'])+len(sc['gpu'])*sc['grfl4_each']+sc['fabric_base']+z+mc
    t+=sum(v for k,v in sc.items() if k in ('kachekore','lpisland','druid','hnpu','lpnpu','threaddirector','bionzxr','klangkerne','kanvas2d','io','display','killers1','psm','ipu','mfx','gna'))
    return t,z,mc
x9,z9,mc9=total(u,8)
x7=dict(u); x7['compute']=[119,119]; x7['gpu']=[254.38,254.38]; x7['zam_TBps']=6*5.3/2   # V1 X7: 2 compute + 2 E1080; kept ladder 6 stacks
x7t,z7,mc7=total(x7,6)
out=[f"X9 unleashed2000 inputs sum: {x9:.0f} W (ZAM {z9:.0f}, MC {mc9:.0f})",
     f"X7 same per-tile watts, 2 compute + 2 E1080, ZAM 6 stacks at {x7['zam_TBps']:.1f} TB/s: {x7t:.0f} W (ZAM {z7:.0f}, MC {mc7:.0f}) vs V1 ceiling 1,100 W"]
hA=160.0; R=0.0023
def base(P): return 25+P/hA+P*R
b9=base(2000); b7=base(1100)
out.append(f"Dock base (T_vapor + P*R_chain): X9 2,000 W {b9:.1f} C; X7 1,100 W {b7:.1f} C (vapor {25+1100/hA:.1f} C)")
peaks={'CPU block (119 W / 43 mm2)':94.7,'E1080':92.5,'ZAM':83.3,'MC':66.4}
share=0.3   # A: share of each block's local rise that is lateral crosstalk through the VC, scaled with total power
out.append("| Block | X9 2 kW (B6c, HotSpot) | local rise | X7 1.1 kW upper (rise held) | X7 lower (30 % crosstalk scaled) |")
out.append("|---|---|---|---|---|")
for k,p in peaks.items():
    r=p-b9; up=b7+r; lo=b7+r*(1-share+share*1100/2000)
    out.append(f"| {k} | {p:.1f} | {r:.1f} | {up:.1f} | {lo:.1f} |")
out.append(f"Margin to Tj 105 C at the hottest block: {105-(b7+peaks['CPU block (119 W / 43 mm2)']-b9):.0f}-{105-(b7+(94.7-b9)*(1-share+share*0.55)):.0f} K")
# how far could X7 push the CPU block before 105 C (rise ~ linear in block power at fixed area, upper case)?
r_cpu=94.7-b9
out.append(f"CPU block headroom (upper case): rise scales ~linearly with block watts -> {119*(105-b7)/r_cpu:.0f} W per compute tile at 105 C (vs 119 W)")
s="\n".join(out); print(s); open("x7_thermal_budget.out","w").write(s+"\n")
