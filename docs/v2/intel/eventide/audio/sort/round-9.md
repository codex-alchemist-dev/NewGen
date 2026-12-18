# SoRT V2 round 9 (rev 3): Atom without ZAM or Kache Kore

**Status: Proposed. Francis decides.** Written Dec 18 2026 after Francis rejected the V2 pitches that assumed Atom uses ZAM. Raw data: [`tools/atom/`](tools/atom/). Tracer: [`tools/locality/trace4.c`](tools/locality/trace4.c) (trace3 plus two switches, below).

## 1. Memory per family (V1 family pages; Francis, Dec 18: where SKU pages conflict, the family page wins)

| Family | Main memory (family page) | Kache Kore (family page) | Where the acoustic BLAS lives |
|---|---|---|---|
| Xeon 500 / X9 | ZAM + DDR6 | **yes** ("Built from … Kache Kore") | bLLC, S5 in front |
| Core Ultra 500 | ZAM + optional DDR6 | not stated | bLLC if present, else ZAM; S5 in front |
| Core 500 | ZAM, on-package | not stated | bLLC if present, else ZAM; S5 in front |
| Core i500 | conventional DDR6, **no ZAM** | not stated | bLLC if present, else DDR6; S5 in front |
| **Atom 500** | **LPDDR6X, 8–24 GB** (hub family card); no ZAM, no DDR6 | **none** (stated) | LPDDR6X, S5 in front |
| **Atom Ultra 500** | **LPDDR6X, 12–28 GB** (hub card; "higher capacity than Atom 500") | **none** (stated) | LPDDR6X, S5 in front |

The hub calls Kache Kore "a central cache for all tiles" that masks ZAM latency, and the SKU pages give it to i500 (1–4 GB), but no family page except Xeon names it. Rev 3 therefore no longer assumes Kache on Core 500, Core Ultra or i500: §5b prices those tiers without it. Nothing in rev 3 depends on ZAM on any family.

**SoRT dies per package** (1 on Core 500, 2 on Atom, Atom Ultra, i500 and Ultra, 4 on Xeon) come only from the SKU generator. No family page gives a count. Every figure below is per die; package totals are marked as SKU-generator counts for Francis to confirm.

## 2. Energy per LPDDR6X bit: which basis

