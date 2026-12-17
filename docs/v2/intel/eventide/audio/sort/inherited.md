# What SoRT V2 inherits (already decided elsewhere)

Listed so no SoRT round re-proposes or contradicts them.

## Standing rules (Francis)
- HWTD gates everything. Nothing in SoRT is "envelope gated". AFFINITY is only an instruction to HWTD.
- Scalability through cores: every block is designed as scalable cores; HWTD makes scheduling more of them a non-problem.
- Security: zero-cost items only. Costed items are listed as awaiting Francis, never added.
- Reliability: 30-year life, ≤0.1% cumulative (≈3.8 FIT chip-wide; 04A share 1.2 FIT). No performance, efficiency or meaningful area cost; no runtime derating, no spare cores.
- Fully dynamic power and clocks; every chip idles below 1 W.
- **HWTD schedules every unit independently (Francis, Dec 17; V1 since day one, never present it as new):** any unit can run its own work whenever the OS needs it (e.g. four E1080s and a Druid on unrelated jobs). For SoRT this means each die or core can serve different work. V1's narrower line still holds inside a die's audio block: "SoRT never arbitrates: its scheduling domain is the audio block, alone, always."
- Nodes 04A, 06E, 14A-E and FOveros 2.0 are LOCKED. SoRT stays on 04A (V1); Klangkerne stays on 14A-E.
- No page plans. Document only.
- **Follow V1 (Francis, Dec 17):** "Just follow through with V1 basically. Remember that V2s job is to be more detailed, and if possible, improve. Never change the entire point of a tile." Every proposal carries a V1 purpose check (round-1-proposals.md).
- **Read V1 first (Francis, Dec 17):** "Make sure V2 threads first thing to ever does is read V1 and surrounding V1." Pages read are listed in README.md.

## Directly about SoRT
- **N2 (Francis, Dec 16):** four SoRT dies as two 2-high stacks on the 18 mm² Klangkerne base (X9 floorplan). Height ~80 µm per stack is a coordinator estimate. See open-questions Q1 on how this maps to V1's clusters.
- **N3 (Francis, Dec 16):** the SoRT–Klangkerne bond is plain copper Foveros. FOveros 2.0 is the photonic fabric only.
- **FOveros 2.0 D5/D7:** anything can stack on 04A; 04A has native monolithic stacking. **P2:** stack depth is a power-density limit, not a tier count.
- **Bond pitch:** 0.4 µm kept as a stretch target by the FOveros 2.0 thread (V2-SCIENCE row 8).

## From 04A (locked, with approved post-lock changes)
- 0.25 V floor; Vmin Ladder 0.25 / 0.30 / 0.35 V per island; dual-Vt + dynamic back gate.
- Per-island on-package regulators; micro-voltage (~1–2 mV), micro-current (~10 mA) and ~1 MHz clock steps (Dec 17).
- ECC and scrub on memories; upset counters and Island Sense Mesh sensors feed HWTD; DICE latches only at HWTD, regulator and PLL control.
- Tj ≤ 105 °C (HWTD); works across −55 to 125 °C external.
- CVD diamond carrier under the backside power network.
- Density: 85× logic, 12.3× SRAM vs Intel 22 nm (NODE-COMPARISON).

## From other V2 work
- **Kache Kore:** 4× V1 per family (non-X9 ≤12 GB, X9 16 GB); Atom has none. SRAM hot tier on 04A, IGZO tiers on 06E; stays central.
- **RTU5 (Elementalist, kept):** BVH8 + oriented boxes; treelet prefetching; Hierarchical Search Unit (traversal generalized to kNN and spatial queries); ray/hit sorting unit; fixed resolvers carried from V1.
- **Druid V2 (proposed, not kept):** D3 frame-deadline clocking; D5 RTU4 reads the RTU5 BVH format. V1's SoRT benchmark compares against RTU4.
- **HWTD:** scalable director cores (Atom 1, X9 ~8).
- **Graphics driver V2 notes:** SoRT/AcoustX in the cross-platform driver core (Francis's Google chat, Dec 16).

## Owned by the Klangkerne V2 thread (not proposed here)
Tiefton, Hallraum, the HRTF set, transducer profiles, the codec bridge, Sonica, Beosonic, the base die. SoRT proposals that touch them are flagged as cross-thread.

## From surrounding V1 pages (re-read Dec 17)
- **Tree building is a CPU-class job in V1.** Elementalist: RTU5 "never builds trees"; the Symbiotic BVH Pipeline builds, resorts and refits on CPU cores through Thread Director's MESH/BVH dispatch class (DP/UHE → SPE/LPE). Completed nodes stream into Kache Kore. SoRT V1 consumes refits ("dirty-flag flush on TLAS refit").
- **Kache Kore Prune Array (KPA):** low-precision ray–AABB pruning ALUs in Kache Kore's SRAM bitlines. **Persistent Hierarchy Residency (PHR):** pins static BVH in Kache across frames. "One cache infrastructure, two consumers."
- **ZAM page:** HWTD and the memory scheduler place data on Kache / ZAM / DDR tiers automatically.
- **Elementalist fixed resolvers** cite SoRT's acoustic resolvers as the design principle they borrow.
- **Thread Director page:** "audio on Klangkerne"; GNA feeds telemetry, including audio events, to TD.
