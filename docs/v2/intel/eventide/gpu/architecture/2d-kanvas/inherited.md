# What 2DKR V2 inherits (fixed inputs, not proposals)

- **Node: Intel 14A-E, LOCKED** (Francis, Dec 16). 2DKR is on the 14A-E tile list. Any node change needs Francis. 04A, 06E and FOveros 2.0 are also locked.
- **HWTD gates everything.** Nothing in Eventide is "envelope gated". AFFINITY is only an instruction to HWTD. Every 2DKR block below is gated and clocked by HWTD from telemetry.
- **Scalability through cores** (Francis, Dec 15): design every block as scalable cores under HWTD.
- **Display tile owns scan-out** (Francis, Dec 15). Flip metering, late warp, beam-raced slice warp, direct input path, hardware XeLL and direct-scanout overlay planes are Kept on the Display tile (elementalist/api-feature-audit.md).
- **FOveros 2.0** links: with only the LP Island + 2DKR awake, "nearly all links go dark … a few low-rate lanes stay lit (well under 1 W)" (elementalist/multi-tile.md, Kept fabric DVFS ladder).
- **Elementalist V2 carries "2DKR offload (1.04×)" unchanged** (v1-reconcile.md item 7).
- **Floorplan**: 2DKR touches Kache Kore in B3 r6; parts-based size 10.8 mm² (Open, not a Francis number).
- **Security: zero-cost items only.** HWTD sensors report to the PSM security tile; costed items stay "Proposed, awaiting Francis".
- **Reliability: 30-year life, ≤0.1% cumulative**, no performance, efficiency or area cost; ECC/scrub on memories, upset counters to HWTD; 14A-E share 0.8 FIT.
- **Operating range**: external −55 to 125 °C, self-heating cap Tj ≤ 105 °C (HWTD).
- **Puretone** (6-primary principle): each colour is shown with the closest pure tone(s). Any 2DKR colour path must carry MCY untouched to the Display tile.
- **Graphics driver V2** (Intel Core Driver, one kernel + one modular userspace driver). Francis's own driver chat (graphics-driver/sources/2026-12-16-francis-google-chat.md) already names "Hardware-Assisted Legacy 2D: … DX7/8/9 UI and 2D sprite passes can route straight to the dedicated 2DKR tile". Routing ideas below build on that.
- **Overnight research (proposed only, not Kept)**: missing-tiles D1 "Content-adaptive refresh governor (2DKR velocity hint → HWTD)", rank 14; D2 compressed layer surfaces, rank 58 (mostly covered by the floorplan's FB compression); A9 PSM indicator plane "blended after all OS planes".
