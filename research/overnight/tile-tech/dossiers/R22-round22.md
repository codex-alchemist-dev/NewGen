# Round 22: which assumption could break the routes? (sensitivity)

Status: check only. Script sims/round22_sensitivity.py. Every line of the 0.8 W reading route (C75) and the 5.7 W Efficiency ledger (C70-C74) was swung to 2×, or to a stated worst case.

## 0.8 W reading route (base 0.41 W)
- **Only one line can break it on its own: ZAM self-refresh.** At 5× JEDEC retention instead of 10× (0.645 W) the total is 0.93 W.
- Every other line doubled one at a time stays ≤0.63 W, including the TD at a full 0.3 W.
- Doubling every line at once gives 0.82 W, just over.
- **Break-even:** the other lines total 0.28 W, so ZAM self-refresh may use 0.52 W. That means **06E-M needs ≥2.5× JEDEC retention for V1's 0.8 W reading case, and ≥5.9× for the 0.5 W Supersaver floor.** The ≥10× in R4-4 / question 0 has margin; 6× is the true floor for 0.5 W.

## 5.7 W Efficiency (base 2.48 W)
- **Only one line breaks it: ZAM without power-down** (6.4 W → 7.56 W total).
- The Druid hub floor (3 W) still fits at 5.43 W, and so does the fabric at the full battery rung (3.45 W).
- Doubling every line at once gives 4.97 W, which still fits.
- **Break-even:** ZAM may use 4.54 W. **R10-1 alone (1.76 W) is enough.** R11-1 and R12-1 are margin, not needed, which takes the pressure off the R12-1 never-gate question.

## Net
- The routes rest on just two requirements: **06E-M retention ≥6× (≥10× preferred)** and **R10-1 ZAM fast power-down.** Everything else has at least 2× slack.
- Question 0 for Francis gets a sharper form: ≥6× is the floor, ≥10× is the comfortable target.
