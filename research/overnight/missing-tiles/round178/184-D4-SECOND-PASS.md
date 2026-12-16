# Round 178: D4 second pass (luminance-only perceptual budgeting on the NPU)

> **Update (round 229):** Third pass: Eventide panels are XCD-LED (V1): RGB and MCY backlights with independent 128×64 zones, "zone gating is power management only". D4 dims zones; both layers' zones must scale equally (Puretone). Rank 26 unchanged (round229/253).

Research only; everything here is proposed. Francis decides. D4 is rank 26 (value 1.33, confidence 0.5, status N).

D4 reuses V1's LPNPU saliency map, which today feeds Elementalist VRS 3.0 ("Saliency- and motion-aware, on existing hardware"). It uses that map to dim luminance outside the region being read. It is luminance only, so there are **no hue moves** and it is Puretone-safe. It is opt-in, and off in viewfinder, creator/reference and HDR-mastering modes.

First audit: r122 (round122/127), which found that DPST 8.0 / OPST 1.1 already cover *global* adaptive luminance, so D4's new part is *spatial*. Numbers re-checked across r24, r36 and r122.

## V1 check (first)
- r122's grep stands. V1 has no DPST, OPST or content-adaptive luminance. "Dimmed" appears only in the fixed SKU battery-floor rows. The LPNPU saliency model exists for VRS 3.0 (Elementalist page).
- An extension, not a re-proposal.

## A/S numbers still open
| # | Number | Label after r122 | Status |
|---|---|---|---|
| 1 | **5-10 % luminance saving taken (from the r24 "10-25 %" literature figure, not re-fetched)** | A | **Weakest: checked this round** |
| 2 | LPNPU map cost mW-class in desktop use | A | Kept |

## Weakest number: how much spatial dimming goes unnoticed
- **Peripheral dimming is published and measured:**
  - IEEE Access (2020), "Peripheral Dimming: A New Low-Power Technology for OLED Display Based on Gaze Tracking": up to **34.4 %** OLED power saving. A 2AFC user study swept 0.1-1.0 %/degree.
  - MDPI *Electronics* 10(16):1896 (2021): the noticeability threshold (75 % of observers detect it) is **0.39 %/degree of eccentricity, range 0.3-0.5**. It does not depend significantly on gaze position or image brightness. It averages **11.5 %** (rounded to 12-14 %) on a wide-field VR geometry. The caveat is that it was measured on a 24″ LCD with greyscale images.
- **Applied to an Eventide laptop** (round178 calc: 16:10 34.5 × 21.6 cm panel at 50 cm):

| Reading point | Mean dimming at 0.3 / 0.39 / 0.5 %/deg | Max dimming at 0.39 %/deg | Mean eccentricity |
|---|---|---|---|
| Centre | **3.7 / 4.8 / 6.1 %** | 8.6 % | 12.3° |
| Upper-left (reading) | 4.6 / 6.0 / 7.7 % | — | 15.3° |

- A laptop's field of view is far smaller than VR's, so the grounded figure is **~4-6 % mean luminance**, at or just under the detection threshold. The VR studies' 11-14 % and 34 % do not carry over to a laptop.
- **Result:** #1 becomes **G-anchored ~4-6 %** at the edge of perception. That is the low end of r122's 5-10 %. D4 has **no eye tracker** on laptops (it uses saliency), so it should stay *below* the 0.3 %/deg lower bound, which gives ~3-4 % in practice.
- **Puretone check:** scaling Y with radius at fixed chromaticity moves no hue (G, by definition). The dim ramp is smooth (%/degree), so there are no visible bands.
- **Trade-off up front:** the gain is small on laptops (~3-4 % of panel luminance energy). It is larger on wide-field devices. D4's best home is therefore **Sony CRT-VR-class headsets and large monitors**, but CRT-VR has its own foveation canon, so this is not proposed there. On laptops D4 is a minor opt-in.

## Verdict
- Confidence stays 0.5 and value 1.33, rank 26. The saving is now grounded at ~3-6 % for a laptop field of view. Proposed rule: ramp ≤0.3 %/deg without an eye tracker.
- Re-rank considered and not taken: impact 2.0 already assumed the low end, and the wide-field upside stays.
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- IEEE Access (Jan 2020), "Peripheral Dimming … Based on Gaze Tracking": https://doaj.org/article/c52f3ddf76ec47509307b943226319b3 (fetched abstract; up to 34.4 %, 2AFC, 0.1-1.0 %/deg).
- MDPI Electronics 10(16):1896 (2021): https://mdpi.com/2079-9292/10/16/1896 (fetched; threshold 0.39 %/deg (0.3-0.5), 11.5 % mean, gaze and brightness independent; 24″ LCD greyscale caveat).
- DPST/OPST names (via r122).
