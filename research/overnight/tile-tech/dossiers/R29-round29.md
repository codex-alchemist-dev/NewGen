# Round 29: comb-laser wall-plug floor (proposed, research only; not V2)

Asked by the coordinator: size the comb-laser floor against the decided ~10 fJ/bit fabric ladder and check the decided LP-only dark-link mode.

## Real numbers used
- QD comb laser (Sci. Rep. 2024, PMC10879486): >30% ex-facet power conversion at 200 mA; 89 lines, each >1 mW, ~2.5 mW average; 25 GHz spacing; 210 mW usable at 500 mA. O-band.
- Electrically pumped Kerr microcomb (arXiv 2310.20157): 5.6% all-in wall-plug; 385 mW electrical gives 11 mW comb; ~60 lines at 39.6 GHz.
- Assumptions: receiverless detector needs ~0.5 fJ/bit optical (1 fF x 0.5 V, 1 A/W); 112 Gbps per wavelength; 6 dB laser-to-detector loss.

## Result (C87, sims/round29_comb_floor.*)
- Laser energy per bit does not depend on the rung: = 0.5 fJ x link loss / WPE.
  - QD comb at 30%: 6.6 fJ/bit at 6 dB (66% of 10 fJ). At 20%: 10 fJ (the whole budget).
  - Kerr microcomb at 5.6%: 35 fJ/bit (3.5x the budget). So the decided 10 fJ/bit is reached with a QD-class comb; a Kerr microcomb at today's 5.6% would need ~35 fJ/bit (contrast only).
- Floor watts at 6 dB, QD comb 30% / 20%:
  - Battery 0.1 Pbps (budget 1 W): 0.66 / 1.0 W (~1 comb).
  - Docked 1 Pbps (budget 10 W): 6.6 / 10 W (~10 combs).
  - Unleashed 8 Pbps (budget 80 W): 53 / 80 W (~76 combs).
- So the laser is ~2/3 of every rung. The decided 10 fJ/bit is reached when the comb is a QD-class source at >=30% and link loss <=~6 dB, leaving ~3.4 fJ/bit for modulator drive, ring tuning and the rest.
- Granularity: one QD comb lit at its efficient point is ~0.3 W electrical. That is the true lit floor, whatever the traffic. It confirms the 0.3 W assumed in R13.

## Does the LP-only dark-link mode cover it on battery?
- Yes, when links are dark: lasers at 0 W, wake over copper (decided). The Supersaver 0.8 W and 5.7 W light-use routes already assume this.
- Gap between dark and the battery rung: any lit state costs >=~0.3 W (one comb) even near zero traffic. At the 0.1 Pbps rung that is fine (~0.66 W of the ~1 W rung), but light-traffic lit states pay ~0.3 W for very few bits. R13's Skeleton Fabric idea is what fills this gap.
- Wake: a QD mode-locked laser turns on in ns-us. A Kerr soliton needs a pump sweep to re-lock (typically ms). That also favours a QD comb for dark-link wake.

## Requirements this exposes (proposed)
1. Comb source = QD mode-locked comb (or a Kerr comb that reaches >=30% all-in). Not today's 5.6% microcomb.
2. Link budget <=~6 dB from laser to detector, including splitting.
3. Ring tuning near-zero static power (non-volatile or athermal trim). Thermal heaters would need more than the remaining ~3.4 fJ/bit.
4. One QD comb lights ~30 Tbps at 6 dB. Lit unit = one comb.
