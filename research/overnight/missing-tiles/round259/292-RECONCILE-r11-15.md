# Round 259: kept-decision reconciliation, ranks 11-15

Research only. Not V2. Proposed; Francis decides. Read-only grep of origin/v2-docs.

| Rank | Item | Kept decision it touches | Covered by kept (strip) | Remains new | Score |
|---|---|---|---|---|---|
| 11 | G1 dual-frequency GNSS | None (grep GNSS/GPS/Galileo/NTN: zero hits in kept docs) | Nothing | Whole item | unchanged |
| 12 | A2 sensor I/O + batching front-end into GNA | Kept Island Sense Mesh feeds HWTD (on-die telemetry); GNA is V1 (gna.md in the doc tree) | On-die sensors only (Island Sense Mesh is die telemetry, not platform sensors) | Platform sensor front-end (IMU, ALS, skin, hinge, free-fall) with batching into GNA, ISH-style signed firmware (r216) | unchanged |
| 13 | A9 camera privacy engine | None (grep privacy/indicator/shutter: zero hits) | Nothing | Whole item; r217 rule (PSM indicator plane blended last) now sits on the **kept display tile** (Elementalist audit §7b: display engine is its own tile, with direct-scanout overlay planes) | unchanged |
| 14 | D1 content-adaptive refresh governor | Kept display-tile items (Elementalist audit §7b, Dec 15): hardware XeLL frame scheduling + VSync alignment, frame-gen pacing on the display tile, direct-scanout overlay planes | Frame **pacing** and VSync alignment hardware (latency side) | The **power** side: choosing refresh rate per region/plane from 2DKR velocity hints (r220 IIDT 2.0 precedent). It runs on the same display-tile scheduler, so cost falls. | unchanged (cost already 0.5; the kept scheduler confirms it) |
| 15 | TH4 ambient-masked fan control via GNA | Kept cooling: laptop twin-fan fin stacks (floorplan-x9.md); 2 kW = VC-fin dock with fans (canon) | Fans exist; no fan policy is kept | Ambient-masked fan policy; r218 rule: dock fans first | unchanged |

## Result
No re-scores. D1 and A9 now sit cleanly on the kept **display tile** (D1 adds a power policy to the kept XeLL scheduler; A9's indicator plane is one more kept-style overlay plane, blended last). G1 and A9 touch nothing kept. Top 10 unchanged.

Side note for A7 (rank 46, later round): the kept late-warp and direct-input path on the display tile (Elementalist §7b) are A7's consumers.
