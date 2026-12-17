# GNA 5.0 (Intel 14A-E) — V2 notes, round 1

Status: round 1 for the coordinator. Docs only. Nothing here is decided. Every V2 item is PROPOSED, in product voice, and sits on top of V1.

**Superseded figures (round 10 audit).** Later rounds replace these; use the newer figure:
- §3 P1 0.5 TOPS at about 11 TOPS/W → about 2 TOPS at about 44 TOPS/W with charge-domain compute-in-memory (`ROUND2.md` §1).
- §3 P2 model sizes → resident set in 2 MB SRAM (`ROUND3.md` §1).
- §3 P3 wake path under 100 µW → idle of 0.6–0.8 mW for the whole block with one mic (`ROUND2.md` §4).
- §3 P4 two 0.25-TOPS cores: the split stands; the per-core TOPS scale with `ROUND2.md` §1.
- Area estimate → 8.7 mm² floorplan model; recommended cut to about 2.6 mm² (`../hnpu/ROUND7-70B-TTFT.md` §3).
Scope: the GNA 5.0 audio co-processor, serving the Klangkerne audio stack. V1 page: `Intel/Eventide/Tile/GNA/index.html`.
Sibling notes: `../hnpu/README.md`, `../lpnpu/README.md`. The Klangkerne audio die has its own thread; the placement question below should go there too.

## 1. V1 framing (verbatim, from the V1 GNA page)

Hero and identity lines (keep these wordings):
- "Audio Intelligence · GNA 5.0 · Intel 14A-E"
- "The Engine That Never Sleeps"
- "GNA 5.0 is the ultra-low-power Gaussian and neural inference co-processor dedicated to continuous audio and speech workloads."
- "The intelligence backbone of the Klangkerne audio stack—always-on, always-listening, always-aware."

History (V1): GNA 1.0 "Ice Lake (2019)"; GNA 3.5 "Meteor Lake (2023)", "refines INT8 inference; NPU emerges"; GNA 5.0 "Eventide (2026)", "revived as dedicated audio co-processor". V1 also says: "Where GNA 3.5 focused purely on audio inference with INT8 precision, GNA 5.0 expands the charter".

Charter additions (V1): BF16 and INT8; "Vision inference for audio-visual context detection"; Klangkerne integration; 14A-E node "for minimum leakage power and always-on viability".

Spec table (V1): Precision INT8, BF16. Operations: GMM, 1D convolution, 2D convolution. "Max Power (Active) 45 mW (sustained audio processing)". "Idle Power <1 mW (always-on standby)". Integration: "Klangkerne tile (direct coupling on uncore)". OpenVINO 5.0 GNA plugin.

Key uses (V1): noise cancellation, wake-word detection, speaker ID, acoustic context. "Real-time audio AI processing: no CPU in the loop."

No TOPS figure is given in V1 for GNA 5.0. Note: the V1 hub and LPNPU pages give TOPS only for the two NPUs.

## 2. V1 conflicts and overlaps (for the coordinator)

1. **Wake-on-voice and noise suppression overlap with LPNPU.** GNA V1 lists wake-word detection and neural noise cancellation. LPNPU V1 lists Wake-on-Voice (GMM keyword detection) and "Background Noise Suppression". One owner is needed. See the LPNPU note, section 2.
2. **Placement.** V1 GNA says "Klangkerne tile (direct coupling on uncore)". LPNPU V1 says the LPNPU sits on the 06E LP island with the LPE cores. The GNA process node is 14A-E. The Klangkerne V2 thread should confirm which node and island the GNA sits on, so the audio stack has one floorplan.
3. **"Vision inference".** GNA V1 adds vision inference for audio-visual context. V1 does not say which tile does vision on the LP side. LPNPU V1 has "scene AI" in the MFX/Display area. Ownership question.
4. **Node and the "sub-mW idle" figure.** V1 idle "<1 mW" is stated for the whole block. Keep it; any V2 figure must be labelled as whole-block or per-domain.
5. **Missing TOPS.** V1 gives no TOPS or TOPS/W for GNA. Proposed figures below are labelled as proposals.

## 3. V2 proposals (PROPOSED, product voice, figures attached)

