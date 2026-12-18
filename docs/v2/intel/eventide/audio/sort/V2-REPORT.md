# SoRT V2 report, rev 3 (Dec 18 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

Status: **every V2 item here is Proposed**, awaiting Francis. Where a choice was open, this report takes the best default, marks it "default (proposed)", and lists it in §12 for the morning. Inherited decisions (nodes, N2, N3, standing rules) are listed as decided, with their source. This is a document of the tile's technology, figures and decisions. It is not a page plan.

Sources inside this folder:
- [v1-framing.md](v1-framing.md): V1 quotes, verbatim.
- [v1-conflicts.md](v1-conflicts.md): 18 conflicts in V1.
- [inherited.md](inherited.md): what SoRT inherits from decisions made elsewhere.
- [round-1-proposals.md](round-1-proposals.md) through [round-9.md](round-9.md): the nine working rounds (round 9 = Atom on LPDDR6X).
- [pipeline-and-power.md](pipeline-and-power.md), [horizon-and-bake.md](horizon-and-bake.md): hardware sections moved in from the Sonoral docs on Dec 18 (Francis: SoRT owns all sound-ray-tracing hardware).
- Rejected: [rev 1](V2-REPORT-rejected-2026-12-18.md), [rev 2](V2-REPORT-rev2-rejected-2026-12-18.md).
- `tools/`: every simulator and its raw output.

---

## 0. What changed in rev 3

