# Druid V2 surpass list (Xe4E, Intel 06E)

Reuses Elementalist V2 technology where it fits Druid's efficiency role. Each item: the tech, its precedent, the numbers it buys, and its label. Numbers marked "est." are this thread's arithmetic and need the coordinator's check.

Druid's role in V2: the always-on 3D, media and light-AI tile that keeps the Elementalist tiles gated. Desktop composition moves to 2DKR, so Druid's power floor is defined for light 3D only.

| # | Tech | Source | Precedent | Numbers it buys | Label |
|---|---|---|---|---|---|
| S1 | One ISA shared with Elementalist, with ISA-keyed shader caches | Elementalist shader-compile.md (kept) | ISA-keyed caching is standard in driver design | One precompiled database covers Druid and every E-SKU. Compiles run on Darkmont so game threads are not preempted | G |
| S2 | Per-EU power gating with state retention. Wake from clock-gated state: 1 to 2 cycles. Wake from power-gated state: about 1 µs with staged rails (coordinator ruling Q4) | Elementalist xve.md (kept) | Block-level gating in shipping GPUs | Idle floor below the V1 "3 W" figure for single-EU work. Fallback: 1 µs wake keeps the same architecture at a coarser grain | G (block) / S (cycle wake, coordinator check) |
| S3 | Guaranteed battery base and turbo, HW Thread Director governed | Elementalist clocks.md (kept pattern) | Turbo Boost and TVB in CPUs | D390 base 2.4 GHz V1 maps to a battery base of about 2.0 GHz (about 83%, the same ratio as RTX 5090 base to boost). Lets Druid hold a power floor without fixed clock steps | P |
| S4 | Wide-BVH ray tracing, BVH8 with oriented boxes | Elementalist rtu5.md | Wide BVH is standard in GPU RT; AMD RDNA 4 uses oriented boxes (per the notes) | About 1.3× fewer node visits (est., from the Elementalist notes). Fewer fetches per ray means less power per ray at the same 56 RTU4 units | P |
| S5 | Light-tree and reservoir resampling for area lights | New, builds on ReSTIR-class resampling | ReSTIR DI, RTXDI | Keeps V1's "3–4× fewer rays per light". Many-light scenes can go further (est.) | S |
| S6 | 2:4 structured weight sparsity on XMX4E | Elementalist ai-pf-target.md | Structured sparsity on NVIDIA Ampere and later | 2× on dense INT4 (est.): about 553 dense becomes about 1,100 sparse TOPS at the same clock. Halves the weight traffic for the 3–5 W inference budget | G (method) / S (Druid number) |
| S7 | Microscaling block formats: MXFP4 and FP6 at FP4 rate | Elementalist ai-pf-target.md | OCP Microscaling (MX) spec | Adds FP4 rows to the Druid precision table. Keeps the one-ISA rule | G (format) / P (Druid adoption) |
| S8 | Frame-generation inference on XMX4E when Druid is the only GPU awake | Elementalist api-feature-audit.md (kept) | Frame generation is standard; XeSS thread owns the model | Druid can run extrapolation-mode frame generation without waking Elementalist tiles (est. power, not measured) | P |
| S9 | Tile sleep and sub-threshold routing: Druid takes light 3D and media, Elementalist stays gated | Elementalist multi-tile.md; NewGen driver | Hybrid graphics routing is standard | Keeps the big tiles at 0 W for light work. Number depends on tile-sleep leakage | P (driver policy) |
| S10 | Retention ladder for idle EUs: drowsy-style low-voltage retention between "low-activity" and "sleep" | Cache research (drowsy caches) | Drowsy cache power modes are published | Adds one step between V1's "low-activity" and full power states, so wake energy falls for short idles | S |
| S11 | Desktop UI leaves Druid | Architecture split with 2DKR | None | Removes the "3 W for UI compositing" conflict (ledger D5). Druid's floor becomes light 3D and media only | G (design) |
| S12 | Per-SKU floors: D390 3 W, D380 2 W, D310 1 W | V1 D-series TDP ranges | None | Matches the V1 TDP rows. Removes the single "3 W" claim | G |

## Ideas not carried forward
- Anything that needs Druid to scan out or to hold a display pipeline. Kept decision: display is its own tile.
- Per-CU clock islands for Druid. Too much clock tree for 14 cores; Elementalist's per-slice islands are research only.

## Open for coordinator (also in OPEN-QUESTIONS.md)
- Q3: whether S2's 1 to 2 cycle wake target stays, or the 1 µs fallback becomes the target.
- Q5: whether S6 numbers are dense or sparse, and which precision is headline.
