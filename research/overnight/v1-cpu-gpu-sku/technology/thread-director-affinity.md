# Thread Director + AFFINITY™ (V1) — cross-check against CPU, GPU and SKU pages

Sources (main e240fba): `Intel/Eventide/Technology/ThreadDirector/index.html` (verbatim `../verbatim/Tech_ThreadDirector.txt`, lines L###), overview `Intel/Eventide/index.html` (verbatim `../verbatim/Overview.txt`, Thread Director block L495–L583, AFFINITY block L1518–L1626, tile card L367–L368), `Intel/Eventide/assets/tile-catalog.js` (threaddirector entry), `Intel/Eventide/assets/tile-sizes.js` (L162), `scripts/generate-eventide-skus.js` (`affinityMatrix`, `affinityTable`, capCards L457–L466), `scripts/eventide-sku-model.js` (TDP formulas L406–L456), `scripts/eventide-glossary.js`.

Research only. Not V2. Numbers and quotes only; physics judgements are the coordinator's.

## 1. V1 framing (verbatim)

- Eyebrow: "Dedicated Scheduler Silicon · Hardware Thread Director · AFFINITY™" (L004)
- Headline: "Intelligence That / Never Waits." (L005–L006)
- Lede: "The Hardware Thread Director is not a software scheduler. It is dedicated silicon — a purpose-built arbitration engine woven into the FOveros 2.0 photonic fabric, orchestrating Eventide's 5-class heterogeneous architecture at sub-100ns latency. And through AFFINITY™, that same engine gives one physical chip many identities: the exact same silicon that sips 0.5W on a park bench becomes a 2,000W monster in its dock — without ever feeling like a different machine." (L007–L019)
- Pills: "Dedicated Tile · Sub-100ns · 5-Class Scheduling · LPNPU + GNA Co-Pilots · AFFINITY™ 0.5W → 2,000W" (L020–L024)
- Hero stats: "<100ns Decision Latency" · "4,000× AFFINITY Power Envelope" · "5 Core Classes Managed" · "372 CPU Cores Orchestrated" (L025–L032)
- Section titles: "A Scheduler Tick Is An Eternity." · "Five Core Classes. One Unified Intelligence." · "A Sixth Class. MESH/BVH." · "Per-Title Tuning, Now On The GPU." · "Hardware Arbitration Architecture" · "Hardware Scheduling Pipeline" · "Prediction, Not Reaction." · "LPNPU Co-Pilot Mode" · "One Chip. Every Identity." · "Not A Throttle. A Philosophy." · "A Day In The Life · Core™ Xeon® 9 599HKX" · "Hardware vs. Software Scheduling" · "Performance Benefits" · "Core Capabilities" · "Technical Specifications"
- Ranking language: "Eventide is the most segmented x86 design in history — five core classes across two process nodes" (L069); "No OS on Earth can arbitrate that in software at frame speed." (L070)
- Overview framing: "The Hardware Thread Director is not firmware. It is dedicated silicon — a purpose-built scheduling tile that operates independently of all CPU cores" (L498–L501); "A new capability in Eventide: the HW Thread Director now operates in co-pilot mode with the LPNPU." (L506–L507)
- Overview tile card: "Dedicated silicon scheduler tile. Handles 5-class core arbitration, tile sleep/wake, GPU escalation, NPU offload decisions, and thermal budget allocation — all in hardware, at sub-100ns latency." (L368)
- tile-catalog tagline: "Intelligence that never waits." codename "Dedicated Scheduler Silicon", category "Platform".

## 2. Data sheet (TD page L468–L493, verbatim)

| Field | Value |
|---|---|
| Tile Type | Dedicated Scheduler (in-fabric) |
| Process Node | Intel 04A |
| Decision Latency | <100 nanoseconds |
| Core Classes | 5 (UHP/DP/SPE/UHE/LPE) |
| GPU Dispatch Class | MESH/BVH · 2-stage (DP/UHE → SPE/LPE) |
| Per-Title GPU Tuning | XeAPO (via LPNPU co-pilot) |
| Co-Pilots | LPNPU (88 TOPS) + GNA |
| AFFINITY™ Contexts | Battery / Adapter / Dock |
| AFFINITY™ Envelope | 0.5W – 2,000W (SKU-dependent) |
| Interconnect | FOveros 2.0 Photonic |
| Thermal Monitoring | Per-Core Real-Time |
| Power Draw | ~2-3W Typical |

Overview spec strip (L555–L564): "Scheduling latency <100ns hardware" · "Core classes managed 5 (UHP, DP, SPE, UHE, LPE)" · "Process node **Intel 14A-E (scheduler logic)**" · "LPNPU AI assist Yes — predictive dispatch" · "OS dependency None — fully hardware-native".

Physical size (tile-sizes.js L162): `threaddirector: nm2(4400000, 5000000)` = 4.4 × 5.0 mm = 22.0 mm². Same box on every SKU (fixed tile). tile-catalog node: "Intel 04A".

## 3. Latency ladder (TD page L045–L065, verbatim)

| Decision type | Latency | Mechanism |
|---|---|---|
| Packet steering (Killer S1 fabric) | <1 ns | Real-time demux inside the controller fabric |
| Core wake / sleep | 1–10 ns | Direct cache-coherency signal — no OS in the loop |
| Frequency & voltage scale | 10–100 ns | PMIC pre-programmed from predicted load |
| GPU path swap (Druid ↔ 2D Kanvas) | 100–500 ns | Frame-end detection, display tile redirect |
| Full tile power-gate (FOveros 2.0) | <1 µs | Hardware rail cut; dark photonic links leak nothing |
| OS scheduler tick (reference) | ~1,000,000 ns | Software timer interrupt, fairness pass, migration |

Three distinct "how much faster" baselines appear, each internally consistent with its own reference (useful so nobody mixes them again):
- vs scheduler **tick** (1 ms): "1,000–10,000× faster than any scheduler tick" (L042) → 1 ms / 1 µs = 1,000×; 1 ms / 100 ns = 10,000×. ✓
- vs OS **decision/migration** (~10–50 µs, comparison table L385–L387): "500× faster than OS scheduler context switches" (L433) → 50 µs / 100 ns = 500×. ✓
- AFFINITY™ transitions: "sub-millisecond" (L443; overview L1525). This is profile switching, not per-thread dispatch.

## 4. Core classes as the TD page states them vs CPU pages and the X9-599HKX generator row

| Class | TD page (verbatim) | CPU page / overview | X9-599HKX (generator) | Match |
|---|---|---|---|---|
| UHP Solar Eclipse | "32 cores (4×8-core tiles) · 10 GHz HyperBOOST"; "Flagship P-cores on Intel 04A" | 04A, 6.0 GHz max turbo, V8 10 GHz | 32 UHP, turbo 6.0, V8 10 | ✓ |
| DP Sunset Cove | "24 cores · 5.2 GHz max turbo"; "Balanced P-cores with SMT" | 5.2 GHz | 24 DP, 5.2 | ✓ |
| SPE Venusmont | "288+ cores · Intel 04A · 9-core clusters" | overview "Max in X500 288+ cores", "2 MB / 9-SPE cluster" | 288 SPE, 3.6 | ✓ |
| UHE Lunar Eclipse | "16 cores · Intel 06E · Low power" | 06E | 16 UHE, 4.8 | ✓ |
| LPE Darkmont | "16 cores · Intel 06E · Always-on" | 06E LP Island | 16 LPE, 3.0 | ✓ |
| **Total** | **"372 CPU Cores Orchestrated" (L031) and "All 372 cores" (L378)** | — | **32+24+288+16+16 = 376** (matrix: 376 cores / 400 threads) | ✗ (TD-1) |

Overview dispatch map (L536–L550): LATENCY→UHP, THROUGHPUT→DP, PARALLEL→SPE, BALANCED→UHE, BACKGROUND→LPE, AI TASK→HNPU/LPNPU, GRAPHICS→Arc E1080 / Druid. TD page classification (L186–L188): "latency-bound, throughput-bound, or memory-bound — per cache line, per frame, per packet" (three buckets, not the overview's five labels).

## 5. MESH/BVH "sixth class" vs the SKU generator

Verbatim (L103–L140): "MESH/BVH is a dispatch class, not a sixth core … RTU5 performs only ray–AABB and ray–triangle intersection; it never builds trees." Stage 1 "Top-Tree Rebuild / Resort" → "DP · Sunset Cove under Performance / Unleashed AFFINITY. When DP/UHP are power-gated off under Balanced / Efficiency AFFINITY, it falls back to UHE · Lunar Eclipse." Stage 2 "Leaf-Level Bounding-Box Refit" → "idle SPE · Venusmont where present; on tiers without SPE it falls back to idle LPE · Darkmont." "Completed nodes stream into Kache Kore over Foveros 2.0 — zero-copy, sub-8ns" (L134). Claim of uniformity: "MESH/BVH behaves identically whether the die is a Core 500 with no Compute Tile, a Core i500 with a Compute Tile but no SPE, or a full Core Xeon 500" (L135–L137).

Check against `TIER_TABLE`:

| Family | DP | SPE | UHE | LPE | Stage 1 home | Stage 2 home | Works as stated? |
|---|---|---|---|---|---|---|---|
| Core 500 (C3–C9) | 0 | 0 | 2–4 | 2–5 | UHE (fallback) | LPE (fallback) | ✓ |
| **Core i500 (I3–I9)** | 2–8 | 0 | **0** | **0** | DP (Perf/Unleashed); **no UHE fallback exists** | **no SPE and no LPE** | ✗ (TD-2) |
| Core Ultra 500 (U3–U9) | 2–4 | 9–36 | 4 | 4 | DP / UHE | SPE | ✓ |
| Core Xeon 500 (X7, X9) | 12 / 24 | 144 / 288 | 16 | 16 | DP / UHE | SPE | ✓ |
| Atom 500 (A3–A9) | 0 | 0 | 0–3 | 5–6 | UHE; **A3 has uhe:0** | LPE | Stage 1 fallback missing on A3 (TD-3) |
| Atom Ultra 500 (P3–P9) | 0 | 0 | 2–4 | 5–8 | UHE | LPE | ✓ |

Note: Stage 1 says it targets DP when "DP/UHP" are on; on Core i500 the only cores are UHP + DP, so the page's own fallback chain ends with nothing on Balanced/Efficiency. Whether Core i500 should fall back to UHP or DP in those profiles is not written anywhere.

## 6. AFFINITY™ profile names and power bands — three V1 sources disagree

| Profile | TD page (L285–L318) | Overview (L1539–L1623) | SKU sheets / glossary / tile-catalog |
|---|---|---|---|
| Supersaver | Battery, 0.5–5 W | Battery, "Typical TDP 0.5–5W"; "LPE cores only"; "Display 0Hz"; "2DKR Sole display renderer" | Battery, floor = 0.5 W (Core lines) / 0.05 W (Atom, `tdpFloor`) |
| Efficiency | **named "CASUAL" 1–12 W** on battery; "Efficiency set — Still available" on adapter | "EFFICIENCY · Battery · casual daily use", 1–12 W | "Efficiency" (formula; X9-599HKX 5.7 W; Atom 0.3 W) |
| Balanced | Battery "BALANCED (capped)" 15–45 W; Adapter "BALANCED" 15–45 W | 15–45 W; "UHP Boost on-demand only"; "V8 Disabled"; "Arc E1080 1 tile; others sleep" | = tdpBase × tdpMult (X9-599HKX **55 W**) |
| Performance | Adapter, **55–175 W** | **55–95 W**; "V8 HyperBOOST Off on battery; dock unlocks"; "Arc E1080 1–2 tiles; scalable"; "HNPU Full 256 TOPS" | X9-599HKX **176 W** |
| **Performance+** | **Dock, 175–300 W** (L311–L312) | **absent** | **absent** (five profiles only) |
| Unleashed | Dock, "Up to 2,000W", "V8 HyperBOOST Enabled" | "Docked · all cores · all GPUs"; "Arc E1080 All 4 tiles; 20× RTX 5090"; "HNPU + LPNPU Full 344 TOPS"; "Up to 2,000W (X9 · dock)" | unlocked SKUs only, min(2000, formula) |

Envelope checks:
- "4,000× AFFINITY Power Envelope" = 2,000 W / 0.5 W = 4,000. ✓ (On Atom the generator floor is 0.05 W, but Atom has no Unleashed, so the 4,000× is an X9 statement; TD data sheet says "SKU-dependent".)
- Context bands: Battery 0.5–45 W; Adapter 15–175 W; Dock up to 2,000 W (TD L288, L299, L310; overview L1540–L1546 identical).
- X9-599HKX generator Performance = **176 W**, 1 W above the TD page's adapter ceiling of 175 W (TD-6). Note the V2 floorplan memory uses "176 W laptop" as the undocked main number, which is the generator figure.
- Across all 107 generated SKUs, the per-SKU wattages are tier-scaled and so fall outside the overview's "Typical TDP" bands for most SKUs (Balanced outside 15–45 W on 85/107; Performance outside 55–95 W on 97/107; Efficiency outside 1–12 W on 49/107, all of them Atom/Atom Ultra at 0.3 W). The overview bands read as X9-flagship typicals, but the overview doesn't say so. Only the TD data sheet says "SKU-dependent".
- NPU totals: overview Unleashed "Full 344 TOPS" = HNPU 256 + LPNPU 88. SKU X9-599HKX hero badge "352 TOPS AI (NPU)" = 256 + 88 + GNA 8. Different sums, both arithmetically right (TD-8).

## 7. Tile power state matrix — SKU sheets vs overview

`affinityMatrix()` prints the same grid on every SKU:

| Domain | Supersaver | Efficiency | Balanced | Performance | Unleashed |
|---|---|---|---|---|---|
| LP Island (UHE/LPE + Druid + BionzXR + LPNPU) | Active | Active | Active | Active | Active |
| Compute Tile(s) | Parked | Parked | Active | Turbo | Max |
| Elementalist GPU | Parked | Parked | Idle | Active | Max |
| HNPU | Parked | Idle | Active | Active | Max |
| V8 HyperBOOST (CT and unlocked only) | Off | Off | Off | Off | 10 GHz |

Differences vs overview profile cards:
- Overview Balanced: "Arc E1080 1 tile; others sleep". SKU grid: all Elementalist tiles "Idle". Overview Performance: "Arc E1080 1–2 tiles; scalable". SKU grid: "Active" with no tile count (TD-9).
- Overview Efficiency: "Arc Druid Ultra-low standby"; SKU grid shows Druid inside the always-"Active" LP Island row.
- Overview Supersaver: "LPE cores only", "All other tiles Full power-cut". SKU grid Supersaver: LP Island "Active", with copy "UHE/LPE cores idle-parked".
- SKU grid prints the LP Island row as Active on Core i500 SKUs, which have no LP Island (already H9).
- SKU grid prints "10 GHz" V8 on every unlocked SKU with a Compute Tile, including I3/U3 parts with 2–4 UHP cores; Solar Eclipse V8 needs "all 8 UHP cores" (already in skus.md conflict table).

## 8. Battery-context claim vs families

TD L295–L296: "LP Island first. Compute tile dark, E1080 tiles dark, 2D Kanvas owns the display path. Every SKU — including the biggest Xeon 9 — can live here." Core i500 has "No Low Power Island" and no LPNPU (`lpnpu: 0`), and its suffixes include mobile H/HK parts. So on a Core i500 laptop on battery there is no LP Island to be "first", and the LPNPU co-pilot that the TD page says it "was designed from day one to work with" (L241–L242) is absent (TD-4, TD-5).

## 9. Day in the life (X9-599HKX, L356–L379, verbatim numbers)

| Context · profile | Power | Scene | Silicon named |
|---|---|---|---|
| Battery · Supersaver | 0.8 W | Reading on the train | "LPE cores only. Screen at 0Hz between page turns." |
| Battery · Casual | 6 W | Video call + notes | "UHE cores wake, MFX decodes, IPU cleans up the camera feed, Klangkerne owns audio." |
| Adapter · Performance | 120 W | Full workstation build | "DP and SPE fan out across the compile; UHP takes the linker's critical path." |
| Dock · Unleashed | 1,850 W | Overnight path-traced render | "All 372 cores. All four E1080 tiles. V8 HyperBOOST sequencing at 10 GHz." |

120 W sits inside the TD page Performance band (55–175 W) but outside the overview's (55–95 W). 6 W "Casual" equals the overview's Efficiency band.

## 10. Measured-impact claims (L415–L433, verbatim)

"+48% Average PPW Improvement — Across mixed workloads with intelligent core selection" · "97% Performance Retention — Sustained over 2+ minutes under thermal load" · "34% Throttling Reduction — Proactive thermal management vs reactive throttling" · "<100ns Decision Overhead — 500× faster than OS scheduler context switches". No baseline chip is named for the +48% / 34% figures.

## 11. Other cross-references

- XeAPO (L141–L157): extends Intel APO "part of Dynamic Tuning Technology" to GPU dispatch: "Kachelraster bin size, VRS 3.0 aggressiveness, SBP / KPA cache-residency policy, and wavefront occupancy targets … not a separate system, not new hardware." Elementalist page terms (Kachelraster, SBP, KPA) match the GPU dossier.
- Escalation targets differ by page: overview "offloads to HNPU or Arc E1080" (L535); TD page "Arc E1080, Druid, 2D Kanvas, HNPU, or LPNPU" (L454–L455). TD page is a superset, not a conflict.
- V8 sequencing: overview "coordinates the 1-4-6-3-8-5-7-2 offset sequence" (L529) and TD page "Coordinates UHP octets in the Ford Mustang V8 offset firing order" (L450). Real Ford Coyote order is 1-5-4-8-6-3-7-2 (see REAL-WORLD-CHECKS R-item on firing order).
- LPNPU: TD "88 TOPS, <1.4W, always-on" (L242); SKU LPNPU section "sub-1.5W"; Core Ultra SKUs 20–32 TOPS (H10).
- Kache Kore link: TD "sub-8ns" zero-copy to Kache Kore (L134). Overview tile card: Kache Kore "4GB bLLC / L4 cache on Intel 04A"; tile-catalog: "Intel 04A / 06E hybrid interposer" (node wording differs between the two; for the hub/tiles analysis).
- Spelling as written in V1: the TD page writes "FOveros 2.0" everywhere except once at L134 ("over Foveros 2.0"). Canonical product name per V1 Eventide: FOveros 2.0.
- The comparison table gives the OS scheduler a ✓ for "Core Class Awareness" (L388–L390), i.e. V1 concedes OS schedulers know core classes; all other rows are ✓ for HW TD only.

## 12. New inconsistencies found in this pass

| ID | Severity | Item | Source A | Source B |
|---|---|---|---|---|
| TD-1 | High | Total CPU cores on X9-599HKX | TD page "372 CPU Cores Orchestrated", "All 372 cores" | TD page's own class list 32+24+288+16+16 = 376; generator 376 cores / 400 threads |
| TD-2 | High | MESH/BVH on Core i500 | TD: "Core i500 with a Compute Tile but no SPE" behaves identically, Stage 2 falls back to LPE, Stage 1 to UHE | Core i500 has uhe 0, lpe 0 (no LP Island) |
| TD-3 | Low | MESH/BVH Stage 1 fallback on Atom A3 | Stage 1 falls back to UHE | A3 `uhe: 0` |
| TD-4 | High | Thread Director process node | TD page + tile-catalog: "Intel 04A" | Overview spec strip: "Intel 14A-E (scheduler logic)" |
| TD-5 | Medium | LPNPU co-pilot on every SKU | TD: "designed from day one to work with the LPNPU (88 TOPS…)" ; battery context "Every SKU … can live here" | Core i500 `lpnpu: 0`, no LP Island |
| TD-6 | Medium | Adapter ceiling | TD Adapter "15W – 175W envelope", Performance 55–175 W | Generator X9-599HKX Performance 176 W |
| TD-7 | Medium | Performance band | TD page 55–175 W | Overview "Typical TDP 55–95W" |
| TD-8 | Low | NPU total at Unleashed | Overview "Full 344 TOPS" (HNPU+LPNPU) | SKU badge "352 TOPS AI (NPU)" (adds GNA) |
| TD-9 | Medium | GPU tiles per profile | Overview Balanced "1 tile; others sleep", Performance "1–2 tiles" | SKU matrix: all tiles Idle (Balanced) / Active (Performance) |
| TD-10 | Medium | Profile roster | TD page: Supersaver, **Casual**, Balanced (capped), Balanced, Performance, **Performance+ (175–300 W)**, Unleashed | Overview, glossary, tile-catalog, SKU capCard: Supersaver / Efficiency / Balanced / Performance / Unleashed (no Casual, no Performance+) |
| TD-11 | Low | Supersaver active silicon | Overview + TD day-in-life: "LPE cores only" | SKU copy: "UHE/LPE cores idle-parked"; grid LP Island "Active" |
| TD-12 | Low | Profile bands vs per-SKU watts | Overview "Typical TDP" bands with no SKU qualifier | Generator: 85/107 SKUs' Balanced and 97/107 Performance values fall outside them |

## 13. Open questions for Francis (via coordinator)

1. Is the X9 core count 376 (generator, class sum) or 372 (TD page)? If 372, which class loses 4 cores?
2. Thread Director tile node: 04A (TD page, tile-catalog) or 14A-E (overview "scheduler logic")? Could the overview mean only part of the tile is 14A-E?
3. Is "Performance+" (Dock, 175–300 W) a real sixth profile? It appears only on the TD page.
4. Is "Casual" the same profile as "Efficiency" (both 1–12 W), or a battery-only variant?
5. How do MESH/BVH and the LPNPU co-pilot work on Core i500, which has no UHE, LPE, LP Island or LPNPU?
6. Are the overview's "Typical TDP" bands X9-specific (the per-SKU watts mostly fall outside them)?