**Atom, re-done without ZAM or Kache Kore** ([round-9.md](round-9.md)). V1 family pages (which win over SKU pages): Atom 500 (8–24 GB) and Atom Ultra 500 (12–28 GB) have LPDDR6X only and no Kache Kore; Core i500 has conventional DDR6 and no ZAM; every other family has Kache Kore (Francis's Dec 17 card; canonical sizes in caches/kache-kore/README.md, i500 4–12 GB). Nothing in rev 3 depends on ZAM on any family.

| | Rev 2 (rejected) | **Rev 3 (proposed)** |
|---|---|---|
| Atom node memory | separate 1 MB store | **the die's own 4 MB S5** (every SoRT die is the same die); the 1 MB store and its ~0.10 mm² are dropped |
| Atom traversal | whole scene | **A1 Neighbourhood-Bounded Traversal**: the same 15-zone resident set as every tier; rays leaving it hand off to the Horizon Tail portal |
| LPDDR6X energy basis | 4 pJ/bit | **5 pJ/bit**, bracketed 3.75 (MemExplorer LPDDR6) to 10 (PIM-AI, phone LPDDR5X with both interfaces); both papers re-read |
| Atom, worst of five scenes | ~60× | **~135×** at 5 pJ/bit (155× at 3.75, 89× at 10) |
| Atom whole-die power, V1 reference scene | 10.9 mW (Sonoral model priced the misses as ZAM) | **~4.2 mW** with A3 ray state, A6 probes and A7 (3.9–5.0); Kache tiers ~3.8 mW |
| Atom paths per block | ~370k per die (energy cap) | **~660k per die** (lane cap); ~1.3 M per package at the SKU generator's 2 dies |
| LPDDR6X latency | not addressed | **A3**: 4 rays in flight per lane keep ≥99% utilisation at 200 ns with bursts (round 11; 2 rays drop to 85–94%) |

**Hardware moved in from the Sonoral docs.** Pipeline spec, stage budgets, tier tables, per-tier power, dispatch, X9 merge, the itemised reference-scene power, Horizon Tail hardware and the T7/T8 bake timings now live in this folder ([pipeline-and-power.md](pipeline-and-power.md), [horizon-and-bake.md](horizon-and-bake.md), `tools/pipeline_model.py`, `tools/bake/`). The Sonoral files cite them.

## 1. V1 text

V1 quotes are in [v1-framing.md](v1-framing.md). Headlines and taglines for the V2 page are Francis's to set; this report gives figures only.

## 2. Decided inputs (not proposed here)

- **Node.** SoRT on Intel 04A, as in V1. Nodes are locked.
- **N2** (Francis, Dec 16): on X9, four SoRT dies as two 2-high stacks on the 18 mm² Klangkerne base.
- **N3** (Francis, Dec 16): the SoRT–Klangkerne bond is plain copper Foveros. FOveros 2.0 is the photonic fabric only.
- **Standing rules:**
  - HWTD gates everything ("envelope gated" is never used), and HWTD schedules every unit independently (V1 behaviour).
  - Scalability through cores.
  - Security: zero-cost items only.
  - Reliability: 30-year life with no performance or area cost.
  - Temperature: Tj ≤ 105 °C, working across an external −55 to 125 °C.
  - Follow V1, and read V1 first.
- **Francis's card (Dec 17), "Go to ~85×":** R4 (S4 cores + S5 cache + sorting) and the Atom 1 MB node store are favoured. Still proposed. Rev 3 replaces the 1 MB store with the die's own S5 (round 9).

## 3. V1 conflicts and how V2 resolves them (detail in v1-conflicts.md)

| # | V1 conflict | V2 resolution (proposed) |
|---|---|---|
| 1–2 | One 7.2 mm² die vs ×1 / ×2 / ×4 "clusters" by tier; N2's "four dies" came from reading clusters as dies | **One cluster = one die** on every tier: Core 500 = 1 die; Atom, Atom Ultra, Core i500, Core Ultra = 2 dies; Xeon 500 / X9 = 4 dies (N2's stacks). These counts come from the SKU generator only; no family page gives one, so they are Francis's to confirm. V1's "7.2 mm² die" stays true everywhere |
| 3 | "412 mW Peak combined" fits one cluster only | Joint table with Klangkerne (§8): per die 346 mW; tiers 412 / 758 / 1,450 mW |
| 4 | "~118 mW" printed on every SKU | Per-tier figures replace it (§8) |
| 5 | V1 writes "64 × 8 bands × 16-bit = 8 KB" (the product is 1 KB) | **8 KB, as V1 states (Francis, Dec 18)**; V2 fills it: 128 materials × 16 bands × 32 bits (α, τ, scattering) ([round-10-lut.md](round-10-lut.md)) |
| 6 | Two pJ-per-step denominators (2,187 vs 86) | Reconciled: V1 is memory-bound. V2's energy model is in round-2 §1–2 |
| 9 | Phones get ×2 clusters | Default (proposed): keep V1's ×2 for Atom tiers |
| 10 | Atom has no Kache Kore, yet the BLAS "lives in bLLC". V1's own design gives ~0.8× there | BLAS in LPDDR6X; the die's own S5 holds the neighbourhood (A1). Atom ~135× worst of five at 5 pJ/bit (rev 3) |
| 15 | "World's first" | Holds (the Hot Chips 29 work was a research poster) |
| 18 | "Same BVH the GPU uses" vs the separate .ablx proxy | Both true: same TLAS, separate acoustic BLAS (V1's own detail) |
| Design Debt 02 | "Fully dynamic geometry … inherits stale acoustic proxies until the next bake" | Measured as a 39 dB error. Fixed by R2 portal toggles (§6.4) |

## 4. Architecture (proposed)

### 4.1 Die organisation

| Block | V1 | V2 |
|---|---|---|
| Traversal | One Traversal Engine, "96M ray-steps/s @ 210 mW peak" | **S4: 36 sound-core lanes**, each a V1 pipeline in miniature: box testers, a triangle tester, a ray stack, a DU/BDU slice and an IRA slice. They run near the 04A floor (0.25–0.30 V), at ~0.26 G steps/s each, ~9.4 G steps/s per die |
| Node memory | none on die ("SoRT owns almost no memory") | **S5: 4 MB treelet cache** per die (the listener's neighbourhood) + **64 KB L0 per lane** (T6) |
| Atom node memory | none (BLAS "in bLLC", which Atom lacks) | **S5 itself** (same die on every tier), in front of LPDDR6X; no separate store (rev 3) |
| Diffraction (DU), Binaural Divergence (BDU), IR Assembler (IRA) | V1 blocks | Kept, sliced per lane. IRA gains the **scoped dirty flag** (R4) |
| Seven fixed resolvers, Material LUT | V1 | Kept. LUT is **8 KB** (Francis): 128 entries × 16 half-octave bands × (α 12 b, τ 12 b, scattering 8 b); 9 copies per die (~0.011 mm²). Entries also carry **portal** materials (Horizon Tail, R1, R2), **8 τ levels** (D2) and **foliage volume σ** (T8) |
| Source handling | 64 / 128 / 256 sources by tier | **S6 Source Cluster Unit**: 1,024 sources → ~256 voices |
| Ray order | path at a time | **T1** Morton + 64 direction-bin sort, **T2** wavefront per bounce. HWTD picks wavefront or path-at-a-time per tier |

### 4.2 Area (estimate; 04A bitcell 0.0075 µm², ~1,400 MTr/mm²)

| Item | Area |
|---|---|
| S5 4 MB + 36 × 64 KB L0 (6.3 MB SRAM, small-array periphery ×2–2.5) | ~0.8–0.95 mm² |
| 8 KB Material LUT × 9 copies | ~0.011 mm² |
| A3 ray state, 4 rays per lane (6.9 KB) | ~0.004 mm² |
| A7 zone lists (4.6 KB) and zone score table (1 KB) | ~0.0035 mm² |
| 36 lanes of logic | ~0.06–0.5 mm² |
| **Total added on the 7.2 mm² die** | **~0.9–1.4 mm² (12–20%)** |

Default (proposed): the die stays 7.2 mm², as in V1. **Flag:** V1 publishes no block areas, so the fit inside 7.2 mm² is an estimate. 04A's 85× logic density makes V1's fixed-function blocks small.

### 4.3 How the energy model works

Pricing:
- Node fetch: L0 0.02, S5 0.05, bLLC 0.4 pJ per bit; Atom LPDDR6X **5 pJ per bit** (rev 3 basis; bracket 3.75–10; rounds 2–8 used 4).
- Logic: 6 pJ per node visit.
- Nodes: 80 B compressed BVH8 (rounds 3–7), or 48 B T9 treelet nodes with a 2.5 pJ reduced-precision box test (round 8). Leaves: 40 B compressed blocks.

Hit rates are not assumed. They come from cache simulation of real traversal (`tools/locality/trace3.c`, clock-replacement caches, 198,000 paths per block). The V1 reference is 210 mW for 6,144 paths per 2.67 ms block, which is **91.1 nJ per path**.

## 5. Figures

### 5.1 Efficiency against V1 per die (config I: T1 + T2 + T3 + 64 KB L0, with T7, plus T8 where foliage is present)

| Scene | Content | Kache tiers, rounds 4–7 | **with T9 (round 8)** | Atom, rounds 4–7 (rejected basis) | Atom with T9 (rejected basis) | **Atom rev 3: A1, S5, 5 pJ/bit** |
|---|---|---|---|---|---|---|
| 192 rooms | box rooms, doorways, furniture; 2.2 M triangles | 143× | **251×** | 65× | 121× | **235×** |
| Vaulted museum | barrel vaults, columns, arched doors | 125× | **231×** | 46× | 87× | **152×** |
| Urban streets | 10 × 10 blocks, open sky, 4.1 M triangles | 126× | **213×** | 36× | 63× | **135×** |
| Office clutter | 240 desks, chairs with legs, partitions, plants | 161× | **273×** | 71× | 134× | **260×** |
| Forest, foliage as volumes (T8) | 560 trees, 1,200 bushes | 120× | **195×** | 32× | 60× | **200×** |
| Forest, leaf cards (no T8) | same forest as 1.9 M leaf triangles | 80× | 139× | 11× | 20× | not run |

**Figures (Francis sets the headline wording): ~195× V1 energy efficiency per die, worst of five scenes; ~160× worst at any source count** (164× at 256 voices, forest). Atom (rev 3, A1, 5 pJ/bit): **~135× worst of five**. The two Atom columns above are the rejected rev 2 basis (1 MB store, 4 pJ/bit, whole scene); rev 3 per-scene Atom figures are in round-9.md. Every measured case, including 1,024 unclustered sources and leaf cards without T8, is ≥139×. If T9's box tester saves nothing, the worst of five is 155× / 55×. Without T9: 121× / 32× (and 103× at 256 voices). Without T7 (SAH) the worst scene was 59×.

**Crowds only** (1,024 walking people, refit every block): 186–195× with T9 (105–109× without); Atom 58–106×.

Measured hit rates: L0 93–97% on four scenes, 90.5% in the T8 forest. bLLC carries 0.1–1.7% of fetches.

### 5.2 Throughput

At full rate a die runs 36 lanes × 0.26 G = ~9.4 G steps/s at ~30 node visits per path. That is **~300 M paths/s, ~800,000 paths per block, about 130× V1's 6,144**. With T9, V1's 210 mW traversal share would feed ~1.2 M paths per block, so **48 lanes (~1.07 M paths per block, +~0.14–0.29 mm²) become worth it** (round 8 §3). Lane count does not change efficiency (measured within 1% at 32/40/48).

**Atom default (proposed, rev 3):** capped by lanes, not energy: ~660,000 paths per block per die (37.8 visits per path, worst scene), below the 829,000 energy cap at 5 pJ/bit. ~1.3 M per package (SKU-generator die count).

### 5.3 What the efficiency buys (HWTD chooses per title)

| Use | Traversal power per die |
|---|---|
| V1's own budget (6,144 paths, 3 bounces), Kache tiers | **~1.1 mW** (210 / 195; 1.7 mW without T9) |
| Same, Atom (rev 3, A1, 5 pJ/bit) | **~1.6 mW** (1.35–2.37 across the bracket) |
| V1 budget + S6 (256 voices) + S7 (2,048 late paths of 32 bounces), rooms scene | ~7.3 mW |
| All 36 lanes, full rate | ~190–210 mW (V1's TE share) |

### 5.4 Non-traversal blocks (estimate, flagged)

V1 spends 136 mW on DU, BDU and IRA for 6,144 paths per block, about 59 nJ per path, the same memory-bound profile as V1's TE. V2's lane slices run near the floor:
- IRA accumulation: ~20–60 pJ per surviving path (16 band adds with the 8 KB LUT, round 10, plus a tap-buffer read-modify-write; 10–30 pJ at 8 bands).
- UTD: ~200 pJ per edge evaluation (8 bands).

At 130× V1's paths, that is ~12 mW of IRA (16 bands with the 8 KB LUT, round 10; ~8 mW at 8 bands) plus ~58 mW of DU (at V1's 2.4 M edge evaluations/s × 121). **Inside V1's 136 mW.** Not synthesized.

## 6. Proposals (each with V1 check, precedent, cost, what must come true; full text in the round files)

### 6.1 Core (rounds 1–3)

| ID | Proposal | V1 check | Cost | Status |
|---|---|---|---|---|
| S1 | Deadline clocking: HWTD sets each lane's V/f per block so the IR lands just before 2.67 ms | Keeps "never late" | none | proposed |
| S2 | HWTD gates every lane; no caller means nothing wakes | V1's power-by-absence result kept | none | proposed |
| S3 | Transmission through walls, per band | new material column | LUT width | proposed |
| S4 | 36 sound-core lanes | keeps "no shader cores": every lane is fixed function | ~0.06–0.5 mm² | proposed (favoured, R4) |
| S5 | 4 MB treelet cache | changes "One cache. One exception." | ~0.6–0.7 mm² | proposed (favoured) |
| T1, T2 | Morton + direction sort; wavefront per bounce | new | sort logic | proposed |
| T3 | Bounce LOD: bounce ≥ 2 on a 4× coarser proxy; V1's 250:1 kept for direct and first-order | BDU "forks direct + first-order only" | +25% BLAS memory | proposed |
| T6 | 64 KB L0 per lane | — | in the area above | proposed |
| — | ~~Atom 1 MB node store~~ replaced in rev 3 by the die's own S5 (A1, A2) | fixes v1-conflicts #10 | saves ~0.10 mm² | superseded |

### 6.2 Scale and accuracy (rounds 4–6)

| ID | Proposal | Figure | Status |
|---|---|---|---|
| T7 | SAH-built acoustic BLAS (bake time, refits on SBP) | worst scene 59× → 125×; trees +8–22% | proposed |
| — | LOD skin: lift the origin by the proxy's Hausdorff bound (0.12 m) when switching LOD | fixes a 22% path leak; T3 within one ISO 3382 JND (T30 +1.4%, EDT +3.3%, C50 +0.06 dB) | proposed |
| T8 | Foliage as scattering volumes: σ = n·A/2/V (no bake needed; optional bake fit × 1.15); rays are still traced through the volume; ISO 9613 already in V1's ROM | forest 80× → 121× (Atom 11× → 32×); within the spread between equally dense forests; C50 within 0.2–0.4 dB | proposed |
| S6 | Source Cluster Unit: 1,024 sources → ~256 voices at 5° / 2 dB, deterministic | measured cost +18–34% ray energy | proposed |
| S7 | Geometric late reverb: 32-bounce paths, per-band decay to Klangkerne's FDN | ~7–8 nJ per path; L0 85–94% at 32 bounces | proposed |
| — | Horizon Tail portals (with Sonoral): reserved LUT entry + 64-bit zone mask + 36 B accumulator | +1% node visits under SAH; ~12–17 pJ per ended path | proposed |
| **T9** | **Compressed treelet nodes (round 8): 48 B 8-wide nodes, 6-bit child planes, reduced-precision box testers** | worst of five 120× → **195×** (Atom 32× → **60×**); no added area | **proposed (default)** |
| L48 | 48 lanes instead of 36, only with T9 | +33% paths per block; +~0.14–0.29 mm² | proposed (option) |

### 6.3 API and scheduling (round 1, after V1 fixes)

| ID | Proposal | V1 check | Status |
|---|---|---|---|
| S8 | Opt-in 64-sample blocks (1.33 ms) via listener.h; traversal fits in ≤1.05 ms | 2.67 ms stays the default | proposed |
| S9 | Runtime proxy re-decimation as a Symbiotic BVH Pipeline job | RT silicon "never builds trees" | proposed |
| S10 | Multi-listener and hearing queries, traced inside the block | no second scheduling domain | proposed |
| K4 | Changed-tap-range flag per block (for Klangkerne) | handoff format unchanged | proposed |
| K8 | Room Fit candidate tracing, only when no AcoustX title holds SoRT | "never arbitrates" | proposed |

### 6.4 Dynamic scenes (round 7)

V1 already provides the two-level TLAS over instanced BLAS, transform refit, and the SBP's two stages. Round 7 measured them:
- Movers cost 14–17% of gain (384 doors: 118×; 1,024 walkers: 105–108×).
- Leaf refit takes ≤0.56 ms per block for 12k mover triangles, inside V1's 0.8 ms "TLAS refit visibility" slot.
- A refit-only crowd tree decays: 105× → 68× at 10 s → 26× at 60 s. **Default cadence (proposed):** top-tree rebuild every ~0.25 s.

| ID | Proposal | Figure | Status |
|---|---|---|---|
| R1 | Doors as portal toggles, τ = angle/90° per block (bake-fitted table per door shape) | within 0.3–0.9 dB of door geometry; rooms 118× → ~141×; zero refits | proposed |
| R2 | Destruction as pre-cut portal toggles + T8 debris volume | 0.1 dB of truth, next block; V1 stale proxy is 39 dB off | proposed |
| R3 | Motion quantum: refit a mover after 1 cm of movement | 3× fewer refits, no gain change | proposed |
| R4 | Scoped IRA dirty flag: flush only taps from paths that hit a mover | keeps 71–97.5% of the 8-block history | proposed |
| D1 | Carve boxes (round 8): 8 registers bridge arbitrary destruction in the same block; S9 rebuilds the chunk a few blocks later | ~+1 to +3 dB while bridged (estimate) vs V1's −39 dB until the next bake | proposed |
| D2 | Openings (round 8): open/closed by material-index write, no per-zone limit; 8 shared τ levels in the LUT for any number of swinging doors | ±0.8 dB quantization; toggle-to-ear ≤5.7 ms (no refit needed) | proposed |

Refit cost (round 7–8): ≤0.56 ms per block for 12k mover triangles on one SBP core, ~2 µJ (~0.8 mW every block; ~0.26 mW with R3).

### 6.5 Atom (rev 3, round 9)

| ID | Proposal | Figure | Status |
|---|---|---|---|
| A6 | Probe paths: 1 in 64 listener rays ignores the bound; SoRT sets the Horizon Tail gain and onset from them, averaged over 32 blocks (85 ms) (rounds 12–13) | with A7: **25 / 25 listener positions inside ISO 3382 JND at N = 15** (worst T30 2.9%, EDT 0.1%, C80 0.01 dB); +0.8% energy | proposed |
| A7 | Probe-driven resident set: the 15 zones whose probes deliver the most listener energy before 80 ms (round 13) | fixes both early-energy misses; +0–3% energy (+1% on Atom's worst scene); ~0.0035 mm² | proposed |
| A1 | **Neighbourhood-Bounded Traversal**: child boxes outside the resident zone set are never opened; a ray leaving the set ends at the Horizon Tail portal. Same 15-zone set on every tier; N = 4 only where the bake's far energy is under ~3% (round 11) | Atom worst of five 68× → **135×** (N = 4: 243×) at 5 pJ/bit; with A6 + A7, 25 / 25 listener positions inside ISO 3382 JND at N = 15 (round 13); LPDDR6X share 0.06–0.59% of fetches | proposed (default on Atom) |
| A2 | S5 is Atom's store (no separate 1 MB store) | 4 MB beats 1 MB at every energy (round 9 §3) | proposed |
| A3 | 4 rays in flight per lane (rev 3.2; was 2) | ≥99% lane utilisation at 200 ns loaded latency with bursts; ~6.9 KB per die, ~0.004 mm², ~0.02–0.08 mW leakage (now in the totals, round 12) | proposed |
| A5 | Fit-to-S5 resident set: size the neighbourhood in bytes, not zones; a power option only where A6 shows far energy under ~3% | 0 mm², ≤4 B per zone, ~0 bake time; worst at 5× scale ~105× (museum, N = 15) at 5 pJ/bit | proposed |
| C1/C2 | Zone-banked custom material slots; bake-time folding past 32 per neighbourhood | ~0.1 µJ per zone crossing | proposed |
| A4 | Zone refill prefetch from X25 hints and listener velocity | ~5 µJ per crossing at 5 pJ/bit; 50–100 µW at 10 crossings/s | proposed |

### 6.6 Parked (shift the tile's point; Francis's rule)

S11 on-die wave solver; S12 room capture (superseded by Klangkerne Room Fit); S13 radio ray tracing for Killer S1.

## 7. Tiers (default, proposed)

| Tier | Dies (SKU generator) | Paths per block at full rate | V1 paths per block | Memory (family page) and Kache Kore |
|---|---|---|---|---|
| Core 500 | 1 | ~800,000 | 6,144 | ZAM on-package; Kache Kore |
| Core i500, Core Ultra | 2 | ~1.6 M | 12,288 | i500: conventional DDR6, no ZAM, Kache 4–12 GB; Ultra: ZAM + optional DDR6, Kache |
| Atom 500, Atom Ultra 500 | 2 | ~1.3 M (lane-capped, A1) | 12,288 | LPDDR6X only, 8–24 / 12–28 GB; no Kache Kore, no ZAM; S5 in front of LPDDR6X |
| Xeon 500 / X9 | 4 (two 2-high stacks, N2) | ~3.2 M | 24,576 | ZAM + DDR6; Kache Kore 12–16 GB |

Every die carries the same 36 lanes and the same features. Only quantity scales, so V1's determinism rule holds. HWTD wakes as many lanes as the title and the memory can feed.

## 8. Power (joint with Klangkerne, agreed via coordinator)

| Tier | Klangkerne base (full RT) | SoRT dies × 346 mW | Peak combined | Idle |
|---|---|---|---|---|
| Core 500 | 66 mW | 1 × 346 | **412 mW (= V1)** | ≤1.8 mW |
| A / P / I / U | 66 mW | 2 × 346 | 758 mW | ≤1.8 mW + second-die leakage |
| Xeon / X9 | 66 mW | 4 × 346 | 1,450 mW | ≤1.8 mW + three dies' leakage |

Headphone drive (up to 200 mW at 32 Ω) is stated separately. **Typical game (default HWTD policy, proposed): V1-quality acoustics + S6 + S7 at ~7 mW traversal per die.** Peaks are reached only when a title asks for maximum rays.

## 9. Reliability, security, temperature (zero-cost items only, per standing rules)

- **Soft errors.** S5 and L0 hold only clean copies of bLLC or DRAM data. Parity on read plus a refetch on mismatch corrects any upset at no runtime cost, so they need no ECC. Upsets feed HWTD's upset counters (04A rule). DICE latches only at HWTD, regulator and PLL control, as decided for 04A.
- **30-year life.** No derating and no spare lanes. Lanes near the 0.25–0.30 V floor sit on the 04A Vmin Ladder, and ageing monitors feed HWTD (04A rule).
- **Temperature.** Tj ≤ 105 °C via HWTD. The die peak is ~346 mW over 7.2 mm² (~0.05 W/mm²), so self-heating is negligible. **Flag:** at −55 °C ambient, near-threshold lanes are slower. S1's deadline clocking absorbs this with the Vmin Ladder steps, which costs nothing.
- **Security.** SoRT holds scene geometry and source positions, not user data. Zero-cost items: lane power state and S5 occupancy go to HWTD telemetry, and the per-island regulators mask power signatures (04A decision). No costed item is proposed.

## 10. Cross-thread interfaces

| Thread | Interface | State |
|---|---|---|
| Klangkerne V2 | joint power table; K4 changed-tap flag; K8 Room Fit; S7 decay envelopes to the FDN; S8 64-sample partitions | agreed or proposed |
| Sonoral / AcoustX V2 | figures in FIGURES.md; Horizon Tail portals (round 6); R1 and R2 portal toggles reuse the same LUT entries | sent |
| Elementalist / SBP | T7 SAH builds, S9 re-decimation and the round-7 rebuild cadence run on the Symbiotic BVH Pipeline | proposed |
| Kache Kore | S5 is a second local cache ("One cache. One exception.") | Francis's call |
| HWTD | S1, S2, lane gating, per-tier trace-order mode, telemetry | proposed |

## 11. Precedent (selected; full lists in each round)

- Ylitie, Karras & Laine, compressed wide BVH (HPG 2017)
- Keely, reduced-precision hardware ray tracing (HPG 2014)
- Aila & Karras, treelets (HPG 2010)
- Garanzha & Loop, ray sorting (2010)
- Laine, Karras, Aila, wavefront path tracing (HPG 2013)
- Schissler, Mehra, Manocha, high-order diffraction and diffuse reflections (SIGGRAPH 2014)
- Schissler & Manocha, many-source propagation (TOG 2016)
- Tsingos et al., perceptual audio rendering (SIGGRAPH 2004)
- MacDonald & Booth (1990) and Wald (2007), SAH builds
- ISO 3382-1, room-acoustic parameters and JNDs
- ISO 9613-2 Annex A, foliage attenuation
- Cauchy's mean-projection formula, for the debris volume σ
- Zou et al.'s 92.3% stacked-voltage delivery is a Druid item, not used here

## 12. Morning list for Francis (none blocks work; defaults taken)

1. **S5, the second local cache:** default yes (his "Go to ~85×").
2. **T4, all-coarse proxy (changes V1's 250:1):** default **no**. T3 already gives 121×, and T4 adds ~8% but blurs early reflections.
3. **Strict T3:** default config I's T3. Strict is a listener.h opt-in that costs 13–16% of gain.
4. **Atom tier ×2 or ×1:** default V1's ×2.
10. **Material LUT layout:** Francis chose 8 KB; default layout 128 materials × 16 bands × (α, τ, scattering), 32 title-custom slots (round 10).
9. **Atom memory (rev 3.2):** default A1 with the die's own S5 and N = 15 (~135× at 5 pJ/bit, measured LPDDR5X; ~155× expected LPDDR6X; 89× floor), 25 / 25 listener positions inside JND with A6 + A7 (Atom worst ~133× after their cost); worst at 5× scale ~105×; A5 sizes the resident set to fit S5 as a power option; N = 4 only where A6 measures far energy under ~3%; A3 at 4 rays per lane; custom materials zone-banked past 32 (rounds 11–12).
5. **Headline figures** (the wording is Francis's): ~195× V1 per die, worst of five scenes; ~160× at any source count (with T9; 231–273× best). Atom ~135×.
7. **T9 compressed treelet nodes:** default yes (new .ablx node format; no V1 rule changes).
8. **Lanes:** default 36; 48 if T9 is taken.
6. **Die area:** default stays 7.2 mm². Additions are estimated at 12–20% of it.

## 13. Limits (flagged once)

- Scenes are synthetic, and the caches are clock-replacement models.
- Atom's LPDDR6X is priced at 5 pJ/bit (bracket 3.75–10); with A1 Atom stays ≥89× across the bracket. Both energy papers were re-read Dec 18 (round-9 §2); MemExplorer's figure is end-to-end, PIM-AI's 10 doubles for both interfaces and cites no source.
- The per-bit energies, the 6 pJ logic figure and T9's 2.5 pJ reduced-precision box test are estimates.
- Lanes are not synthesized.
- Accuracy checks are geometric acoustics against geometric acoustics, not a wave reference or a listening test.
- Dynamic-scene build times come from an unoptimized simulator builder.

Each figure's script and raw output are in `tools/` (index in README.md).
