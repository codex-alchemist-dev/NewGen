# Round 126: PW1 assumption audit (dual-EPR input aggregation across the TB6 ports)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: PW1 (round11/20 line 46): sum two USB PD EPR inputs (2 x 240 W) on laptop SKUs so full Performance and fast charging run together; AVS input tracks the battery for bypass (PW4).
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- Technology/ThreadDirector: "Tethered ON ADAPTER 15W – 175W envelope · BALANCED 15 – 45W · PERFORMANCE 55 – 175W". G (verbatim).
- Hub: "Up to 4x TB6 / USB4 Gen 5 ports"; TB6 160 Gbps sym, 240 Gbps boost. **No power-input wattage or standard on any TB6/USB-C line.** G.
- SKU/U7-576HK: Unleashed "requires external PSU + cooler, auto-disabled on battery"; "Dock power delivery only ... power-delivery dock required" for the top modes. G.
- Consequence: V1 names neither USB PD nor EPR (also r125). The dock stays the only 2 kW path; PW1 only covers the 15-175 W "ON ADAPTER" envelope. Not a re-proposal. G.

## 2. Arithmetic re-checked
- X9 Performance: 176 W package / 0.90 VR + ~25 W platform (A) = **220.6 W**. G (arithmetic) on A.
- One 240 W EPR input leaves **19.4 W** for charging; 70 Wh / 19.4 W = **3.6 h** (CC-equivalent). Matches round 11 (r46 fix). G.
- 1C charging needs ~70 W, so **~291 W** total: more than one EPR port (240 W max), less than two. G.

## 3. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| EPR = 28/36/48 V fixed at 5 A, up to 240 W; AVS 15-48 V in 100 mV steps; EPR cables must be marked, cap rating 30 -> 63 V | G | Plugable EPR explainer |
| Laptops with two USB-C charging ports use them to charge "from either side", implying one at a time | G (wording) / A (inference) | BGR |
| Framework 16 (240 W EPR laptop): community answer says only one charger works at a time; no official reply | G (thread) / A (claim) | Framework community |
| Multi-input sink silicon (buck-boost chargers, PD controllers) exists from TI | A (titles only: BQ25756, TPS26750) | TI SSZTD49 |

**No shipping laptop found that aggregates two USB-C PD inputs.** That is the gap and also the risk: it is novel at system level.

## 4. Trade-offs (up front)
- The simple alternative needs no new hardware: while charging, cap X9 Performance near ~150 W package so ~70 W goes to the pack (1C). Costs ~15 % sustained Performance on the charger. A.
- Aggregation needs two independent PD sinks plus current sharing / ideal-diode OR-ing on the system rail; two cables and two 240 W bricks is a user burden. A.
- EPR at 48 V into a thin laptop needs 63 V-rated input parts (per the cable rule). G/A.
- Applies only to Core Ultra HX / X9-class laptops; phones and low-power SKUs never need it. G.

## 5. Ranking
Confidence **0.9 -> 0.8**: no shipping precedent for aggregation (the 0.9 assumed one). Value **1.12 -> 1.00**, rank 34 -> 38. rank_all.py and rank_all.out updated (reason comment on the line).

## 6. What would have to come true
1. Francis names an input standard for "ON ADAPTER" (V1 names none). Open.
2. A dual-sink power path with safe current sharing fits laptop Z-height. A.
3. Users accept two cables for 1C charging at full Performance, or the cap-while-charging route is preferred. Francis's call.

> **Update (round 187):** Still no shipping aggregation precedent (Notebookcheck Jun 2026: 240 W chargers "rare and expensive"). Proposed re-framing: aggregation as a feature of V1's required "power-delivery dock" (two TB6 feeds from one dock), with the cap-while-charging route on a single brick. No re-rank. See round187/196-PW1-SECOND-PASS.md.
