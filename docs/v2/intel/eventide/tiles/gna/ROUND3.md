# GNA 5.0 — V2 round 3: inputs closed and choices made

Status: PROPOSED, docs only.

## 1. SRAM size (my own open item, now chosen)
- Keep **2 MB**, the floorplan figure. Run command recognition at INT2 (4M params = 1 MB). Total resident: wake-word 0.3 MB + noise suppression 1.0 MB + commands 1.0 MB = 2.3 MB, which is 15% over. So the noise model is proposed at 1.6M params INT4 (0.8 MB), giving 2.1 MB; or the SRAM grows to 2.5 MB. Recommend shrinking the noise model; no floorplan change.

## 2. Leakage at 14A-E
- No 14A-E SRAM leakage figure is in the merged docs. The round-2 idle figure (0.6–0.8 mW) keeps its assumed 50 pA per bit. Still open.

## 3. Sent to Francis by the coordinator (not decided here)
- GNA as Level 0 of the escalation ladder.
- Wake-on-voice owner (the 14A-E roster already maps it to GNA).

## 4. Area check (coordinator review)

The floorplan's 8.7 mm² is not swapped with the HNPU. It is 8 mm² of N3B-equivalent accelerator logic plus 2 MB SRAM on 14A-E, which barely shrinks (14× vs 22 nm, against 04A's 85×). It does not include the proposed CIM. Detail and options in `../hnpu/ROUND3-REVIEW.md` §3.
