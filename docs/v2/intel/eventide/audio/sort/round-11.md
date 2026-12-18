# SoRT V2 round 11 (rev 3.2): five challenges on rev 3

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

> **Corrected by [round 12](round-12.md).** §a used one listener position per scene; across five positions the baked tail does not hold (round 12 §1). §b's 3× urban run had the listener inside a building; on a street it is 106× at N = 15, not 70× (round 12).

**Status: Proposed. Francis decides.** Written Dec 18 2026 to answer the coordinator's five challenges on rev 3. Tracer: [`tools/locality/trace5.c`](tools/locality/trace5.c), which is trace4 plus an echogram mode and scene-size switches. Commands: [`tools/locality/run_round11.sh`](tools/locality/run_round11.sh).

## (a) What far-zone sound loses under Neighbourhood-Bounded Traversal (A1)

**Method.** trace5 with `ECHO=1` traces the full scene (16 bounces, coarse proxy from bounce 1 as in T3) from the listener and builds a 1 ms energy echogram by diffuse rain. At every hit it casts a shadow ray to the listener, and if the listener is visible, E·0.88/(d²+1) arrives at (path length + d)/343 s. Every arrival is tagged by whether its ray had already hit a zone outside the resident set (N = 15 and N = 4). Three echograms are then compared with full traversal:
- **truncated**: inside arrivals only, which is what A1 traces;
- **+ Horizon Tail**: each ray's energy at its first outside hit feeds an exponential tail. The decay is the zone's baked RT60 (here the full echogram's T30). There is one baked gain per scene, and the onset is the zone's baked delay (onset ratio k × crossing time, fitted at bake).

Output: [`round11_horizon_error.out`](tools/locality/round11_horizon_error.out). JND (ISO 3382-1): T30 and EDT 5%, C50 and C80 1 dB.

**Far-zone share of what reaches the listener at N = 15: 0.01–0.55%** (round 5's 0.04–6.9% was path energy leaving the set, not weighted by whether it comes back to the listener).

| N = 15, baked Horizon Tail | T30 | EDT | C50 | C80 |
|---|---|---|---|---|
| Rooms | −0.0% | −0.1% | +0.00 dB | +0.01 dB |
| Museum | −0.0% | −0.0% | 0.00 | 0.00 |
| Urban | −1.6% | −0.0% | 0.00 | 0.00 |
| Office | −0.8% | −0.0% | 0.00 | 0.00 |
| Forest (T8) | −0.3% | −0.0% | 0.00 | 0.00 |

- **Early sound** (EDT, C50, C80, 0–80 ms energy) **is inside JND in all five scenes even with no tail at all.** Far zones contribute nothing audible to the first 80 ms.
- **The late decay is where far zones show.** Truncated with no tail, T30 shortens by 0.3–20.7% (office −20.7%, forest −14.3%, urban −5.6%). The Horizon Tail brings every scene within 1.6%, but only with a baked onset delay (k = 1.05–1.7). A fixed rule fails: onset at the crossing time leaves office at −15%, and onset at twice the crossing time overshoots it by +33%. So **the per-zone onset delay must be a baked field of the portal**, beside the RT60 and gain it already carries.
- **N = 4 is not a free low-power mode.** In rooms, N = 4 leaves EDT at −12.8% and C80 at +1.9 dB even with the tail (12% of listener energy is far). Urban, museum, office and forest pass at N = 4. **Proposed change to rev 3's N = 4 option:** allow N = 4 only where the bake shows far energy under ~3% at the listener; otherwise keep N = 15.

Limits: one listener position per scene, and onset fitted on that position (a real bake fits over many positions). The echogram is geometric (diffuse rain, constant α = 0.12, no source directivity). The tail and its fit are the same model at both N.

## (b) Does the working set fit the 4 MB S5?

S5 miss rate = S5 misses / S5 lookups (fetches that already missed L0). Raw: [`round11_scale3x.out`](tools/locality/round11_scale3x.out) and round 9's [`hz_sweep.out`](tools/atom/hz_sweep.out).

| Scene | Size | Traversal | S5 miss rate | Share of all fetches to main memory | Atom gain at 3.75 / **5** / 10 pJ/bit |
|---|---|---|---|---|---|
| Rooms | 1× (192 rooms) | A1, N = 15 | 3.4% | 0.08% | 243 / **235** / 208× |
| Museum | 1× (24 halls) | A1, N = 15 | 6.0% | 0.33% | 168 / **152** / 110× |
| Urban | 1× (100 blocks) | A1, N = 15 | 11.6% | 0.59% | 155 / **135** / 89× |
| Rooms | **3×** (588 rooms) | A1, N = 15 | 3.2% | 0.06% | 202 / **197** / 178× |
| Museum | **3×** (70 halls) | A1, N = 15 | 9.3% | 0.52% | 122 / **107** / 72× |
| Urban | **3×** (289 blocks, 99 MB of fine nodes) | A1, N = 15 | 23.7% | 1.12% | 84 / **70** / 42× |
| Urban | 3× | full trace (no A1) | 26.9% | 1.36% | 72 / 59 / 34× |
| Urban | 3× | **A1, N = 4** | 3.6% | 0.13% | 227 / **216** / 181× |

- **At 1×, yes.** The store sweep (round 9) shows the knee: rooms and office fall to ≤0.1% at 2 MB, and urban and forest need the full 4 MB.
- **At 3×, rooms still fits.** Museum and urban do not: 15 city blocks of tall buildings are more than 4 MB of T9 nodes and leaves. Node visits also rise from ~30 to ~38 per path, because the tree is two levels deeper. Atom's worst scene drops to **~70×** at 5 pJ/bit (42× at 10).
- **A5, Fit-to-S5 resident set (proposed).** Size the resident set in bytes, not in zones. The driver already knows each zone's subtree size from `.ablx`, so it takes the nearest zones until S5 is full. For 3× urban that means about 4 blocks: 216× at 5 pJ/bit, and urban passes accuracy at N = 4 (§a). Where a smaller set would fail the bake's far-energy test (rooms-like interiors), the set stays at 15 zones, and the die pays the misses (rooms fits anyway). Kache tiers are unaffected: their S5 misses go to bLLC.

## (c) Settling 89–155×: the exact lines

Re-read Dec 18. Quoted from the papers' text as fetched:

- **MemExplorer** ([arXiv 2604.16007](https://arxiv.org/pdf/2604.16007)), Table 1: "LPDDR5X 1 Pkg | ~50 ns | ~5* | ~6.5*" and "LPDDR6 1 Pkg | ~50 ns | ~3.75† | ~4.87†" (columns: latency, e_read pJ/bit, e_write pJ/bit; * = experiment data, † = computed from scaling factors). Table note: LPDDR6 is "20% to 30% more energy effi-cient than LPDDR5X". Figure 5: e_read is the "end-to-end energy consumed when retrieving data from the memory cells and transferring it to the Plena compute die."
- **PIM-AI** ([arXiv 2411.17309](https://arxiv.org/html/2411.17309v1)), Table 1: Snapdragon 8 Gen3 (LPDDR5x) **10 pJ/bit**, Dimensity 9300 (LPDDR5T) 10, A17 Pro (LPDDR5) 20. §3.2: the SoC figures include "both the SoC interface and the corresponding memory-side interface, resulting in a 2x factor". No source is cited for these values.

**Reading.** Neither paper gives LPDDR6X. The only measured number is MemExplorer's LPDDR5X end to end at 5 pJ/bit, and LPDDR6X is a later generation of the same family, so it should sit at or below that. PIM-AI's 10 is an unsourced phone-SoC figure that is doubled for both interfaces. **Settled: quote ~135× (5 pJ/bit, measured LPDDR5X) as the Atom figure, with ~155× (3.75, computed LPDDR6) as the expected LPDDR6X case and ~89× (10) as the floor.** The 3× urban case (§b) is the only scene below the floor, and A5 lifts it to 216×.

## (d) Two against four rays in flight per lane

Monte Carlo of one lane, [`rays_in_flight.py`](tools/atom/rays_in_flight.py) → [`rays_in_flight.out`](tools/atom/rays_in_flight.out). The model: 3.85 ns per visit; a visit misses S5 with probability p and its ray waits L. Worst case adds bursts (after a miss, the same ray misses again with probability 0.3) and a loaded-latency tail (exponential, 1 in 20 waits over 3× the mean).

| Miss share p | Latency L | k = 1 | **k = 2** | **k = 4** |
|---|---|---|---|---|
| 0.59% (1× worst) | 100 ns | 0.87 | 0.99 | 1.00 |
| 0.59% | 200 ns, bursts + tail | 0.70 | **0.94** | **1.00** |
| 1.12% (3× urban, N = 15) | 100 ns, bursts + tail | 0.71 | 0.95 | 1.00 |
| 1.12% | 200 ns, bursts + tail | 0.55 | **0.85** | **0.99** |

(Lane utilisation; MemExplorer's I/O latency is ~50 ns, and 100–200 ns are loaded figures.)

- Two rays hold ≥96% at ≤100 ns but lose 6–15% at 200 ns with bursts. Four rays hold ≥99% in every case.
- Cost: 64 B of ray state per slot. k = 2 is 2.3 KB per die; **k = 4 is 6.9 KB per die**, under 0.005 mm² (estimate) and still a rounding error on 7.2 mm².
- **Proposed: A3 becomes 4 rays in flight per lane** (Eventide takes the richer option). The Little's-law line in round 9 (1.15–1.31 rays needed on average) was the mean only. Bursts are why 2 is not enough.

## (e) Past 32 custom material slots per title

The LUT's 128 entries stay fixed in hardware (86 library, 32 custom, 1 portal, 8 τ levels, 1 spare). Titles with more custom materials:

- **C1, zone-banked custom slots (proposed).** Custom materials are numbered per title without limit. `.ablx` V2 stores, per zone, a table mapping the zone's 7-bit custom indices to the title's material IDs. When X28 Zone Streaming changes the resident set, the driver rewrites the 32 custom entries for the zones now resident: 32 × 512 bits = 2 KB, read once from memory and written into each of the 9 LUT copies, about 0.1 µJ per crossing (estimate, mostly the memory read at 5 pJ/bit). The limit becomes **32 custom materials across the resident neighbourhood at one time**, not per title.
- **C2, bake-time folding (proposed, only when one neighbourhood uses more than 32).** The bake merges the closest custom materials (distance in 16-band α, τ and scattering) until 32 remain, or maps a custom material onto a library entry when one is close enough. Sonoral reports every merge, with its largest per-band α difference, in the bake log. AcoustX exposes a hint so a title can mark materials that must never merge.
- The spare entry stays spare.

C1 needs only that the driver can rewrite LUT entries between blocks, which keeps the swap outside any block. C2 is bake software. Both go to the Sonoral + AcoustX thread for the `.ablx` and API side.

## Summary of changes to rev 3

| Item | Rev 3 | Rev 3.2 (proposed) |
|---|---|---|
| A1 accuracy | energy share only | **Inside JND on all five scenes at N = 15** with a baked Horizon Tail; early metrics inside JND even untailed |
| Horizon Tail portal | RT60 + gain | **+ baked onset delay** (fixed rules miss T30 by 15–33%) |
| N = 4 option | low-power mode, 243× | **Only where the bake's far energy is under ~3%** (fails in rooms) |
| A5 Fit-to-S5 resident set | — | **new**: resident set sized in bytes; 3× urban 70× → 216× |
| Atom figure | 135× (89–155×) | 135× at measured LPDDR5X; 155× expected LPDDR6X; 89× floor |
| A3 rays in flight | 2 per lane | **4 per lane** (≥99% utilisation, 6.9 KB per die) |
| Custom materials | 32 per title | **32 per resident neighbourhood** (C1), folding beyond (C2) |
