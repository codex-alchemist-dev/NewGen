REJECTED (Francis, Dec 18): every V2 proposal here is rejected, and V1 stands on every point. See `v2/V1-AUDIT.md`.

# LPNPU (Intel 06E) — V2 notes, round 1

Status: round 1 for the coordinator. Docs only. Nothing here is decided. Every V2 item is PROPOSED, in product voice, and sits on top of V1.

**Superseded figures (round 10 audit).** Later rounds replace these; use the newer figure:
- §3 P1 standby floor of under 50 mW → Sentinel at about 22 µW typical and about 60 µW hot (`SENTINEL.md`).
- §3 P5 four 22-TOPS micro-cores → one Sentinel core plus four gated 22-TOPS main cores (`ROUND2.md` §3).
- §3 P4 SONAR: the front-end power is still open; compute is about 5 µW (`ROUND2.md` §5).
- Area estimate → 4.0 mm² floorplan model with 8 MB SRAM (`ROUND2.md` §0).
Scope: the Low-power NPU tile, the always-on intelligence layer on the 06E LP island. V1 page: `Intel/Eventide/Tile/LPNPU/index.html`.
Sibling notes: `../hnpu/README.md`, `../gna/README.md`.

## 1. V1 framing (verbatim, from the V1 LPNPU page)

Hero and identity lines (keep these wordings):
- "88 TOPS. Under One and a Half Watts."
- "Always-On Intelligence · LPNPU · Intel 06E"
- "The LPNPU is Eventide's intelligence layer that never sleeps."
- "Running on the same LP Island as the LPE cores and 2DKR tile, this dedicated neural processor delivers 88 TOPS of inference power while consuming less than 1.4W at peak—enabling always-on keyword detection, presence sensing, and hardware thread orchestration without touching the main CPU."

Three roles (V1):
1. "Always-On Inference": GMM phoneme analysis, wake-on-voice, routes SONAR presence signals.
2. "Hardware Thread Director Co-Pilot": "The LPNPU signals the UHP Solar Eclipse cores to pre-stage frequency targets, delivering sub-100ns arbitration advantage over OS scheduler latency."
3. "System Intelligence Layer": persistent behavioural AI, predicts app pre-staging, orchestrates tile wake sequences.

Spec (V1): 88 TOPS peak; "<1.4W" peak power; "<0.3W" idle; "344 TOPS Combined".

SONAR (V1): "Detection Range ~3 meters", "Wake Latency <100ms", "Frequency Band WiFi 6 / 6E", "Detection Method Doppler Analysis", "Privacy Impact Zero imaging".

Power comparison (V1): LPNPU <1.4 W baseline; LPE cores ~8 W "5.7× more power"; DP cores ~22 W "15.7× more power". The ratios check out (8/1.4 = 5.7; 22/1.4 = 15.7).

Use cases (V1): Wake-on-Voice, SONAR presence, predictive app dispatch, background noise suppression.

## 2. V1 conflicts and overlaps (for the coordinator)

1. **Wake-on-voice is on two pages.** LPNPU V1 owns wake-on-voice (GMM keyword detection). GNA 5.0 V1 also lists "wake-word detection" as a key use case and "Always-listening... waking the CPU only when activated". One owner is needed. Note in section 4.
2. **Noise suppression is on two pages.** LPNPU V1 lists "Background Noise Suppression". GNA 5.0 V1 lists "Neural Noise Cancellation" and "Noise cancellation" as a key use. Same ownership question.
3. **Idle vs continuous power.** HNPU V1 escalation level 1 says LPNPU "~0.3–0.5 W continuous". LPNPU V1 says "<0.3W" idle and "<1.4W" peak. Both can hold, but the page should say which is typical. Coordinator to choose the typical figure for the V2 hero.
4. **"Sub-100ns".** V1 says "sub-100ns arbitration advantage over OS scheduler latency". The HWTD V1 page says sub-100 ns too. Keep the figure as V1 states it; do not restate it as an OS-scheduler number (see the HWTD latency note in coordinator-mistakes item 9).
5. **Is GMM the right model class at 88 TOPS?** V1 pairs 88 TOPS with GMM keyword detection. GMM is cheap; the 88 TOPS is for the larger co-pilot and presence models. Not a conflict, but the V2 page must say which workload uses which.

