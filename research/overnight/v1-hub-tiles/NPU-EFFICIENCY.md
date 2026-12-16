# V1 NPU efficiency (TOPS/W by precision) vs real NPUs (reference only)

This is overnight research, not V2. It builds on [COMPETITOR-2028](COMPETITOR-2028.md) row 4 (HNPU INT8 120 = 1.5× the X2 Elite's 80) and row 16 (LPNPU unique), [OVERVIEW-TOKENS](OVERVIEW-TOKENS.md) (LPNPU 63 TOPS/W) and [SPECULATION-LOOP-2](SPECULATION-LOOP-2.md) §10. Here everything is per watt and per precision. Nothing here is a decision.

## V1's own TOPS/W

| Engine | V1 TOPS (precision) | V1 power | TOPS/W |
|---|---|---|---|
| HNPU, turbo | 256 (INT2) / 180 (INT4) / **120 (INT8)** / 64 (FP16) | "~12–14 W turbo" | INT2 18–21 · INT4 13–15 · **INT8 8.6–10** · FP16 4.6–5.3 |
| HNPU, sustained | same peaks (V1 doesn't say whether sustained TOPS are lower) | "~6–8 W sustained" | up to INT8 15–20 *if* peak TOPS held at sustained power. V1 doesn't say |
| LPNPU | 88 (**precision not stated** for the 88; modes INT4/INT8/FP8/BF16) | "<1.4W at full TOPS" | **≥63** (at whichever precision the 88 is) |
| GNA | no TOPS stated | 45 mW active | — |

## Real references (web-checked)
- **Peak NPU TOPS (INT8, vendor):** X2 Elite 80, Ryzen AI 9 HX 375 55, Core Ultra 9 288V (Lunar Lake NPU4) 48, Apple M4 38 ([Digit, citing Qualcomm](https://www.digit.in/features/general/npu-to-power-snapdragon-x2-elite-beats-intel-amd-apple-chips-says-qualcomm.html)).
- **No vendor publishes NPU watts or TOPS/W for these parts.** The only public efficiency comparison is relative: Qualcomm's Procyon score-per-watt puts the X2 Elite Extreme at 3.8× and the 288V at 2.1× against a 285H baseline (Qualcomm's own testing, unverified by Digit).
- **Silicon macros:** an ISSCC 2026 16 nm digital SRAM CIM macro reached **62.84 TOPS/W at 8b×8b** (SPECULATION-LOOP-2 §10). That is macro-level, without the system overhead.

## Findings (reference only)
1. **HNPU at 8.6–10 INT8 TOPS/W (turbo) is a believable product figure.** It sits well under macro-level CIM (~63) and in the range a 2028 NPU on a leading node could reach at system level. V1 is not over-claiming here.
2. **LPNPU at ≥63 TOPS/W is right at the 2026 macro frontier, but as a whole engine.** It reads fairly if the 88 TOPS is **INT4** (one step coarser than the macro's 8-bit). At INT8 it would be a system-level number equal to today's best macro. The missing precision label decides how bold it is. This is the same precision issue as COMPETITOR-CLAIMS / RESOLUTION-OPTIONS §3.
3. **HNPU sustained vs turbo:** V1 gives one TOPS set and two power levels. If the peak TOPS hold at 6–8 W, INT8 efficiency would be 15–20 TOPS/W, which is a different claim. A "sustained TOPS" line would settle it.
4. **GNA has no TOPS figure.** That suits its framing as an audio DSP path (45 mW). No action is suggested.
5. **Real NPU watts are not public,** so a like-for-like TOPS/W lead over real NPUs can't be stated with a source today. The fair comparisons are peak INT8 (HNPU 120 vs X2 Elite 80 = 1.5×) and macro-level TOPS/W.

Candidate open item for Francis, folded into the existing precision question rather than added as a new one: label the LPNPU 88 TOPS precision, and say whether HNPU TOPS hold at sustained power.