Both sources re-read Dec 18 (rev 3.1):
- **MemExplorer** ([arXiv 2604.16007](https://arxiv.org/pdf/2604.16007), Table 1): LPDDR5X, 1 package, **~5 pJ/bit read** (marked as experiment data), ~6.5 write, **~50 ns** I/O latency; LPDDR6 ~3.75 read (computed: "20% to 30% more energy efficient than LPDDR5X"). Its Figure 5 defines e_read as the "end-to-end energy consumed when retrieving data from the memory cells and transferring it to the" compute die. So it is end-to-end, not array-only, though the paper does not split controller and PHY. The same paper cites an NVIDIA slide: LPDDR5X 5 pJ/bit against **DDR5 35 pJ/bit**.
- **PIM-AI** ([arXiv 2411.17309](https://arxiv.org/html/2411.17309v1), Table 1): phone SoCs on LPDDR5X/LPDDR5T at **10 pJ/bit**, A17 Pro on LPDDR5 at 20. Section 3.2 says these include "both the SoC interface and the corresponding memory-side interface, resulting in a 2x factor". The values cite no source.

**Basis: 5 pJ/bit** (MemExplorer's measured LPDDR5X end-to-end figure; LPDDR6X should sit at or below it). The bracket is 3.75 (MemExplorer LPDDR6) to 10 (PIM-AI, phone LPDDR5X with both interfaces doubled). The PIM-AI 20 is plain LPDDR5 and does not apply to LPDDR6X; it is priced in §5b anyway.

## 3. The finding: Atom already carries 4 MB of S5

Every SoRT die is the same die (V1: one 7.2 mm² die; V2: same 36 lanes and same features on every tier). So **Atom dies already carry the 4 MB S5 treelet cache.** On Kache tiers S5 sits in front of bLLC. On Atom it sits in front of LPDDR6X. The separate 1 MB Atom store from rounds 2–8 is not needed.

Store sweep, full-scene trace (T9 nodes, worst of five scenes, gain against V1 per die):

| Atom store | 3.75 pJ | **5 pJ** | 8 pJ | 10 pJ |
|---|---|---|---|---|
| 1 MB (rounds 2–8) | 63× | **51×** | 35× | 28× |
| 2 MB | 81× | **66×** | 46× | 38× |
| 4 MB (the die's own S5) | 83× | **68×** | 47× | 39× |

The full-scene trace stalls near 68× because the urban scene's far streets keep missing (1.55% of fetches go to LPDDR6X even at 4 MB).

## 4. A1, Neighbourhood-Bounded Traversal (proposed)

The V2 acoustic BLAS is already zone-structured (`.ablx` V2), and X28 already keeps a resident set of zones, 15 rooms on S5 tiers. **A1 makes traversal respect it.** A child box that overlaps no resident zone is never opened. A ray that leaves the resident set ends there and hands its energy to the Horizon Tail portal, which already exists (reserved portal material, 64-bit zone mask, 12–13 pJ per ended path, round 6).

Modelled in `trace4.c`: `HZCLIP=1` skips child boxes outside the N resident zones; `HZEND` ends a ray at its first hit outside them (N = 4 or 15, the nearest zones to the listener, as in round 5). The ended segment's fetches still count, so the model is conservative.

| Atom, S5 4 MB, neighbourhood | 3.75 pJ | **5 pJ** | 8 pJ | 10 pJ | LPDDR6X share of fetches |
|---|---|---|---|---|---|
| **N = 15 (same resident set as Kache tiers)** | 155× | **135×** | 103× | 89× | 0.06–0.59% |
| N = 4 (rounds 9–15 "3.8 rooms on Atom") | 252× | **243×** | 224× | 213× | 0.02–0.11% |
| N = 15, 2 MB store | 98× | 80× | 56× | 47× | |
| N = 4, 1 MB store | 124× | 104× | 75× | 63× | |

Full per-scene tables: [`tools/atom/atom_rev3.out`](tools/atom/atom_rev3.out).

**Default (proposed): N = 15 on Atom, the same resident set as every other tier.** Atom reaches **~135× V1 per die, worst of five scenes, at 5 pJ/bit** (89× even at 10 pJ/bit). That is above the ≥60× goal with margin. N = 4 (243×) is an option for the lowest-power HWTD states; it sends more energy to the Horizon Tail (10–18% of path energy at 3 bounces, round 5) instead of tracing it.

What leaves the neighbourhood is not lost: round 5 measured 0.04–6.9% of path energy beyond N = 15 at 3 bounces, and the Horizon Tail plays it as the far zone's measured decay.

## 5. What it costs on an Atom phone (default, worst scene urban)

| | 3.75 pJ | **5 pJ** | 10 pJ |
|---|---|---|---|
| Energy per path | 0.59 nJ | **0.68 nJ** | 1.03 nJ |
| Traversal at V1's budget (6,144 paths per block per die) | 1.35 mW | **1.56 mW** | 2.37 mW |
| Whole SoRT die, V1 reference scene | 3.9 mW | **4.1 mW** | 4.9 mW |
| Paths per block per die at V1's 210 mW traversal share | 952k | 829k | 545k |

Whole-die lines use the itemised model ([`tools/pipeline_model.py`](tools/pipeline_model.py), R12b: resolvers 0.12, DU/IRA/BDU 0.11, leakage 1.35, always-on 0.70 mW), with the 30% clock and control overhead applied to on-die energy only, not to LPDDR6X I/O. The rejected rev 2-era figure was 10.9 mW (it priced Atom misses as ZAM). A Kache-tier die with T9 is ~3.8 mW on the same scene, so **Atom is no longer the expensive tier.**

**Throughput.** The 36 lanes cap Atom at **~660k paths per block per die** (37.8 node and leaf visits per path, worst scene), below the 829k energy cap. Per Atom package at the SKU generator's 2 dies: ~1.3 M paths per block, against V1's 12,288.

## 5b. Tiers whose family page does not name Kache Kore

With A1 and the die's own S5, only 0.06–0.59% of fetches leave the die, so a tier without Kache pays its main memory's price on that sliver (same runs, [`tools/atom/atom_rev3.out`](tools/atom/atom_rev3.out)):

| Main memory past S5 | pJ/bit | Worst of five | Whole die, V1 reference scene |
|---|---|---|---|
| On-package ZAM (Core 500, Core Ultra) | no published figure; on-package, so assumed ≤10 | ≥89× | ≤4.9 mW |
| Plain LPDDR5 (PIM-AI A17 row; not an Eventide memory) | 20 | 53× | 6.6 mW |
| **DDR6 DIMM, i500 without Kache** (DDR5 figure as proxy) | 35 | **33×** | 9.0 mW |

So the i500 result is the only one that moves much if i500 has no Kache Kore: ~33× V1 instead of ~195×. That is the open question for Francis in §10.

## 6. A3, latency hidden by rays in flight (Little's law)

Francis's point holds: on Atom, latency can be hidden; energy per miss is the cost.

At the lane cap, the worst scene sends 0.59% of fetches to LPDDR6X: **55 M fetches/s per die, 2.7 GB/s.**

| LPDDR6X loaded latency | Fetches in flight per die | Rays in flight per lane (1 + p·L/t) | Ray state per die |
|---|---|---|---|
| 100 ns | 5.5 | 1.15 | ~2.6 KB |
| 150 ns | 8.3 | 1.23 | ~2.8 KB |
| 200 ns | 11 | 1.31 | ~2.9 KB |

Here t = 3.85 ns per visit (0.26 G visits/s per lane) and p = the LPDDR6X share. **A3 (proposed): each lane keeps 2 rays in flight** (one extra ray-state slot, ~64 B). That covers 200 ns with room to spare, and no lane waits on LPDDR6X. Cost is ~2.3 KB of registers per die.

## 7. A4, zone refills (proposed)

A zone crossing refills one room's subtree into S5: about 125 KB with T9 nodes (rooms scene: 10.8 MB of fine nodes plus leaves and the coarse proxy across 192 rooms). At 5 pJ/bit that is **~5 µJ** (10 µJ at 10 pJ/bit), about 13 µs at 10 GB/s. At ten crossings a second, 50–100 µW. Refills are prefetched from X25 zone hints and the listener's velocity, so they land before the crossing.

## 8. Tier-Invariant mode (answer to Klangkerne)

- In Tier-Invariant mode **every tier traces the N = 15 neighbourhood** (A1), so Atom and Kache tiers return bit-identical IRs. On Kache tiers this costs only the 0.04–6.9% of path energy that now goes to the Horizon Tail instead of being traced.
- **The rule is now per die**, because die counts per package are SKU-generator figures only. In Tier-Invariant mode every die traces the same N = 15 neighbourhood with the same 36 lanes, so every die is lane-capped at ~660k paths per block. K = 1 up to about half of that (~330k paths per die), K = 2 up to 0.77× (~508k). A package with more dies scales these totals. Klangkerne's swap rule (K from the scene record, overrun keeps the old IR) is unchanged.
- **Where `.ablx` lives on Atom:** in LPDDR6X, with the resident neighbourhood in each die's S5. V1's "shared bLLC" is wrong for Atom (Klangkerne V1 conflict #20; SoRT v1-conflicts #10).

## 9. Must come true

- On-package LPDDR6X at ≤10 pJ/bit end to end (≤5 for the 135× line).
- Francis confirms which families carry Kache Kore (only Xeon and "not Atom" are on family pages) and how many SoRT dies each family has.

## 10. Open for Francis

- **Kache Kore on Core 500, Core Ultra and Core i500.** Family pages don't say. Default (proposed): yes on Core 500 and Ultra (the hub calls it the central cache for all tiles; both have ZAM, which it masks). For i500, the SKU pages say yes but the family page is silent; if i500 has none, it is ~33× V1.
- **SoRT dies per family** (SKU generator: 1/2/2/2/2/4). Default (proposed): keep them.
- Zone-clipped traversal is honest only if `.ablx` V2 zones carry tight bounds; museum vaults spanning zones raised the N = 4 museum miss rate at 1–2 MB (0.76%), and 4 MB absorbs it.
- Scenes are synthetic; caches are clock-replacement models; Atom is modelled with 2 L0s (pessimistic against 36).