## 3. V2 proposals (PROPOSED, product voice, figures attached)

### P1. Efficiency at the stated peak
- 88 TOPS at <1.4 W peak gives about 63 TOPS/W peak. This is a V1-consistent number; keep it.
- Idle below 0.3 W (V1). Proposed: a standby floor of under 50 mW for the always-on keyword and presence path only (the rest of the NPU power-gated). Keeps the 0.3 W figure as the whole-tile idle.

### P2. Always-on keyword path, sized
- Keyword model budget proposed at 1 M parameters, INT8. Ops per 10 ms frame about 2 MOP. At 88 TOPS the ideal compute time is about 23 ns per frame, so the tile spends almost all its idle time power-gated. Real time is set by weight fetch and the mic front end, not MACs.
- Latency from mic sample to wake signal: under 100 ms (V1 SONAR and wake figures are both under 100 ms; keep consistent).

### P3. HWTD co-pilot model, sized
- Co-pilot model proposed at 2 M parameters, INT8, about 4 MOP per prediction.
- Ideal compute time at 88 TOPS: about 45 ns. With weight fetch from on-tile SRAM, a prediction is proposed to land within the V1 "sub-100ns" window only if the weights are on-tile. Coordinator to confirm the on-tile SRAM size (not stated in V1).
- Benefit to HWTD: predictions are advisory; HWTD still decides and gates (HWTD gates everything).

### P4. Presence (SONAR) at low power
- V1: about 3 m range, under 100 ms wake, Doppler analysis.
- Proposed: a duty-cycled presence scan at 1 Hz for dimming, raising to 10 Hz within 1 s of a movement event. Average power is set by the duty cycle; coordinator to supply the WiFi front-end power figure (not in V1).

### P5. Scalable cores principle
- Eventide core principle: "scalability through cores". The LPNPU is one core; proposed as 4 identical always-on micro-cores of 22 TOPS each, sharing the 88 TOPS total. A single micro-core runs keyword detection while others stay gated. This lets HWTD add more always-on work by waking another micro-core, not by widening one block.
- Figures are the split, not new TOPS.

### P6. Hero line (withdrawn)
- Hero line withdrawn: by the project's order rule, a hero line is written only after the tile's specs are locked by Francis. The V1 identity lines in section 1 stay as the reference.

## 4. Boundary with GNA and HNPU
- LPNPU owns: SONAR presence, the HWTD co-pilot, system intelligence, and wake-on-voice unless the coordinator gives it to GNA.
- GNA owns: audio-path DSP (noise suppression, speaker ID, acoustic context). Wake-on-voice ownership is an open question (section 2, item 1).
- HNPU owns: large inference. Escalation is set by HWTD, as V1 states.

## 5. Open items and questions for the coordinator
1. Who owns wake-on-voice and noise suppression: LPNPU or GNA? V1 lists both.
2. Typical LPNPU power figure for the page: idle, continuous, or peak?
3. On-tile SRAM size for the co-pilot model (P3). Not in V1.
4. WiFi front-end power for SONAR (P4). Not in V1.
5. Confirm the 4 × 22 TOPS micro-core split (P5) as a design choice, or keep one block.
6. Area: V1 gives no LPNPU area. Not proposed here.

## 6. Round 1 rulings (coordinator, Dec 17) and area estimate

Rulings:
- Wake-on-voice and noise suppression: logged as an ownership question for Francis. Both tiles can run it under HWTD; the owner is not decided here.
- Idle vs continuous power (section 2, item 3): logged for Francis as a V1-vs-V1 wording question.

Area estimate (ESTIMATE, not precedent): at the same assumed density as the HNPU (about 4 TOPS/mm² INT2-equivalent for the array, with local SRAM), 88 TOPS gives about 20 to 30 mm² including its on-tile SRAM. Coordinator to replace with a precedent.

Withdrawn in round 2: the X9 floorplan model gives 4.0 mm² on 06E. See ROUND2.md §0.
