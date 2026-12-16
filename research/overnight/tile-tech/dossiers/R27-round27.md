# Round 27: IGZO refresh energy, reconciled with missing-tiles round 82

Status: check plus a policy refinement; all PROPOSED. Script sims/round27_igzo_refresh.py. Basis shared with missing-tiles: refresh every **0.2 s**, energy swept over **0.01-0.3 pJ/bit**. Their r82 is building the first-principles number; until it lands, both folders use this sweep.

**Correction:** my earlier K4/C45 line (~0.02 mW cells, 5 mW in the ledgers) assumed 0.5 fJ/bit cells at a 1 s refresh. On the shared basis it is much larger.

| Case | 0.01 | 0.03 | 0.1 | 0.3 pJ/bit (mW) |
|---|---|---|---|---|
| R18-3 Druid snapshot 64 MB (context only) | 0.03 | 0.08 | 0.27 | 0.81 |
| R18-3 Druid snapshot 256 MB (context only) | 0.11 | 0.32 | 1.07 | 3.22 |
| K4 Kache IGZO 4 GB (V1 Kache size) | 1.7 | 5.2 | 17 | 52 |
| K4 Kache IGZO 12 GB (missing-tiles r51 V2 room) | 5.2 | 15 | 52 | **155** |

## Effect on the routes
- **R18-3:** at most ~3 mW, still ~1,000× under the hub's 3 W Druid floor. Context unchanged.
- **0.8 W reading route (C75):** 0.41 → 0.41-0.56 W. It still holds.
- **0.5 W Supersaver floor and the retention requirement (C81):** this is where it bites.

| Kache IGZO kept live in Supersaver | Retention 06E-M needs for 0.5 W |
|---|---|
| 12 GB at 0.3 pJ/bit | **≥18.7×** |
| 4 GB at 0.3 | ≥7.5× |
| 4 GB at 0.1 | ≥6.2× |
| 1 GB live at 0.3 | ≥6.1× |

## K4 refined: keep only the live working set in IGZO during Supersaver — PROPOSED
- On Supersaver entry, keep only IGZO banks that hold data not already in ZAM (dirty, or K4/R18-3 snapshot banks), up to ~1 GB (A). Write the rest back to ZAM and let those banks go unrefreshed. ZAM is in self-refresh anyway, so nothing is lost.
- This is missing-tiles r63's conditional rule ("gate empty or clean banks, keep K4/R18-3 banks live"). Both folders now agree, and it is not a new item from me.
- It only concerns Kache banks. ZAM stacks are untouched and never gated.
- **Result:** the K4 line is ≤13 mW at the worst energy, and the retention requirement goes back to **≥6×**. Without this rule, a 12 GB V2 Kache room at 0.3 pJ/bit would push 06E-M to ~19×.
- **Open:** the first-principles energy from missing-tiles r82 will pick a point in the sweep. If it lands ≤0.03 pJ/bit, even a fully live 12 GB costs ≤15 mW and the rule is optional.
