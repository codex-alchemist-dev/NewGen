# What Klangkerne V2 inherits (already decided elsewhere)

These bind Klangkerne. They are listed so no round re-proposes or contradicts them.

## Standing rules (Francis)
- **HWTD per-unit independence is V1 (Francis, Dec 17 20:47 UTC, relayed):** HWTD schedules each unit independently; any unit (each E1080, Druid, Klangkerne, SoRT…) can run its own work whenever the OS needs it. Day-1 V1 behaviour; never presented as new.
- **Read V1 first (Francis, Dec 17 20:46 UTC, relayed):** per Francis (relayed), V2 threads must first read V1 and the surrounding V1 pages. The pages read are listed in v1-framing.md §0.
- **V2 follows V1 (Francis, Dec 17 20:37 UTC, relayed):** per Francis (relayed), V2 follows V1: its job is to be more detailed and, where possible, to improve, and never to change the entire point of a tile. Every proposal is checked against Klangkerne's V1 purpose (round-1-proposals.md, purpose check).
- HWTD gates everything; AFFINITY (the envelope) is only an instruction to HWTD.
- Scalability through cores: every block is designed as scalable cores, and HWTD makes scheduling more cores a non-problem.
- Security: zero-cost items only. Cost items are listed as awaiting Francis, never added.
- Reliability: 30-year life, ≤0.1% cumulative (≈3.8 FIT chip; 14A-E share 0.8 FIT). No runtime derating, no spare cores, no meaningful area cost.
- SMT only on Sunset Cove (not relevant to DSP cores, listed for completeness).
- Plain, literal wording in tech descriptions. No page plans. Nothing is Kept without Francis.
- Nodes 04A, 06E, 14A-E and FOveros 2.0 are LOCKED. Klangkerne's V1 assignment (base die 14A-E, SoRT 04A) is part of the approved node assignments.

## From the 14A-E node (locked, with approved post-lock changes)
- 14A-E hosts the ancillary tiles, Klangkerne base die included. Analog area does not scale like logic.
- Accepted node items include: analog host plus dense die on top (G1, which mirrors Klangkerne under SoRT), Omni MIM decoupling (G2), quiet rail via backside power (G3), a wide-Vt high-Vt analog set (G4).
- Thick-oxide high-voltage I/O and precision analog on 14A-E are "proposal space only" (tech roster).
- Per-island regulators and the micro-voltage / micro-current / ~1 MHz clock steps were approved for **04A and 06E** (Dec 17). Whether they extend to 14A-E is open-questions Q7.
- Regulator edge tiles are service-replaceable; twin reference-clock PLL; fault-injection detection via HWTD glitch sensors to the PSM security tile; regulator tiles mask per-island current (14A-E SECURITY.md).
- Junction self-heating cap Tj ≤ 105 °C (HWTD); must work across −55 to 125 °C external.
- 0.4 µm hybrid-bond pitch recorded as canon stretch target (14A-E README, ruling 7).

## From other V2 work
- Elementalist V2 display tile carries the latency features (late warp, flip metering); audio has its own clock domain (V1 "2.67 ms audio-block deadline, not the frame").
- ZAM is one unified pool reached by every client **on the families that have it** (HRTF sets and transducer profiles load from ZAM in V1). Core i500 has no ZAM (DDR6) and no NPU; Atom and Atom Ultra have no ZAM and no Kache Kore (LPDDR6X only) and only the LPNPU; Core 500 has no camera pipeline (round 17). Kache Kore is stated on the family pages only for Xeon (present) and Atom (absent); where the generated SKU pages and a V1 family page disagree, the family page wins (per Francis, relayed, Dec 18; round 19).
- Kache Kore: SRAM hot tier on 04A, IGZO capacity tiers on 06E; the acoustic BLAS lives there in V1.
- Overnight research (reference, not V2): dossier 19 (Wave Lane, Live Proxy, Motion Cue, Room Fit, Sweet Spot Follow) and missing-tiles AUD1 (echo reference tap), AUD2 (speaker protection), B6/AUD3 (haptics), XB6 (direct Killer S1 audio path). Items used in round 1 credit these.

## SoRT boundary
- SoRT V2 has its own thread. Traversal Engine, Diffraction Unit, BDU, IR Assembler, material LUT, .ablx format and the Wave Lane / Live Proxy / Motion Cue ideas are SoRT-side.
- Klangkerne-side per V1: mixer/DSP grid, FDN and convolution engines, Tiefton resonators, Hallraum (transducer inversion, HRTF convolution, codec bridge), Atmos/DTS:X renderers, analog output, Sonica.
