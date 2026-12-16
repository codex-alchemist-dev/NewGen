# Round 197: A4+PW2 second pass (on-package 48 V input stage feeding the FOveros 2.0 Deep-stack power spine)

> **Update (round 250):** Third pass: OVERLAP. Francis kept per-island on-package regulators (Dec 16) fed from a <=2.4 V rail, plus replaceable regulator edge tiles. A4 narrows to the 48 V -> <=2.4 V input stage only (proposed 48->6 V GaN DCX at ~98% per arXiv 2606.25281, then 6->2.4 V). The ~1.4 V output target is superseded. No re-rank. See round250/281-A4-PW2-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 51, value 0.42, conf 0.8 (raised in r142). Status E.

**Extension framing kept:** A4 is only the 48 V -> ~1.4 V step **before** the approved FOveros 2.0 Deep-stack power spine (#5, per-tier SC 2:1, 1.4 -> 0.7 V). It does not re-propose the spine.

## V1 re-check
Re-grepped Intel/Eventide/** (style and script stripped) for 48 V, IVR/FIVR/DLVR and PowerVia (counts printed in this round's run). Consistent with r142:
- PowerVia is on-die backside power on all three nodes.
- No package-level conversion stage, and no FIVR/IVR/DLVR, is named.
- This regex finds no 48 V hit (r142's single hit was an Elementalist false match).
G.

## New evidence
- **Princeton MSC-PoL** (multistack switched-capacitor point-of-load VRM with coupled magnetics; TPEL, TechRxiv Feb 2023): **48 V -> 1 V at 450 A** from two modules, **91.7 % peak / 85.8 % full load**, 621-724 W/in3. G.
- Search listing only (not fetched; IBM page 404): "A 94.7% efficiency direct step-down switched-tank-based 48V-to-1V/3.3V hybrid converter". A (title only, no load point).

## What it changes
- r142 assumed the GaN 48 -> 1.4 V stage at **92.5 %**. The best published 48 V -> ~1 V full-load figure found is **85.8 %**. 48 -> 1.4 V is a slightly easier ratio, so **~88 % at full load** is a fairer central assumption (A). 92.5 % remains a peak figure.
- Chain efficiency at 2 kW (first stage x spine SC 85-90 %), loss on the package:

| First stage | Spine 85 % | Spine 90 % |
|---|---|---|
| 92.5 % (r142) | 544 W | 402 W |
| **88 % (central, A)** | **674 W** | **525 W** |
| 85.8 % (published full load) | 742 W | 590 W |

- **r142's 400-550 W package conversion heat is likely 525-675 W.** The trade-off r142 flagged (the floorplan's 2 kW runs count tile power only) is bigger than stated. A floorplan re-run with converter heat placed should use **~600 W** of extra package heat as its central case (A).
- Still the case: A4 is the only route that gets 2,000 W in at 50 A instead of ~2,500 A. The value holds, but the thermal bill is higher.
- **No re-rank.** r142 raised confidence on the existence of the stage, which is unchanged. Efficiency affects the thermal trade-off, not whether A4 is needed for 2 kW.

## Rule (proposed)
- Distributed GaN chiplet stages under or beside each high-power tile (r142).
- Size the dock and thermal model for **~600 W of conversion loss at 2 kW docked**.
- HWTD should prefer operating points near the stage's peak-efficiency load (phase shedding across distributed stages), which recovers part of the 92 %-vs-86 % gap at partial load. A.

## Still open
- Floorplan re-run with converter heat placed (floorplan thread, not this one).
- The spine's real SC efficiency.
