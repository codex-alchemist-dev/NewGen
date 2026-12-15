# Open questions for the coordinator (Druid, 2DKR, XeSS, Arc 1000)

Each question has options and this thread's pick. Physics items are for the coordinator to check; this thread has not settled them.

## Rulings (coordinator, Dec 15)
Q2, Q3, Q7, Q8 and Q10 moved below to "Proposed, awaiting Francis" (audit batch 7): they change or remove V1 wording, which needs Francis.
- Q1: A. Checked by coordinator: 8K60 x 16 layers is about 32 G layer-px/s; 4-8 B/px gives 127-255 GB/s, about 1.2-2.4 W at ZAM's 1.2 pJ/bit alone. Keep "<1 W" for damage-limited compositing, add a worst-case row, and add the route: lossless layer compression, static-layer residency in on-tile SRAM or Kache, damage tracking in HW.
- Q4: split by state. Wake from clock-gated state: 1-2 cycles (V1 claim, real). Wake from power-gated state: about 1 us, with staged rails.

- Q5: A. XMX4E runs XeSS on Druid-only systems. HNPU or XMX5 take the heavy models when present.
- Q6: A. One multiplier definition: total output frames per rendered frame, stated per mode.
- Q9: A. NewGen driver owns routing policy. 2DKR owns the hardware queue.

## Proposed, awaiting Francis (coordinator proposals that change V1 wording)
- Q2: A (rewrites V1 "single clock cycle per line"). Proposed.
- Q3: A, interpolation states its added latency (about half a frame minus what late-warp recovers); adds a caveat to V1's XeLL Pro+ "≤ native". Proposed.
- Q7: A, Druid floor per SKU (D390 3 W, D380 2 W, D310 1 W), desktop UI moves to 2DKR; changes V1's 3 W floor. Proposed.
- Q8: OPEN, both recorded: dense INT4 headline (this thread's pick, V1 "~553 TOPS INT4" is canon) vs dense FP4 (MXFP4, Elementalist XMX5 convention). Awaiting Francis.
- Q10: proposal A (remove RTX-tier labels, one sourced footnote). Until Francis decides, V1's RTX-tier labels ("RTX 5090 tier", "rivals RTX 5090", "RTX 5060M-class raster at 22W", etc.) stay as the record.
- 2DKR area 9.6 mm² (coordinator) vs V1 "~4 mm²": changes a V1 spec. Proposed, awaiting Francis (floorplan round 14 has 10.8 mm²).

## Physics (coordinator)

**Q1. 2DKR power at 8K60, 16 layers, HDR.** V1 says "<1W" at full load and "~0.8W" at peak (ledger K2).
- A. Keep "<1 W" for damage-limited composition. Show the full-screen worst case as its own row with its own figure. **Pick.**
- B. Keep the peak number as written. Requires about 4 GHz per alpha unit or about 127 GB/s of DRAM reads.
- C. Narrow the top mode to 4K120 or 8K30 and keep the claim as written.

**Q2. "Single clock cycle per line" in 2DKR (ledger K3).** At 8 alpha units, an 8K line takes 960 clocks.
- A. Rewrite as span-based with a per-line clock budget. **Pick.**
- B. Keep "per line" and raise the blend array to about 7,680 units. Not credible.
- C. Drop the line claim.

**Q3. XeLL Pro+ "latency ≤ native with 4× MFG" (xess.md X7).** Interpolation adds at least one base frame of buffering.
- A. Keep "≤ native" only for extrapolation mode. Interpolation states its added latency. **Pick.**
- B. Keep the claim for both modes with the warp math. Needs a physics check.
- C. Drop the XeLL latency claim.

**Q4. Druid 1 to 2 cycle EU wake (druid/claims-ledger.md D2).** At 2.4 GHz, two cycles is about 0.8 ns.
- A. Keep 1 to 2 cycles as the target, with 1 µs as a stated fallback. **Pick.**
- B. Make 1 µs the target.
- C. Gate per sub-slice only (V1 precedent).

## Definitions and conflicts

**Q5. Where XeSS runs on a Druid-only system (xess.md X6).** V1 names HNPU on one page and XMX4E on another.
- A. XMX4E runs XeSS on Druid-only systems. HNPU or XMX5 take the heavy models when present. **Pick.**
- B. HNPU only. Druid-only systems get no XeSS 5.
- C. Always both, no runtime choice.

**Q6. Frame-multiplier definition (xess.md X2, X3).** V1 uses "up to 2× per frame", "2–4 generated per render", and "up to 4× frame multiplication".
- A. One definition: total output frames per rendered frame, stated per mode. **Pick.**
- B. Keep V1 wording: generated frames per render.
- C. Keep the "4×" headline and drop the generated-count wording.

**Q7. Druid power floor (druid/claims-ledger.md D5, surpass S11, S12).** V1 uses 3 W for a single EU, for light 3D, and for desktop UI.
- A. Floor is light 3D and media only, per SKU (D390 3 W, D380 2 W, D310 1 W). Desktop UI moves to 2DKR. **Pick.**
- B. Keep 3 W for D390 including UI.
- C. Drop the number from the spec.

**Q8. Druid TOPS precision (druid/claims-ledger.md D8).** The 553 TOPS figure does not say precision or dense/sparse.
- A. Headline dense INT4. Sparse as its own row. Add FP8 and FP4 rows. **Pick.**
- B. Headline sparse, as some vendors do.
- C. Leave unstated.

**Q9. Driver owns the 2D/3D split (2d-kanvas K14, K15).** V1 says the driver routes at the API layer with zero latency overhead.
- A. NewGen driver owns routing policy. 2DKR owns the hardware queue. **Pick.**
- B. The 2DKR page owns the routing text.
- C. Only the Intel graphics driver V2 thread.

**Q10. RTX-tier labels on E and D SKUs (arc-1000-lineup.md A4, A5).** These are external comparisons with no test basis in the repo.
- A. Remove from the spec table. Keep one footnote with a source for each comparison. **Pick.**
- B. Keep as written.
- C. Drop the comparisons entirely.

## Already settled (no question)
- 2DKR area is 9.6 mm². V1's "~4 mm²" is superseded.
- 2DKR has no scan-out. V1's "Direct scanout to panel" becomes a hand-off to the display tile.
- The V1 history line "the blitter hardware that powered every PC from the IBM PC/AT onward" needs a fix (2d-kanvas K11). This thread will rewrite it unless the coordinator objects.
