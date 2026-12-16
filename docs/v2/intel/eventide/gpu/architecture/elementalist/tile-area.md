# E1080 tile area re-optimisation (Francis, Dec 15)

Francis: "Reoptimize the internal layout and process node to improve the tile size." Process-node factors are shared by every Eventide tile (floorplan tiles_x9.json), so node ideas go to the coordinator; internal layout is this thread's.

## Today (floorplan fp.py model, 04A, overhead x1.15) = ~400 mm2
| Part | mm2 |
|---|---|
| Xe5 logic, 220 cores (1,980 mm2 N4P x 8.5/85) | 198.0 |
| Register pool 2 MB/core = 440 MB, multi-port cell x2.0 | 77.3 |
| L1/SLM 1 MB/core = 220 MB | 25.1 |
| XMX5 accumulators 55 MB | 6.3 |
| L2 64 MB (fp.py assumption; V1 = 12 MB, ~1.1 mm2, see v1-reconcile.md) | 5.6 |
| V2 additions (fixed) | 35.6 |
| Sum x 1.15 | ~400 |
SRAM is ~114 mm2 of the 348 mm2 before overhead (~33%), and SRAM barely shrinks at new nodes (04A SRAM factor 12.3 vs logic 85).

## Internal layout changes (Kept, Francis)
1. **L1/SLM + L2 move to the SRAM base die** under the logic (hybrid-bonded, the same die as GRF-L4). Precedent: AMD Zen 5 X3D (cache die under the cores), Intel Clearwater Forest (cores on 18A over a base die with cache), AMD MI300. Hybrid bonding at sub-micron pitch gives far more bandwidth than L1 needs; latency +1-2 cycles on a ~30-cycle GPU L1 is hidden by the thread slots. Saves ~35 mm2. Tag: SPECULATIVE for L1/SLM (V-Cache precedent is L3 only; L1 has never moved off-die; hybrid-bond hops are tens of ps, so hit latency must stay within ~1-2 cycles of on-die). L2 move is grounded.
2. **Register pool split hot/cold, fewer ports:** 1 MB/core hot registers stay on the logic die; 1 MB/core cold registers go to the base die, prefetched by the kept LTRF/FIBER machinery. Because the kept register-file cache + operand reuse absorbs most reads, the on-die banks can drop from multi-port (cell x2.0) to dual-port (x1.3). Logical capacity stays 2 MB/core. Saves ~60 mm2. Research (LTRF ASPLOS 2018, Gebhart ISCA 2011 RF cache).
- XMX5 accumulators stay on the logic die (they sit in the MAC datapath).
- **Result: ~400 -> ~305 mm2 logic die** (UPDATE after V1 read, Dec 15: L2 is 12 MB per V1, not 64; the 2 MB-per-cluster Kachelraster bin buffers stay on the logic die, +~3.7 mm2, so ~309 mm2. See v1-reconcile.md) (about 17.5 x 17.5 mm), well under the ~429 mm2 High-NA field, leaving ~120 mm2 of headroom.
- Base die (06E SRAM): L1 220 MB + L2 12 MB (V1) + cold registers 220 MB ~= 75 mm2 of a ~305 mm2 footprint, so the rest still holds GRF-L4. The 512 MB L3 stays a separate stacked die. Logic sits on top, next to the cooler (Clearwater Forest / MI300 order).

## Node-level ideas (sent to the coordinator, not applied here)
- Coordinator (Dec 15): 04A's 85x logic factor already implies CFET + backside power (6.5x over N3B), so they are NOT applied again; they are what sits behind the 85x.
- 06E SRAM-optimised base die using a denser single-port bitcell for the moved L1/L2/cold registers.

## DECIDED (Francis cards, Dec 15): both KEPT. E1080 logic die ~305 mm2 (~17.5 x 17.5 mm), ~120 mm2 under the High-NA field.

## Node lock update (coordinator rulings, Dec 16)
- **Canon E1080 stack = locked floorplan B6c** (later Francis card; supersedes round 8's single die): two monolithic 04A logic tiers (~309 mm2 net logic split across them) / 06E SRAM base die (L1/SLM, L2 12 MB, cold registers, GRF-L4) / 06E L3 die (512 MB, holds the KPA pruning ALUs). Four layers, so FOveros P15 (microfluidic cooling inside stacks of 3+ tiers) and 04A roster items 24 (microfluidic cooling inside the logic tiers) and 34 (inter-tier heat channels) apply.
- **SRAM on the 04A logic die (clarifies 04A roster 21, whose text stays unchanged because 04A is locked):** "no SRAM" means no bulk cache arrays. Register files (hot registers), XMX5 accumulators, XMX5 L1 AI SRAM, Kachelraster bin buffers and L0d/L0i stay on the 04A logic die on their own rail.
- **06E arrays check:** signature cell 0.010 µm²/bit (0.0102-0.0105 with assist) on the 0.45 V dynamic rail. Base die ~452 MB ≈ 39 mm2 of array (~70-75 mm2 with periphery); L3 512 MB ≈ 45 mm2 of array (~80-90 mm2 die). Both fit the footprint; no change.
- **OPEN for the floorplan (not placed here):** per-island on-package regulators (04A roster 41). Estimate: one tile at 300-375 W and ~0.5 V draws ~600-750 A; at C2VR 10 A/mm² that is ~60-75 mm2 of regulator per tile (~20-25% of the footprint).

- **Frame-Time Lanes (Francis card, Dec 16 22:43 PH):** Dirac-source cells (04A roster 33) on the Xe5 front end and the V8 burst critical paths add about 6% area on those paths only. The per-tile total depends on how much logic those paths cover, which is not yet sized; it is a small fraction of the ~309 mm2 and is open for the next area pass.

- **XMX5 16 per core (Francis card, Dec 16 23:14 PH):** ~+66-74 mm2 per tile (~+33-37 mm2 per 04A logic tier), net logic ~375-383 mm2 (~188-192 mm2 per tier). Basis in ai-pf-target.md; the XMX share of core logic (~20%) is an assumption.
