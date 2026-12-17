# 2D Kanvas V2: open questions for the coordinator

Each has a recommendation. Only the coordinator brings these to Francis.

- **Q1. Area figure.** V1 "~4 mm²" vs the floorplan's parts-based 10.8 mm² (Open in 14A-E README §17.1). Round 1 would add K2 ~1.0–1.5, K3 ~0.3–0.5, K4 ~0.8–1.0, K1+K7 ~0.5 and ~2.6 per extra Kanvas Core. *Recommendation:* carry the parts-based figure, sized per SKU by core count (K5), once Francis picks round-1 items.
- **Q2. Two layer stacks.** 2DKR has 16 overlay layers (V1); the Display tile keeps direct-scanout overlay planes (Kept, Dec 15). *Recommendation:* 2DKR composes the desktop and hands a few composed layers to the Display tile's planes; the Display tile is the final stack and does scan-out. V1 stage 6 "Direct scanout to panel" becomes "hand-off to the Display tile". Games keep skipping the compositor via the Display tile planes.
- **Q3. When does Druid take the desktop?** V1 SKU pages call Druid the "desktop composition fallback" and TD swaps Druid ↔ 2DKR. *Recommendation (revised Dec 17 under Francis's "never change the point of a tile" rule):* keep V1's line as it is. Druid stays the desktop composition fallback; K2 and K3 only make the fallback rarer (mainly 3D wallpapers and 3D widgets). No change to Druid's role.
- **Q4. F-suffix.** "F-suffix: no GPU at all", yet F SKU pages carry 2DKR. *Recommendation:* F keeps 2DKR (the machine still needs a desktop), and the wording becomes "no 3D GPU".
- **Q5. Node.** 2DKR is always on, so 06E's low-voltage logic would cut its power further. *Recommendation:* keep 14A-E (locked, approved on the 14A-E tile list, and 2DKR is already well under a watt). Listed only so the high option is on record.
- **Q6. Lineage line.** "blitter hardware that powered every PC from the IBM PC/AT onward" is wrong (R1). *Recommendation:* when the V2 page is written, the lineage cites the IBM 8514/A (1987, first IBM PC-family BitBLT hardware) and the Amiga blitter (1985).
- **Q7. Output targets (K6).** *Recommendation:* 16K60 / 8K240 / 4K 1,000 Hz on 4-core parts; 8K120 / 4K 480 Hz on 1-core parts. Francis picks.
- **Q8. "something no competitor can".** Display controllers already compose overlays without the 3D GPU (R2). *Recommendation:* keep the claim, worded as "the whole desktop", which no shipping chip does.