### P1. Efficiency figure (new, PROPOSED)
- Proposed peak: 0.5 TOPS INT8 at the V1 45 mW active figure, which gives about 11 TOPS/W.
- BF16 at half the INT8 rate: 0.25 TOPS.
- These are proposals for the page. They must be checked against a GNA 5.0 RTL or model count before any page uses them. Coordinator to decide whether the page shows TOPS at all, since the V1 page does not.

### P2. Always-on audio budget, sized
- Wake-word model proposed at 300 k parameters, INT8, run every 10 ms frame. About 0.6 MOP per frame; at 0.5 TOPS that is about 1.2 µs compute per frame, so the block is busy for under 0.1% of each frame.
- Neural noise suppression proposed at 2 M parameters, INT8, every 10 ms frame. About 4 MOP per frame; about 8 µs compute per frame at 0.5 TOPS, so the 45 mW active budget is not the limit.
- Coordinator to confirm the models and frame rates; these are sizing examples, not V1 facts.

### P3. Sub-mW standby with domain gating
- V1: idle under 1 mW. Proposed: the always-on wake path runs on a retention-only domain; the DNN engine is power-gated between frames and wakes on a wake-word hit.
- Figure to report: whole-block idle under 1 mW (V1). Wake-word path average power is a proposed figure (under 100 µW at a 1-in-100 duty cycle) and is not yet derived from a power model.

### P4. Scalable cores principle
- Eventide core principle: "scalability through cores". GNA proposed as 2 identical audio cores of 0.25 TOPS INT8 each, so the audio stack can run one wake-word core and one noise core in parallel, or both on one core with the other gated. Same reasoning as the LPNPU micro-core split.

### P5. Hero line (withdrawn)
- Hero line withdrawn: by the project's order rule, a hero line is written only after the tile's specs are locked by Francis. The V1 identity lines in section 1 stay as the reference.

### P6. Speaker ID and acoustic context (no new figures)
- These stay as V1 uses. Proposed addition: acoustic context class feeds HWTD as an advisory input (not an envelope rule).

## 4. Boundary with LPNPU and Klangkerne
- GNA owns audio-path DSP and the audio DNNs.
- LPNPU owns presence (SONAR), the HWTD co-pilot, and the always-on system layer. Wake-on-voice owner is open.
- Klangkerne owns the audio engine that GNA feeds. V1 says "GNA 5.0 executes noise suppression, speaker ID, and wake-word detection independently, offloading the system CPU entirely."

## 5. Open items and questions for the coordinator
1. Owner of wake-on-voice and noise suppression (GNA or LPNPU). Blocks both pages.
2. GNA placement: Klangkerne tile on the 14A-E node (V1) vs the LP island (06E) that LPNPU V1 uses. Confirm with the Klangkerne thread.
3. Does the page show a TOPS figure for GNA at all? V1 does not. P1 is a proposal only.
4. Sizes of the wake-word and noise models (P2) are examples. Need the audio thread's model numbers.
5. Area: V1 gives no GNA area. Not proposed here.

## 6. Round 1 rulings (coordinator, Dec 17) and area estimate

Rulings:
- GNA placement (section 2, item 2), answered by the Klangkerne thread: GNA is its own 14A-E tile, coupled directly to Klangkerne. Every V1 source puts it on 14A-E and none puts it in the 06E LP island: `tile-catalog.js` has its own "GNA Tile" entry on Intel 14A-E; the SKU lithography rows put GNA under 14A-E ancillary; the hub card reads "Intel 14A-E · Direct hardware path to Klangkerne". PROPOSED: record GNA as a separate 14A-E tile with a direct path to Klangkerne.
- V1 conflict logged: the GNA page integration row says "Klangkerne tile (direct coupling on uncore)", which reads as GNA sitting inside the Klangkerne tile. The other V1 sources say its own tile. Needs Francis or a V1 fix.
- V1 conflict logged (power): the GNA page gives 45 mW max active; the SKU generator gives under 100 mW typical. Both are V1 figures; the page should state which is max and which is typical.
- Wake-on-voice and noise suppression: logged as an ownership question for Francis; both tiles can run it under HWTD.

Area estimate (ESTIMATE, not precedent): 0.5 TOPS INT8 at the same assumed density is about 0.1 mm² of array. Adding its local SRAM and audio interfaces, about 1 to 3 mm². Coordinator to replace with a precedent.

Withdrawn in round 2: the X9 floorplan model gives 8.7 mm² on 14A-E. See ROUND2.md §0.
