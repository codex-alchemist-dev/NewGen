# 2DKR V2: dependencies on other tiles

The coordinator relays these to the owning threads. Every item is Proposed.

| # | Owner | Needed by | Requirement | Why |
|---|---|---|---|---|
| X1 (**met**: Display tile D10, PR 519, ~0.15 µs read jitter) | **Display tile** | Inline composition (round 2), per-tile beam racing (round 9), cursor plane (round 7) | Expose the live **scan counter** (current line, frame start) to 2DKR over FOveros 2.0. **Jitter well under one compose lead**: target ≤ 3 µs peak, against a lead of 7–31 µs. | A band must arrive before its lines scan. For beam racing, a group may join this scan only if its top is more than one lead below the beam, so counter jitter eats directly into that margin. The Kept beam-raced slice warp already reads the same counter. |
| X2 | **Display tile** | Round 8 / 9 latency figures | **Scan start on demand** from a 0 Hz idle panel (V1 Refresh On Demand), with top-to-bottom scan order known to 2DKR. | Idle-panel typing latency of T/2 + t_lead assumes a scan can start when a damage group is ready. |
| X3 | **Display tile / I/O tile** | K7 Kanvas Motion, cursor plane | **Direct input path**: pointer and wheel deltas reach 2DKR within **0.1 ms**. V1's I/O tile states "<100 μs" only for display tunnels, so applying it to input is new. | Scroll and drag at 1.63 ms (1,000 Hz) need the CPU out of the loop. |
| X3b | **I/O tile** | Sub-1 ms typing at 1,000 Hz (round 12) | Key events reach an LPE core in **30–40 µs** without the OS input stack (HWTD-steered). | The waterfall's input step; the OS stack (~0.3 ms) alone would break sub-1 ms. |
| X4 | **Display tile** | Late-band safety (round 2) | If a band arrives late, repeat the previous band (Panel Replay) rather than tear. | Keeps inline composition tear-free under any stall. |
| X5 | **XCD-LED panel (Meridian controller)** | K4 | Puretone mapping stays in the panel's Meridian controller. 2DKR reads the subpixel layout from the Display tile for glyph coverage. | Keeps K4 consistent with V1. |
| X6 | **Kache** | Strict worst (round 6), beam racing (round 9) | Residency for 2DKR's read set: up to 1.33 GB at the worst real frame (1 GB gives 0.85 W), plus about 3 MB of spare tiles for racing. | Strict worst stays under 1 W only from Kache, not ZAM. |
