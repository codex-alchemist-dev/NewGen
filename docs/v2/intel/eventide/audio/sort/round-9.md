# SoRT V2 round 9 (rev 3): Atom without ZAM or Kache Kore

**Status: Proposed. Francis decides.** Written Dec 18 2026 after Francis rejected the V2 pitches that assumed Atom uses ZAM. Raw data: [`tools/atom/`](tools/atom/). Tracer: [`tools/locality/trace4.c`](tools/locality/trace4.c) (trace3 plus two switches, below).

## 1. Memory per family (V1 SKU pages, all 107 checked in rev 2 §0)

| Family | Main memory | Kache Kore | Where the acoustic BLAS lives |
|---|---|---|---|
| Core 500, Core Ultra 500, Xeon 500 / X9 | ZAM (Ultra and Xeon also DDR6) | yes | bLLC, S5 in front |
| Core i500 | DDR6, **no ZAM** | yes, 1–4 GB | bLLC, S5 in front |
| **Atom 500, Atom Ultra 500** | **on-package LPDDR6X only** | **none** | LPDDR6X, S5 in front |

Nothing in rev 3 depends on ZAM on any family.

## 2. Energy per LPDDR6X bit: which basis

Two sources disagree by about 2×, because they count different things:
- **Device read** (DRAM array, core and DRAM-side I/O): LPDDR5X ~5 pJ/bit, LPDDR6 ~3.75 pJ/bit (MemExplorer, arXiv 2604.16007, via the coordinator).
- **System level** (adds the SoC-side PHY and memory controller): LPDDR5X ~10 pJ/bit (PIM-AI, arXiv 2411.17309, Table 1, counting both interfaces), with LPDDR6 about 20–30% lower (SK hynix; Keysight).

SoRT pays both sides, because the PHY and the controller sit on the Eventide package. On-package LPDDR6X (V1: soldered on package) has a much shorter channel than a board-level LPDDR5X, so its system figure sits below the board-level 10. **Basis: 5 pJ/bit**, bracketed by 3.75 (device only) and 10 (board-level system). Every figure below gives the bracket. These sources were relayed and not re-read in this round.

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

**Throughput.** The 36 lanes cap Atom at **~660k paths per block per die** (37.8 node and leaf visits per path, worst scene), below the 829k energy cap. Per Atom package (2 dies): **~1.3 M paths per block**, against V1's 12,288.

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
- **The lowest tier is now Core 500** (one die, ~800k paths per block), not Atom (two dies, ~1.3 M). Using the same rule as before: K = 1 up to about half the lowest tier's rate (~400k paths), K = 2 up to 0.77× (~616k). Klangkerne's swap rule (K from the scene record, overrun keeps the old IR) is unchanged.
- **Where `.ablx` lives on Atom:** in LPDDR6X, with the resident neighbourhood in each die's S5. V1's "shared bLLC" is wrong for Atom (Klangkerne V1 conflict #20; SoRT v1-conflicts #10).

## 9. Must come true

- On-package LPDDR6X at ≤10 pJ/bit system level (≤5 for the 135× line).
- Zone-clipped traversal is honest only if `.ablx` V2 zones carry tight bounds; museum vaults spanning zones raised the N = 4 museum miss rate at 1–2 MB (0.76%), and 4 MB absorbs it.
- Scenes are synthetic; caches are clock-replacement models; Atom is modelled with 2 L0s (pessimistic against 36).
