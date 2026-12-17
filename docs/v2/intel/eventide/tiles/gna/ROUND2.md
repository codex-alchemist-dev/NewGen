# GNA 5.0 — V2 round 2: more technology, harder numbers

Status: PROPOSED, docs only, nothing decided. Follows V1: GNA 5.0 stays "The Engine That Never Sleeps", the ultra-low-power audio co-processor for Klangkerne, on Intel 14A-E, under 1 mW idle, 45 mW max active (V1 page). Round 1 recorded it as its own 14A-E tile with a direct path to Klangkerne (proposed). Every item adds to that.

**Superseded figures (round 10 audit).** Later rounds replace these; use the newer figure:
- §0 8.7 mm²: recommended cut to about 2.6 mm²; compute-in-memory would come out of the freed space (`../hnpu/ROUND7-70B-TTFT.md` §3).
- §2 resident models → 2 MB set with a 1.6M INT4 noise model (`ROUND3.md` §1).
Read before writing: round 1 (`README.md`), 14A-E tech roster (`nodes/14A-E/tech-roster.md`), X9 floorplan model.

## 0. Correction to round 1 (area) and a new flag

- Round 1's 1–3 mm² estimate is withdrawn. The X9 floorplan model sizes GNA at **8.7 mm² on 14A-E** (8 mm² of accelerator logic at an N3B anchor plus 2 MB of SRAM, ×1.1).
- Flag: that is **larger than the HNPU's 7.1 mm²**, for a 45 mW audio engine. Either the floorplan input is oversized, or GNA has room for far more capability than V1 claims. This round takes the second reading and uses the area (§1). The coordinator may prefer to shrink the model input instead; that only frees space in the layout.
- Already in V2 on 14A-E for GNA (not re-proposed): MIM capacitors and varactors, electrostatic isolation for analog, SoundWire I3S, and the microphone ADCs (14A-E roster). The roster also maps V1 "Wake-on-Voice" to GNA 5.0.

## 1. Charge-domain compute-in-memory macros

14A-E is the analog-friendly node, with dense MIM capacitors already on the roster. Proposed: GNA's DNN path moves into **charge-domain SRAM compute-in-memory** macros, where the multiply-accumulate happens as charge sharing on capacitors inside the SRAM array. Based on the Princeton and EnCharge line of charge-domain CIM.
- Proposed: **about 44 TOPS/W INT8** at the macro.
- At V1's 45 mW max active: **about 2 TOPS INT8**. Round 1 proposed 0.5 TOPS; this raises it 4×.
- Four macros of 0.5 TOPS each, so HWTD can gate them one by one (scalable cores principle).
- The GMM and 1D/2D convolution paths from V1 stay; CIM is added under the DNN path.

## 2. Always-on audio, sized at the new efficiency

| Task | Model (proposed) | Rate | Compute | Compute power |
|---|---|---|---|---|
| Wake-word | 300k params, INT8 | every 10 ms | 0.06 GOP/s | about 1.4 µW |
| Neural noise suppression | 2M params, INT4 | every 2 ms (500 fps) | 2 GOP/s | about 45 µW |
| Command recognition | 4M params, INT4 | every 40 ms | 0.2 GOP/s | about 5 µW |

- All three fit the 2 MB SRAM together (0.3 + 1.0 + 2.0 MB is 3.3 MB at the stated precisions, so command recognition needs INT2 at 1 MB, or the SRAM grows to 4 MB; coordinator to choose).
- Command recognition covers the hub's V1 line "GNA handles always-on speech recognition". Full dictation is handed off by HWTD to the LPNPU or HNPU.

## 3. Latency targets

- **Noise suppression, mic to speaker: under 5 ms** end to end, with 2 ms frames and one frame of look-ahead. Fast enough for hearing pass-through and calls.
- **Wake-word decision: under 50 ms** after the keyword ends.
- **Speaker ID: under 200 ms** from the start of speech.
- These are targets, sized against the compute above. The audio-path ADC and Klangkerne output delays are not yet stated in V1.

## 4. Power, where it really goes

Compute is now microwatts, so the real cost is the microphones and memory.
- Microphone ADCs: about 0.2 mW per channel is typical for low-power audio sigma-delta converters. One mic for wake-word, four for beamforming.
- SRAM leakage: 2 MB at an assumed 50 pA per bit at 0.5 V is about 0.4 mW.
- **Idle (one mic, wake-word only): about 0.6–0.8 mW**, which keeps V1's "<1 mW".
- **Typical always-listening (four mics, wake-word plus noise suppression): about 1.5–2 mW.**
- V1's 45 mW max stays the ceiling. This also bears on the round-1 conflict with the SKU generator's "under 100 mW typical": the computed typical is far lower than either.

## 5. Escalation ladder with GNA as level 0 (proposed addition to V1's three levels)

V1 lists three levels (LPNPU, HNPU, GPU XMX5). Proposed: GNA as **Level 0** for audio only, below the LPNPU.

| Level | Tile | Power range | Example |
|---|---|---|---|
| 0 (proposed) | GNA 5.0 | under 1 mW to 45 mW | wake-word, noise, commands |
| 1 | LPNPU | under 5 mW to 1.4 W | presence, co-pilot, dictation |
| 2 | HNPU | 0.7 W to 14 W | LLMs, XeSS |
| 3 | GPU XMX5 | unrestricted | large batch |

This is an addition to V1's escalation model, so it is flagged for Francis.

## 6. Hero line (withdrawn)
- Hero line withdrawn: by the project's order rule, a hero line is written only after the tile's specs are locked by Francis. The V1 identity lines in README.md section 1 stay as the reference.

## 7. Questions for the coordinator
1. GNA area: keep the 8.7 mm² floorplan figure and use it (§1), or shrink the input?
2. Charge-domain CIM on 14A-E: approve as a GNA technology?
3. SRAM: 2 MB with INT2 command model, or 4 MB?
4. GNA as Level 0 in the escalation ladder: put to Francis?
5. 14A-E SRAM leakage figure, to firm up the idle number.
