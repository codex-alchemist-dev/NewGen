# Tile-tech overnight research: morning brief (Dec 16)

This is research only, not V2 and not page work. Every item is **proposed**, and Francis decides. Full detail is in INDEX.md (top 10, the full table with V1 coverage and case tags, and nine questions for Francis), sims/CHECKS.md (checks C1-C85) and dossiers/.

## What the night produced
- **Coverage:** dossiers for all 20 tiles. Tile 21, the missing-tiles survey, is owned by research-overnight/missing-tiles/. There were 23 rounds after that, and **every INDEX row has a check**.
- **Tools used:** HotSpot on the locked B6c floorplan (a copy, never the floorplan thread's files), McPAT, CACTI, Ramulator2, SCALE-Sim, plus analytic models.

## The headline: a route for every V1 X9 power figure
| V1 figure | Route | Result |
|---|---|---|
| Supersaver 0.5 W / "0.8W reading on the train" | R4-4 06E-M retention + R15-1 event-driven root director + LPNPU/IPU retention | ~0.41 W (C75). It needs Druid power-cut, as the TD page says. |
| Efficiency 5.7 W | R10-1 ZAM fast power-down (+ R13 fabric below the battery rung) | ~2.5-3.0 W (C70-C74) |
| Balanced 55 W | IVR bypass + R10-1 + Lane Dimmer | ~19% of the budget freed for compute; 51.7 °C (C78) |
| Performance 176 W | IVR bypass | 82.9 °C, vs 90.3 °C with an always-in-path 88% IVR (C39) |
| Unleashed 2 kW (dock) | R4-5 on-package IVR (≥92%) + F1 athermal rings + retention | 100.7 °C at ZAM 42 TB/s (C67). Classic ring heaters would give 117.8 °C. |

**Two requirements carry all of it (C81, C85):** 06E-M retention of at least ~6× JEDEC (10× is the comfortable target), which assumes Kache keeps ≤1 GB of IGZO live in Supersaver, and R10-1. Every other line has at least 2× slack. On the dock, the worst-corner dock (116.2 °C) is the load-bearing factor, and the HWTD governs it to ~1.83 kW, as already decided (C82).

**Per family (C83):** the X9 sets the retention spec. U9-594H is the tightest Efficiency case, with ZAM at 53% of its 2.5 W even with R10-1, so R11-1/R12-1 (power-down states inside powered stacks, never gating; Q7 is Francis's call) matter most there. R10-1 is needed on every ZAM SKU.

## FOveros 2.0 fabric: how the decided ~10 fJ/bit is reached (rounds 29-32)
- Full ledger 8.3-9.1 fJ/bit (C90): laser ~5.9 (2/3 of every bit), modulator 1.25, ser/des + clock 0.7-1.5, receiverless 0.4, ring trim ~0.05.
- Reached through: a QD-class comb at >=30% on the sending tile (R29); a <=5.5 dB path with ~0.3 dB FOveros 2.0 couplers and <=8 rings per bus (R31); F1 non-volatile ring trim (R30). Dark-link mode covers dark states; any lit state costs >=~0.3 W (one comb).

## Per-tile limit loops (rounds 33-40): every V1 figure checked against physics
- Fabric heat at Unleashed +1.7 C (103.6 C, under 105) wherever combs sit (R33).
- 2D Kanvas: V1's 0.8 W at 16 layers 8K HDR is reached by keeping layers in Kache (R34-1; 0.22 W vs 2.6 W from ZAM).
- Killer S1: V1's 0.8-1.2 W at 8x8 during 5 Gbps upload is reached by spending the two-chip array gain on power + Doherty PA (R35-1/2). PSM checks hold.
- Display/I-O: only docked 16K@1200Hz is hard (18 Tbps raw); compressed-domain scan-out + optical link + Kache scan-out (R36-1/2).
- Media: all V1 figures hold on nJ/px; MFX 0.6 W at 8K120 is tightest (R37-2). Wording: V1 "direct copper" IPU-BionzXR link is FOveros 2.0 under the all-photonic rule.
- NPUs: 13B "full context" on a 6-8 W HNPU needs grouped + 4-bit KV (22 W -> 2.3 W); shared KV format with XMX5 (R38-1); XeSS 48 MB vs 32 MB scratchpad (R38-2).
- Audio: ray budget and laptop crosstalk cancellation hold; R39-1 audible-first rays.
- Kache: residency asks pin 33-55% of V1 Kache (bandwidth only 5.5%); under ~16% with V2 tiers; R40-1 governor. **New Q10:** do V2 Kache tiers apply to every SKU?

## Top 10 (INDEX.md)
1. R4-4 06E-M retention
2. R15-1 event-driven root director
3. R10-1 ZAM fast power-down
4. R4-5 IVR + bypass
5. F1 rings, critical on both dock and battery
6. R2-ZAM-1 cool bank steering
7. N2 Draft & Verify
8. T2 Dispatch Ledger
9. R2-IPU-1 IGZO eSRAM
10. A1 V8 Redline

## Questions for Francis (INDEX, 0-10)
The top three:
- **Q0:** does 06E-M carry ≥10× retention? ≥6× is the floor.
- **Q9:** is Druid power-cut or on a 3 W floor? The V1 hub and TD pages disagree, and the answer sets the battery margin.
- **Q7:** does base-die domain idling inside a powered stack fit "never gated"? It is margin on X9 and real margin on U9-594H.

## Cross-checks
- Consistent with the missing-tiles rounds 36-49: A2 ↔ R5-3/R15-1, C7/MF4 ↔ L1/K4, and Q15/Q16/Q18 (C77).
- Druid items are context only, since Druid design is Francis's topic.
