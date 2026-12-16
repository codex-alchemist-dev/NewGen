"""Round 58: AUD1 multichannel AEC in the day budgets. Baseline assumption (A): V1 calls already run AEC in software
on the CPU (calls are always cancelled somehow), so hardware AEC is a SAVING vs the CPU, not a pure add.
CPU AEC at ~25-50 pJ/MAC effective (A, scalar/SIMD incl. memory); hardware at 2 pJ/MAC (round 57).
Call hours: phone typical 0 h (round 19 has no call line), 594H work day 1.5 h (round 20), X9 battery day 1 h (round 21)."""
L=["# Round 58: AEC in the day budgets\n","| Day | Call h | AEC MMAC/s | HW AEC (mW) | CPU AEC (mW) | Net Wh/day | % of day |","|---|---|---|---|---|---|---|"]
for name,h,mmac,day in (("Phone typical",0.0,180,12.7),("594H work day",1.5,1200,62.7),("X9 battery day",1.0,1800,93.2)):
    hw=mmac*1e6*2e-12*1e3; lo,hi=mmac*1e6*25e-12*1e3, mmac*1e6*50e-12*1e3
    s_lo,s_hi=(lo-hw)*h/1000,(hi-hw)*h/1000
    L.append(f"| {name} | {h} | {mmac} | {hw:.1f} | {lo:.0f}-{hi:.0f} | -{s_lo:.3f} to -{s_hi:.3f} | {s_lo/day*100:.2f}-{s_hi/day*100:.2f} % |")
L.append("\nRound 45 morning-set active power: +2.4-3.6 mW of AEC during calls on top of ~1.45 W -> +0.2 %, inside rounding.")
L.append("AUD1's round 19 phone saving (-0.028 Wh, beamform on GNA not CPU) is unchanged: the phone typical day has no call hours, so AEC adds nothing there.")
out="\n".join(L); open('round58/aec_day.out','w').write(out+"\n"); print(out)
