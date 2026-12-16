# Round 139: XB2 assumption audit (display-stream AV2 encoder for XCD-LED; link question open)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: XB2 (round14/24 line 36), rank 49: a low-latency, slice-based AV2 display-stream encoder in the Display Engine that produces the stream the XCD-LED page expects. Morning Q11: "XCD-LED link: AV2 over iDP 1.0, or add eDP 2.5?"
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- Sony/XCD-LED (NewGen V1): header "AV2 / eDP2.5 / PCIe 6.0"; native "15360 x 9600 16K (16:10)"; Meridian on the panel PCB ("No discrete scaler, no external decoder ... Meridian is the display-domain counterpart to the on-die media engines"; "AV2 Decode On-die"). G (verbatim).
- Eventide Tile/Display (V1): "Unified Display Engine · Intel 14A-E"; iDP 1.0 "an evolution of the eDP standard ... over PCIe 6.0", "~768 Gbps raw PCIe bandwidth dedicated to display delivery", "16K@1200Hz", "96-bit Color Depth (MCY)"; also eDP 1.6, DP 2.1b, HDMI 2.2. G (verbatim).
- BionzXR has AV2 encode for media, not as a display-stream mode (round 14). G.
- Consequence: the two NewGen pages describe the same panel link from different sides (XCD-LED: AV2 over eDP 2.5; Eventide: uncompressed 96-bit iDP 1.0). That is a **link-alignment question for Francis**, not a flaw in either page. Not a re-proposal. G.

## 2. Arithmetic re-checked
| Quantity | Value | Label |
|---|---|---|
| One 16K frame at 30 bit | 4.42 Gb | G |
| Raw at the panel's 125 kHz input | 553 Tbps (~720:1 vs 768 Gbps) | G |
| New frames at V1's 1,200 Hz | needs **6.9:1 = 4.34 bpp** | G |
| New frames at 240 Hz | 1.4:1 | G |

## 3. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| **AV2 v1.0 specification released (late May 2026)** by AOMedia; aimed at streaming, broadcast and real-time conferencing; hardware support "likely a while away" | G | Phoronix, 31 May 2026 |
| VESA DSC 1.2a visually lossless at **3.75:1 (8 bpp) for 30-bit**; VDC-M 1.1/1.2 at **5:1 (6 bpp) for 30-bit**; validated incl. stereoscopic AR/VR content | G | VESA display compression codecs page |

## 4. New finding: where AV2 is actually needed
- Over V1's 768 Gbps iDP: **DSC carries ~650 Hz** of new 16K frames and **VDC-M ~870 Hz** (G, arithmetic on VESA ratios). Only above ~870 Hz of genuinely new content does the link need AV2-class inter-frame coding (4.34 bpp at 1,200 Hz is below VDC-M's 6 bpp floor).
- So XB2 is needed **only for the top of the range** (870-1,200 Hz new frames); everything up to ~870 Hz works with VESA codecs Eventide's display engine already speaks (V1 names DSC 1.2a). This narrows XB2 and gives Francis a cheaper fallback for Q11. G/A.

## 5. Puretone check (hard rule)
- The XCD-LED stream is 10-bit, 3-channel; Meridian splits to RGBMCY on the panel. Lossy chroma error in 3-channel space can become a **hue shift** after the 6-primary split. Any codec on this link must be visually lossless in chroma, and Meridian's split must follow Puretone (closest pure tone / fewest tones). G (rule) / S (codec tuning).

## 6. Trade-offs (up front)
- AV2 hardware is new (spec May 2026); a sub-100 µs slice encoder is S.
- Adding eDP 2.5 alongside iDP 1.0 means two panel links; aligning XCD-LED to iDP 1.0 + VDC-M would avoid XB2 below ~870 Hz. Francis's call (Q11).

## 7. Ranking
Kept at **0.50** (rank 49). AV2 is now a real spec (confidence up), but section 4 shows most of the range needs no AV2 (impact down). No change to rank_all.py.

> **Update (round 195):** The first AV2 HW IP (Chips&Media, May 2026) decodes 8K60/4K240 (~2 Gpx/s), with no encoder IP. XB2's 870-1,200 Hz band needs 128-177 Gpx/s (64-89x). Conf 0.6 -> 0.5, value 0.42, rank 49 -> 52. Q11 lean: iDP 1.0 + VDC-M. See round195/207-XB2-SECOND-PASS.md.
