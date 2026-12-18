# Round 8: the 1080p30 call path (IPU + BionzXR) under 30 mW (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03Z): every unapproved proposal in this file is rejected.** Francis's own decisions still stand (the IPU's move from 14A-E to 06E, Dec 15). No new rounds. See `V1-AUDIT.md` for the verbatim V1 audit and the list of places this work missed or contradicted V1.

Status: **Proposed, awaiting Francis.** Arithmetic: `round8_calc.py` (same folder).

The goal: BionzXR call encode plus the IPU call path under 30 mW, which lifts a 16" laptop's call runtime toward 80 h. Today the families ledger (round 4e) books 143 mW encode + 37 mW ISP = **180 mW**. Round 5 cut the encode to 31 mW, which makes 68 mW.

## Result

| Line | Today (ledger) | 0.25 V | 0.20 V | Route |
|---|---|---|---|---|
| Camera link receiver, 1080p30 10-bit RAW (622 Mb/s) | not booked | 3.9 mW | 3.9 mW | MIPI 100 pJ/B (IPU round 3 anchor), half on the receive side. Not booked before; added here |
| IPU ISP, call mode | 37 mW | 3.5 mW | 2.2 mW | C1 + C2 |
| LPNPU person segmentation | — | 0.05 mW | 0.05 mW | C3 |
| BionzXR encode, ROI | 143 mW | 12.4 mW | 7.9 mW | B1 + B2 (round 5) + C4 |
| **Call path total** | **180 mW** | **19.8 mW** | **14.1 mW** | **9.1× / 12.8×** |

Both voltage points clear 30 mW, with the newly booked receiver included. Without ROI encoding (C4), the 0.25 V point is 38 mW and misses the goal; the 0.20 V point is 26 mW and clears it.

## Routes (all PROPOSED)

**C1. ISP on the 06E Vmin Ladder.** E ∝ V² from an assumed 0.45 V reference: ×0.31 at 0.25 V, ×0.20 at 0.20 V. Clock check (06E Ion vs V): one 0.6 Gpx/s lane runs at about 0.18 Gpx/s at 0.25 V and 0.10 Gpx/s at 0.20 V. Both are above the 62 Mpx/s a call needs, so one lane is enough.

**C2. Call-mode ISP stage set.** 180 pJ/px at 0.45 V in place of the full 600 pJ/px (IP-10). That is front end 20, demosaic 60, light spatial denoise 50, colour and tone 50. Multi-frame HDR and the AI RAW denoise are off. Same stage set as XR passthrough (XP-3). Stage figures are assumptions.

**C3. Person segmentation on the LPNPU.** A selfie-segmentation-class model at 50 MMAC per frame (assumption), 2 ops per MAC, 15.9 fJ/op (IP-11): 48 µW at 30 fps. V1's scene AI already runs on the LPNPU beside the IPU. The mask goes straight to BionzXR's same-die table store (BX-5).

**C4. ROI encoding.** The encoder takes the mask:
- Face and shoulders (about 25% of the frame, assumption) get the full call preset.
- Background blocks skip motion search and mode decision, and are coded as skip or large blocks at a high QP offset. Their energy is set at 20% of a full block (assumption, to measure).
- Energy factor: 0.25 + 0.75 × 0.2 = **0.40**.
- Side gain: fewer uplink bits for the background, which lowers the Wi-Fi line. Not sized.

**C5. Same-die handoff.** IPU and BionzXR are both on 06E (BX-5). ISP stripes go straight to the encoder, and references stay in Kache. The ledger's 5 mW ZAM frame traffic falls to about 1 mW. This sits outside the 30 mW path; it is counted in the runtime below.

**C6. Sensor in its low-power format.** A 2 MP native webcam sensor gains nothing from binning at 1080p: 2×2 binning gives 640 × 480 (OV02C product brief). The lever is the sensor's own power. See below.

## The camera module is the real limit on the 80 h goal

The ledger books the camera module at **300 mW** (`A`, from the 3–8 nJ/px sensor anchor). A shipping 1080p laptop sensor is much lower: **OmniVision OV02C, 82.2 mW active**. The product brief does not state the mode; at 1080p60 it is an upper bound for 1080p30. The OV02E adds an always-on ultra-low-power state and an 8-bit low-power RAW format.

Call runtime, 16" (ledger round 4e system lines: panel 0.47 W, other 37 mW, 90% conversion):

| Case | Chip | Camera | 70 Wh | 99 Wh |
|---|---|---|---|---|
| Ledger today | 315 mW | 300 mW | 56 h | 79 h |
| Round 8 at 0.25 V, ledger camera | 151 mW | 300 mW | 66 h | 93 h |
| **Round 8 at 0.25 V, OV02C camera** | **151 mW** | **82 mW** | **85 h** | **120 h** |
| Round 8 at 0.20 V, OV02C camera | 145 mW | 82 mW | 86 h | 121 h |

- With the ledger's 300 mW camera, even a 0 mW media path stops at about 67 h on 70 Wh. The camera line, not the media tiles, decides whether 80 h is reached.
- With the sourced 82 mW sensor, the 16"/70 Wh call reaches **85 h**. That is about 2.2× the flagship phone's ~38 h video figure.
- Proposal to the families thread: replace the 300 mW camera assumption with the OV02C figure. That is their ledger line, so it is a request, not an edit.

## What has to come true
1. BionzXR and IPU logic hold timing on the 06E Vmin Ladder at 0.25 V (0.20 V for the deeper point).
2. Background blocks cost about 20% of a full block, and the 25% ROI holds for a typical call framing.
3. The call-mode ISP stage figures (180 pJ/px at 0.45 V) and the 0.45 V reference.
4. The sensor's 82.2 mW holds at 1080p30 in a laptop module (MIPI Tx included).

## Sources
- [OmniVision OV02C product brief](https://www.ovt.com/wp-content/uploads/2022/01/OV02C-PB-v1.0-WEB.pdf): active 82.2 mW; 2×2 binning at 640 × 480; 1080p60.
- [OmniVision OV02E product brief](https://www.ovt.com/wp-content/uploads/2023/05/OV02E-PB-v1.0-WEB.pdf): always-on ultra-low-power state; 8-bit low-power RAW.
- V2: IPU round 3 (IP-10, IP-11, MIPI anchor); BionzXR round 5 (B1, B2); BX-5; 06E ELECTRICAL.md (Ion vs V); families ACTIVE-LEDGER.md round 4e.
