# LP Island: Lunar Eclipse (UHE) power reading (reference only)

This is overnight research, not V2. Darkmont LPE's 0.18 W per core is already backed in the sibling folder (`v1-cpu-gpu-sku/efficiency/cpu-backing-routes.md` §4: ~0.55 V at 0.8 GHz on 06E), so it isn't repeated here. This file covers Lunar Eclipse (UHE), which the sibling folder doesn't. Nothing here is a decision.

## V1 figures (hub card, LP Island)
- Base clock 1.6 GHz, max turbo 4.8 GHz.
- 6-wide decode, 3 MB L2 per core, no SMT.
- "Performance target ≥ PTL P-core (ST)".
- "TDP operating range 1.2W – 8W".
- "Idle power <0.2W (gate off)".

UHE counts per family (FAMILY-TECH-MAP): Core 500 2–4, Ultra 4, Xeon 16, Atom 1–3, Atom Ultra 2–4.

## The one reading question: is "1.2 W – 8 W" per core or per island?

| Reading | X9 (16 UHE) at the top of the range | Atom (up to 3 UHE) | Atom Ultra (up to 4) |
|---|---|---|---|
| **Per core** | 16 × 8 = **128 W**, which is 73% of the 176 W Performance envelope | 24 W, which is **8–12× Atom's 2–3 W envelope** | 32 W, 2.7–6.4× its 5–12 W envelope |
| **Per island** (all UHE together) | 8 W ÷ 16 = 0.5 W per core | 8 W, 2.7–4× the envelope | 8 W, inside the upper Ultra parts |

- A single core at 4.8 GHz matching a Panther Lake P-core in single-thread performance would, on real silicon, draw well above 1.2 W. Real P-cores at that clock draw many watts per core; no measured single-core figure was sourced tonight (Notebookcheck's 258V page gives only the PL1 17 W / PL2 37 W limits). **So 8 W reads most naturally as a per-core ST turbo ceiling,** and 1.2 W as a per-core sustained floor.
- On the **per-core reading**, the 06E efficiency node is what makes "P-core ST at ≤8 W" a strong claim. It fits the V1 framing: 06E is the "IPC-focused" efficiency node, and +22% rIPC is canon.
- On that reading, UHE all-core turbo on X9 or Atom can't run inside the family envelopes. That is normal: real chips never all-core turbo their ST bins. **But the TD's budget allocation (POWER-ROLLUPS) is again the unstated piece.**

## Findings (reference only)
1. **"1.2 W – 8 W" doesn't say whether it is per core or per island.** Read per core (the more natural reading for an ST-turbo core), it is a believable 06E claim for one core. Atom then can't turbo even one UHE inside its 2–3 W envelope without the TD borrowing from other blocks.
2. **"<0.2 W idle (gate off)" is consistent with POWER-BUDGET** only if it covers the whole island when gated. Per core at 16 UHE it would be 3.2 W of idle on X9. This is the same per-core / per-island ambiguity.
3. These two questions fold into OPEN-QUESTIONS #49 (Atom rescaled tile figures) and #46 (per-family power split), so no new number is added.
