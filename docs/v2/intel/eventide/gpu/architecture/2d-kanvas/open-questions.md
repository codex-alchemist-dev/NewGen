# 2D Kanvas V2: open questions

## Open for Francis (Dec 18, after the V1 audit): family coverage

These come from V1-AUDIT.md. They carry **no proposed answer**: Francis decides.

- **F1. Core Ultra 500 and Core Xeon 500.** Their family pages and the hub family table don't list 2DKR (Ultra: "Up to ×1 Arc E1080 · LPiGPU (Arc Druid)"; Xeon: "Up to 4× Arc E1080 · LPiGPU (Arc Druid)"). Other pages imply they have it:
  - every generated SKU page, Ultra and Xeon included, carries the 2DKR block;
  - Thread Director says "Every SKU — including the biggest Xeon 9 — can live here … 2D Kanvas owns the display path";
  - the 2DKR page and Elementalist page describe 2DKR alongside Elementalist, which only Ultra and Xeon carry.

  Do Core Ultra 500 and Core Xeon 500 carry 2DKR?
- **F2. Core i500 F-suffix.** The hub says "F-suffix: no GPU at all". The F SKU page (I3-536F) carries the 2DKR block. Does an F part carry 2DKR?
- **F3. Node on LP-Island families.** The LPNPU page says the LPNPU runs "on the same LP Island as the LPE cores and 2DKR tile". The hub, the 2DKR page and every SKU page put 2DKR on Intel 14A-E. Which one holds?
- **F4. Atom "2DKanvas frame-level routing".** This phrase appears only on the Atom 500 family page, and V1 doesn't define it. Thread Director's "GPU path swap (Druid ↔ 2D Kanvas)" may be what it means. What does it mean?

---

## Earlier questions (REJECTED with all V2 proposals, Dec 18; kept for the record)

> **Dec 18:** every question below except Q5 (node) now has a proposed default in V2-REPORT.md §8, so work continues. Q5 and the V1 wording items are on the morning list (V2-REPORT.md §9).
Each has a recommendation. Only the coordinator brings these to Francis.

- **Q1. Area figure (round 2 answer in round-2-k6-budget.md §3: 10.8 mm² as V1-equivalent; ~16 / 19 / 39 / 66 mm² for 1 / 2 / 8 / 16 cores).** V1 "~4 mm²" vs the floorplan's parts-based 10.8 mm² (Open in 14A-E README §17.1). Round 1 would add K2 ~1.0–1.5, K3 ~0.3–0.5, K4 ~0.8–1.0, K1+K7 ~0.5 and ~2.6 per extra Kanvas Core. *Recommendation:* carry the parts-based figure, sized per SKU by core count (K5), once Francis picks round-1 items.
- **Q2. Two layer stacks.** 2DKR has 16 overlay layers (V1); the Display tile keeps direct-scanout overlay planes (Kept, Dec 15). *Recommendation:* 2DKR composes the desktop and hands a few composed layers to the Display tile's planes; the Display tile is the final stack and does scan-out. V1 stage 6 "Direct scanout to panel" becomes "hand-off to the Display tile". Games keep skipping the compositor via the Display tile planes.
- **Q3. Withdrawn (Dec 17).** Under the HWTD rule, HWTD can place desktop work on Druid or 2DKR whenever the OS needs it. That is V1 behaviour, not a question.
- **Q4. F-suffix.** "F-suffix: no GPU at all", yet F SKU pages carry 2DKR. *Recommendation:* F keeps 2DKR (the machine still needs a desktop), and the wording becomes "no 3D GPU".
- **Q5. Node (reopened round 6: V1 LPNPU page puts 2DKR on the 06E LP Island; Francis says 06E was made with 2DKR in mind. Options: keep 14A-E, move to 06E, or split always-on Kanvas Core on 06E + scalable cores on 14A-E. Needs Francis; 14A-E locked).** Earlier note: 2DKR is always on, so 06E's low-voltage logic would cut its power further. *Recommendation:* keep 14A-E (locked, approved on the 14A-E tile list, and 2DKR is already well under a watt). Listed only so the high option is on record.
- **Q6. Lineage line.** "blitter hardware that powered every PC from the IBM PC/AT onward" is wrong (R1). *Recommendation:* when the V2 page is written, the lineage cites the IBM 8514/A (1987, first IBM PC-family BitBLT hardware) and the Amiga blitter (1985).
- **Q7. Output targets (K6).** *Recommendation:* 16K60 / 8K240 / 4K 1,000 Hz on 4-core parts; 8K120 / 4K 480 Hz on 1-core parts. Francis picks.
- **Q8. "something no competitor can".** Display controllers already compose overlays without the 3D GPU (R2). *Recommendation:* keep the claim, worded as "the whole desktop", which no shipping chip does.
