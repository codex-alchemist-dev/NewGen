# Round 165: second-pass summary for ranks 11-15 (r160-r164)

Research only; everything here is proposed. Francis decides. Each item already had a first assumption audit (r101-r110). This pass rechecked the single weakest number per item against fresh evidence.

## Results
| Rank | Item | Conf before → after | Weakest number checked | Fresh source | Correction / new rule |
|---|---|---|---|---|---|
| 11 | G1 dual-frequency GNSS | 0.9 → 0.9 | GNSS + UWB area (~3-4 mm², unbounded) | Broadcom BCM4778 PB (7 nm, 2.4 × 2.7 mm package); Qualcomm X105 quad-frequency (Jun 2026) | **Area ~4.5-5.5 mm² on 14A-E** (bounded). **L6 option** (L1/L5/L6) noted |
| 12 | A2 sensor front end | 0.9 → 0.9 | Fusion power on 06E (≤~2 mW) | ST ISPU: 6-axis fusion 226 µA, events 4-27 µA | **≤~0.4 mW fusion, ~10-50 µW events**; rule: accept smart-sensor events as well as raw streams |
| 13 | A9 camera privacy engine | 0.9 → 0.9 | Secure overlay indicator (S/A) | ThinkPad X230 LED bypass (2024); Apple exclave overlay (2026); Purism Librem 16 kill switch (2026) | Upgraded to G-pattern; rules: **PSM-signed camera firmware**, optional hard-cut |
| 14 | TH4 ambient-masked fan | 0.85 → 0.85 | 3-6 dB tonal margin | ECMA-74 / ECMA-418-1 prominence (TNR 8 dB, PR 9 dB at ≥1 kHz) | **Control target = blade-pass tones stay non-prominent**; the gain depends on fan tonality |
| 15 | P1 PSM memory integrity | 0.85 → 0.85 | Area 0.1-0.2 mm² | CAST AES-GCM ASIC (7 nm: 27.6 k gates for 19.8 Gbps) | **Area ~0.01-0.05 mm²**; one F-class engine covers PSM traffic |

## Outcome
- **No confidence or rank change.** The top 10 and the brief's top 5 are unchanged, so MORNING-BRIEF and HANDOFF are untouched.
- Two areas were corrected, in opposite directions: G1 went up (to ~5 mm²) and P1 went down (to ~0.03 mm²). Neither changes cost bands.
- Three new design rules: A2 smart-sensor passthrough, A9 signed camera firmware, and the TH4 prominence target.

## New possible questions for Francis (proposed; collect with round 37 + round 149)
1. **G1:** L1+L5 or L1+L5+L6 on phone/Atom SKUs? L6 brings free decimetre-to-centimetre corrections (shipping in Qualcomm X105, 2026) for ~+0.5-1 mm².
2. **A9:** should privacy SKUs get a hard camera/mic cut switch? It adds a mechanical part to the Ceraluminesium chassis, which affects sealing and the IP rating.
3. **TH4:** should the fan carry a tonality spec (e.g. blade-pass TNR ≤ ~10 dB at the source, with Noctua-lineage blade design)? It decides whether TH4 gives +16-29 % or ~+29-45 % at 40 dBA.
- P1's MAC width (56-64 b vs 28 b) was already asked in r110. Not repeated.

## Sources
- No new sources; this collects r160-r164.
