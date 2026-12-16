# Round 134: DSP3 assumption audit (display-pipe AI scaler + colour engine)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: DSP3 (round8/17 line 51), rank 42: an AI scaler + colour engine in the Display Engine so video and UI scale and colour-convert without waking BionzXR or a GPU. Small; 14A-E is fine.
Labels: G grounded (source checked), A assumption, S speculative. D1 audited in round 112; XB1 (Puretone feeder) is an M item owned by tile-tech.

## 1. V1 check (done first)
- SKU/U7-576HK: "HDR10+ Ultra, Dolby Vision 2 (via BionzXR tone-mapping)"; "Display Stream Compression VESA DSC 1.2a"; "Unified Display Engine — Any GPU tile (Elementalist, Druid ...)". G (verbatim).
- Hub: iDP 1.0 "Up to 16K@1200Hz", "Color Depth Up to 96-bit (RGB+MCY)"; display partial logic on 14A-E. Tile/Display: "MCY enables native spectral gamut expression without interpolation or metamerism artifacts". G.
- The only "scaler" hit is XeSS 5.0 ("5th-gen AI upscaler powered by HNPU XMX5"), a render-time upscaler, not a display-pipe scaler. **No display-pipe scaler, CSC matrix or LUT is named in V1.** G.
- Consequence: today, HDR tone-mapping is routed through BionzXR and scaling through XeSS/GPU; DSP3 gives the display pipe its own small path. Extension, not re-proposal. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| Intel display (Xe LPD, display ver 12/13+) has per-plane pre-CSC degamma LUT, 3x4 CTM and post-CSC gamma LUT ("super fine" segment), now exposed via the Linux plane colour pipeline API | G | intel-xe list, "Plane Color Pipeline support for Intel platforms" v5 (Jul 2025) |
| Linux has a generic DRM colour pipeline API for such hardware blocks | G (title) | kernel.org color_pipeline RFC |
| Windows Auto Color Management is "hardware accelerated system level color management", FP16 composition, needs WDDM 3.0 and Intel 12th Gen+ iGPU | G | Microsoft DirectX dev blog |
| Intel display pipes have hardware pipe/plane scalers | A (long-standing; not re-fetched) | i915 docs |

**Consequence:** the colour half of DSP3 already exists in real Intel display hardware (degamma/CTM/gamma). DSP3's new parts are (a) a 6-primary (RGB -> RGBMCY) stage and (b) an AI scaler in the pipe.

## 3. Puretone check (hard rule)
- A 3x6 CTM from RGB content to RGBMCY output is exactly where hue moves could creep in. Default coefficients must follow Puretone: each colour on the closest pure tone or fewest tones; neighbours join only above the brightness budget, symmetrically. No hue moves. G (rule) / S (coefficients).
- For native 96-bit RGB+MCY content (iDP), the stage must be bypassable (identity), so V1's "without interpolation" holds. G.

## 4. Trade-offs (up front)
- Overlap risk: XB1 (tile-tech Puretone + Skip-Scan feeder) may already own the 6-primary stage; DSP3 then shrinks to the AI scaler and HDR tone-map offload. A.
- An AI scaler in the display pipe is a small NPU-like block; on 14A-E its energy per pixel is worse than on 06E (node rule: busy logic not on 14A-E). Placement is Francis's call. A.
- Moving HDR tone-mapping off BionzXR changes a V1 statement ("via BionzXR"); propose it as an **additional low-power path** for playback, keeping BionzXR for grading/mastering. G (rule: don't imply V1 wrong).

## 5. Ranking
Kept at **0.80** (rank 42). Precedent removes risk on the colour half but also removes novelty; the AI scaler half stays A. No change to rank_all.py.

> **Update (round 189):** Sony 2026 BRAVIA "XR processing" upscales "older sources to near-4K quality" next to True RGB (per-primary) backlights. That gives the display-side AI-scaler half a NewGen-lineage precedent. No re-rank. See round189/199-DSP3-SECOND-PASS.md.
