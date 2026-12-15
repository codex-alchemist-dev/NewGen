# The V1 CPU core story: how each of the 5 cores is pitched, and the numbers behind each pitch

Research only, not V2. The quotes are verbatim from the V1 pages (collected in `FRAMING.md`, with line refs in dossiers `cpu/01`–`05`). The backing numbers come from `cpu/06`, `cpu/07`, `cpu/08`, the SKU generator and REAL-WORLD-CHECKS. Each pitch is marked **Backed** (V1's own numbers carry it), **Backed with a reading** (true under a stated reading), or **Extend** (the pitch is thin, and a bigger number or a sharper line would carry it). This file makes no rulings. Extend items are openings for Francis, not fixes.

## The lineup in one line each (V1's own ranks)

| Core | V1 role line | V1's own "best at" | Derived backing |
|---|---|---|---|
| UHP Solar Eclipse | "Intel's fastest-clocking x86 core ever" | clock: 6.0 GHz turbo, V8 "10 GHz. All 8." | ST 1.39× PTL P-core at turbo, 2.31× with V8 |
| DP Sunset Cove | "The IPC workhorse" | "highest IPC in lineup", "widest on-chip", "deepest OOO window" | ST 1.41× PTL P-core; chart IPC 7.78 is #1 |
| SPE Venusmont | "Nine cores fit where one used to stand" | density: "9× Cores Per UHP Area", "288+ Cores" | X9 = 72 SPE × 4 tiles = 288, exact |
| UHE Lunar Eclipse | "Last-generation P-core performance. E-core power consumption." | "≥ PTL P-Core ST", "+68% PPW" | 4.8 GHz; parity at "approximately 4.8W" on its own chart |
| LPE Darkmont | "The always-on heartbeat" | "LOWEST POWER x86 CORE IN PRODUCTION", "0.18W / CORE" | 0.18 vs 0.65 W = −72%, exact |

## 1. UHP Solar Eclipse: speed

- Tagline: "The fastest-clocking x86 core Intel has ever committed to silicon. Designed from the ground up to push frequency ceilings that the laws of physics said were impossible…"
- Badges: "8-Wide Decode Front-End" · "V8 HyperBOOST · Exclusive" · "6.0 GHz Max Turbo (TBM 5.0)" · "4 MB Private L2" · "No SMT — By Design". Stats: "+67% Peak Clock vs PTL" · "10 GHz effective throughput" · "8 UHP cores in V8 sequence".
- Partner badge: "Ford Motor Company Collab". The V8 firing order is the real Coyote order (R14).

| Pitch | Numbers | Status |
|---|---|---|
| Fastest-clocking Intel x86 ever | 6.0 GHz turbo; the real record is the i9-14900KS at 6.2 GHz (R7). V8 10 GHz is +61% over that record. | **Backed** on V8. At plain turbo it's **Extend**: 6.0 sits 0.2 GHz under the real record, so the "ever" line rests on V8. |
| "+67% Peak Clock vs PTL" | Real PTL P-core turbo is 5.1 GHz (R4): 6.0 is +18%, V8 10 GHz is +96%. +67% matches a ~3.6 GHz baseline. | **Extend**. Against the real 5.1 GHz, V8 gives a bigger, cleaner headline (+96%). |
| ST leadership | 1.18 IPC × 6.0/5.1 = 1.39× PTL P-core; with V8 2.31×. | **Backed** with V8. At turbo DP ties it (1.41×, DN-1), so the "speed" story is V8's. |
| L2 / L0 | 4 MB private L2 + 96 KB L0. Real Cougar Cove is 3 MB L2 (R20 source). | **Backed** (+33% L2 over PTL). |

## 2. DP Sunset Cove: IPC and threads

- Tagline: "The IPC workhorse of the Eventide generation. The highest instruction-per-clock throughput of any core in the lineup — and the core that reintroduces Hyper-Threading to Intel's P-core class…"
- Badges: "P-SMT · 2T Per Core · Returns" · "10-Wide Decode — Widest On-Chip" · "720-Entry ROB" · "20 Disjoint Execution Ports". Stats: "+38% IPC Over PTL P-Core / highest IPC in lineup" · "+92% MT Throughput vs PTL".

| Pitch | Numbers | Status |
|---|---|---|
| Highest IPC in lineup | Chart IPC 7.78 (UHP 7.33, UHE 4.18, SPE 3.56, LPE 2.13): #1 (CH-7). | **Backed** |
| Widest / deepest | 10-wide vs UHP 8, UHE 6, SPE 4; ROB 720 vs real Lion Cove 576 (+25%). | **Backed** |
| +92% MT vs PTL | 1.38 IPC × an SMT yield of 1.39 = 1.92. 1.39 is above the usual 1.2–1.3 SMT yield, which is what "disjoint ports" buys. | **Backed with a reading**: disjoint ports giving ~1.4× SMT yield. |
| HT returns | Intel confirmed SMT returns with Coral Rapids (2028) (R22). | **Backed**, and it anticipates the real roadmap. |
| Best ST in the lineup | 1.41× PTL P-core, slightly above UHP at turbo (DN-1). | **Extend**: V1 could claim it outright ("fastest non-burst single thread"). Right now no page says so. |

## 3. SPE Venusmont: density

- Tagline: "Nine cores fit where one used to stand. The Venusmont SPE — Spammable Performance E-Core — is a paradigm shift in x86 density…"
- Badges: "9× Core Density per UHP Area" · "288+ Cores in X500 SKU" · "AVX-512 + VNNI2 Full Width". Stats: "+320% Core Density vs PTL E-Core" · "+280% MT Throughput vs PTL / same thermal envelope". Line: "make -j288 is no longer hypothetical."

| Pitch | Numbers | Status |
|---|---|---|
| 288+ cores | Generator: 72 SPE per Compute Tile × 4 = 288 on X9 (376 cores total). | **Backed** (exact) |
| 9 per UHP area | Cluster = 9 cores; generator places SPE only in multiples of 9 (strengths ledger). | **Backed** |
| +280% MT at same envelope | 3.8× MT from 4.2× density gives per-core 0.90× PTL E-core at 0.90× clock, so IPC ≈ 1.0× a 9-wide Darkmont from a 4-wide core (DN in cpu/07 §1). | **Backed with a reading**: an equal-area, equal-power comparison. |
| Full-width AVX-512 | "sized identically to those in the DP core" | **Extend**: no FLOPS number. A per-tile AVX-512 FP32 peak (288 × 3.6 GHz × lanes) would back "server farm in your chassis" with a figure. |

## 4. UHE Lunar Eclipse: P-core speed at E-core power

- Tagline: "Last-generation P-core performance. E-core power consumption."
- Badges: "+68% PPW vs Panther Lake LP-E" · "≥ PTL P-Core ST Performance" · "4.8 GHz Max Turbo" · "1.2W – 8W TDP Range" · "Compute Tile Optional — LP Island Handles All Typical Work". Stats: "−55% Min Operating Power vs Panther Lake LP-E".

| Pitch | Numbers | Status |
|---|---|---|
| ≥ PTL P-core ST at ~4.8 W | The chart crosses 1.0 "at approximately 4.8W". But the table's "+52% ST vs PTL LP-E" over the chart's LP-E peak of ~0.6× gives 0.91× (H6). | **Extend**: the chart already shows parity. Raising the table line to ≥ +67% would make the two agree. Phone UHE at 5.1 GHz (DN-3) adds 6% clock. |
| +68% PPW | Node PPW +54% (06E vs 14A) × architecture gives +68%, consistent in direction. | **Backed** |
| Compute Tile optional | Core 500 ships on the LP Island alone (UHE 2–4 + LPE 2–5), fanless. | **Backed** by the product line itself |

## 5. LPE Darkmont: the heartbeat

- Tagline: "0.18W per core. The always-on heartbeat of the Eventide APU — handling background tasks, notifications, and ambient intelligence while the rest of the chip sleeps."
- Badges: "0.18W / CORE" · "PTL E-CORE REBIN" · "−80mV UNDERVOLT BIN" · "SUB-µW IDLE / CLUSTER" · "LOWEST POWER x86 CORE IN PRODUCTION". Lines: "entire clusters of Darkmont cores consume less power than a single status LED." · "Darkmont exists to be small, cold, and always ready."

| Pitch | Numbers | Status |
|---|---|---|
| −72% min power vs PTL E-core | 0.18 / 0.65 W = 0.277 → −72%. | **Backed** (exact) |
| Cluster < a status LED | Gated cluster is sub-µW vs a typical indicator LED at tens of mW. Active cluster is 4 × 0.18 = 0.72 W. | **Backed with a reading**: gated / idle. |
| +22% IPC on the same architecture | Credited to the node on the page and to cluster L1 + LP L3 in the comparison table (`05` #1). | **Extend**: one named cause would make it land. The cache story is already in V1. |
| Same class as the PTL E-core | 3.0 GHz vs real PTL E-core 4.0 / LP-E 3.7 (R19): 0.92× PTL E-core ST. | **Extend**: lead with watts (−72%) rather than speed; V1 already does in the badges. |

## Extend opportunities, collected

1. UHP: re-anchor "+67% peak clock" to the real PTL 5.1 GHz. V8 gives +96%, and +61% over the real all-time 6.2 GHz record.
2. DP: claim "fastest sustained single thread in the lineup". V1's own numbers give it (1.41× vs 1.39×).
3. SPE: give AVX-512 a FLOPS figure per tile and per X9.
4. UHE: align the "+52% ST" table line with the chart's parity at ~4.8 W.
5. LPE: name one cause for "+22% IPC on the same architecture" (cluster L1 + LP L3 are already on the page).
