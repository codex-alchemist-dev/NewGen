# Round 122: D4 assumption audit (luminance-only perceptual budgeting on the NPU)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: D4 (round24/36 line 22): HNPU/LPNPU saliency map scales luminance down outside the area being read, luminance only (no hue moves, Puretone-safe), opt-in, off in viewfinder and creator/reference modes.
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- Grep of Intel/Eventide/** and Sony/** for DPST, OPST, saliency, dimming, perceptual, tone-map:
  - **No DPST/OPST or content-adaptive display luminance in V1.** G.
  - "dimmed" appears only in the battery floor rows on SKU pages ("LP Island only ... screen dimmed"): a fixed state, not a saliency-driven one. G.
  - **V1 already has an LPNPU saliency model**: Elementalist page, VRS 3.0 "selected by the LPNPU co-pilot's predictive model ... Saliency- and motion-aware, on existing hardware." G.
- Consequence: D4 is an **extension**: reuse V1's existing LPNPU saliency map (today feeding VRS) as a second consumer, the display pipe. No new model, no new tile. Not a re-proposal.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| Intel Core Series 3 (Panther Lake) lists DPST 8.0 and OLED Power Saving Technology (OPST) 1.1 among display power-saving technologies | G (names only; bodies not loaded) | edc.intel.com Core Series 3 datasheet, Display Power Savings Technologies |
| DPST lowers LCD backlight while boosting pixel values so content looks the same | G (summary) | Wikipedia, Intel Display Power Saving Technology |
| DPST visibly "constantly changes brightness" for some users; OEMs ship a toggle | G | Dell KB 000135009 |
| Perceptually lossless savings ~10-25 % in user studies on phone content | A (round24 literature figure; not re-fetched) | round24 |

**Consequence:** global content-adaptive luminance (DPST/OPST) is real and shipping. D4's only new part is **spatial**: dim outside the saliency region. The real-world precedent also shows the main risk: visible brightness pumping.

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| 5-10 % luminance saving taken (low end of 10-25 %) | A | Conservative vs literature; increment over OPST is smaller, ~half (A) |
| Luminance-only scaling keeps chromaticity, so Puretone holds | G (definition) | Scaling Y at fixed xy moves no hue; must not clip a primary into a neighbour |
| Runs on 95 % of screen-on time not blanked by C10 | A | From round24 model |
| NPU cost negligible because the map already exists for VRS | A | True only while the GPU is rendering; in reading/desktop use the map must run anyway (LPNPU, ~mW class, A) |

## 4. Trade-offs (up front)
- Visible pumping (the DPST complaint) is the main risk; needs slow temporal filtering and a user opt-in, as round24 already said. G (precedent).
- Saliency errors dim what the user is actually reading. A.
- Incremental gain over a V2 OPST-class global stage is smaller than round24 assumed. A.
- Must stay off in camera viewfinder, creator/reference and HDR-mastering modes. G (round24 rule).

## 5. Ranking
Kept at **1.33** (rank 27). Precedent raises confidence that the effect is real, but OPST/DPST cut D4's unique increment; the two cancel. No change to rank_all.py.

## 6. What would have to come true
1. Francis wants an OPST/DPST-class global stage named in V2 at all (V1 names none). Open.
2. The V1 VRS saliency map is usable at display resolution and cadence. S.
3. Opt-in UX tests show no visible pumping at 5-10 %. A.

> **Update (round 178):** The saving is now grounded. The peripheral-dimming threshold is 0.39 %/deg (0.3-0.5) (MDPI 2021). On a laptop field of view that gives ~4-6 % mean luminance (~3-4 % below the lower bound, which is needed without an eye tracker). The VR studies' 11-34 % does not transfer to laptops. Value kept. See round178/184.
