# Round 29: comb-laser wall-plug floor vs decided ~10 fJ/bit fabric ladder (proposed, research only)
# Sources: QD comb Sci.Rep.2024 PMC10879486: >30% ex-facet PCE peak @200 mA, 89 lines >1 mW, ~2.5 mW avg, 25 GHz, 210 mW usable @500 mA
#          Electrically pumped microcomb arXiv 2310.20157: 5.6% total WPE (385 mW elec -> 11 mW, ~60 lines @39.6 GHz)
R_LAMBDA = 112e9          # b/s per wavelength (assumption, same as earlier rounds)
E_RX_OPT = 0.5e-15        # J/bit optical at receiverless detector (1 fF x 0.5 V, R=1 A/W) (assumption)
rungs = {"battery":0.1e15, "docked":1e15, "unleashed":8e15}
budget = 10e-15
lasers = {"QD comb best (30%)":0.30, "QD comb derated (20%)":0.20, "Kerr microcomb all-in (5.6%)":0.056}
print("Laser energy per bit = E_rx * 10^(loss/10) / WPE (rate-independent)")
for loss in (4,6,8,10):
    row=[]
    for n,w in lasers.items():
        e = E_RX_OPT*10**(loss/10)/w
        row.append(f"{n}: {e*1e15:5.1f} fJ")
    print(f" link loss {loss:2d} dB | "+" | ".join(row))
print()
loss=6
for r,bps in rungs.items():
    lam = bps/R_LAMBDA
    popt = lam*E_RX_OPT*10**(loss/10)*R_LAMBDA
    combs = popt/0.21   # one QD comb ~210 mW usable, lines split across links
    print(f"{r:9s} {bps/1e15:4.1f} Pbps  {lam:8.0f} lambdas  laser optical {popt:6.2f} W  QD combs {combs:5.1f}  budget {bps*budget:5.1f} W")
    for n,w in lasers.items():
        pe = popt/w
        print(f"    {n:30s} laser elec {pe:7.2f} W = {100*pe/(bps*budget):5.0f}% of 10 fJ/bit budget")
print()
# granularity floor: a comb cannot be dimmed below its efficient point; one comb is the lit unit
for I_mA,P_mW in ((200,None),(500,210)):
    pass
print("Single-comb lit floor (QD, 1.4-1.6 V gain section assumed): 200 mA -> 0.28-0.32 W elec; 500 mA -> 0.70-0.80 W elec")
print("=> any lit fabric state costs >= ~0.3 W laser even at ~0 traffic; matches R13's assumed 0.3 W comb floor")
print("Max lit fabric bits per 0.3 W comb at 6 dB: ~%.0f Tbps" % (0.06/ (E_RX_OPT*10**(0.6))/1e12))
