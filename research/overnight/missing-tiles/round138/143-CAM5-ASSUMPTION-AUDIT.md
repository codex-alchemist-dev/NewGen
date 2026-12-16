# Round 138: CAM5 assumption audit (per-pixel night-video denoise)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: CAM5 (round8/17 line 41; looped in round 41, N -> E), rank 47: a per-pixel neural denoise stage for low-light video, 10-25 TOPS at 4K60 (20-50 kOP/px, A). Morning Q7: run it on the IPU's neural fabric (default) or stream through the LPNPU?
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- Tile/IPU: "Per-Scene Denoising — AI evaluates per-frame noise characteristics (chroma vs. luminance, thermal vs. shot noise). Multi-band NR"; stage 4 "Multi-Band Noise Reduction — Wavelet and frequency-domain denoising; spatial-spectral filtering tuned per Sony sensor profile". G (verbatim).
- Tile/IPU: "Within 40ms of sensor readout, the LPNPU classifies ..."; "The AI models are burned into the IPU's on-die neural compute fabric at manufacture; Sony and Intel co-optimize these models annually". G (verbatim).
- No per-pixel neural video denoise and no "night video" mode in V1. G.
- Consequence: V1's AI **steers** a classic NR; CAM5 adds a per-pixel neural stage. The IPU's own "on-die neural compute fabric" is V1's natural home for it (option A). Extension. G.

## 2. Arithmetic re-checked (round 41)
- 4K60 = 3840 x 2160 x 60 = 497.7 Mpx/s. At 20 / 50 kOP/px: **9.95 / 24.9 TOPS** = 11 / 28 % of V1's 88 TOPS LPNPU, ~0.16 / 0.40 W at V1's 63 TOPS/W. G (arithmetic) on A kOP/px.
- **Correction (new):** those percentages use **peak** TOPS. Real conv-net utilization on NPUs is often ~50 % (A), so effective LPNPU load is **~23-57 %**. That makes option B (LPNPU) collide with V1's always-on LPNPU jobs (wake-on-voice, SONAR, Thread Director co-pilot). Strengthens the round-41 default: **IPU neural fabric**. A.
- Latency: one pipelined frame 16.7 ms within V1's 40 ms path if classic stages stay < ~23 ms. G (arithmetic) / A (stage budget).

## 3. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| Google Night Sight Video: Tensor does on-device processing and denoising, but **Video Boost sends the video to the cloud** (HDR+ removes graininess), taking "a few minutes to a few hours" | G | Google Store, Night Sight Video |
| Snapdragon 8 Elite Gen 5 lists **"ultra-low-light 4K60 capture"** and **"4K30 AI noise reduction"** on device | G | Qualcomm product brief (fetched in round 135) |
| Tile-tech I4 (learned demosaic + denoise) covers **stills only** | G (round 41) | tile-tech |

**Consequence:** on-device AI video NR is shipping at 4K30 (Qualcomm); Google still offloads its best night video to the cloud. CAM5 at **4K60 on-device** is at the frontier: real but aggressive. A 4K30 first target is grounded.

## 4. Trade-offs (up front)
- Option A (IPU fabric): V1 puts IPU 8.2 on 14A-E, but the approved node move (Dec 15 card) put **IPU on 06E beside BionzXR**, which suits neural MACs. So option A carries no 14A-E energy penalty under the approved node map. G (kept decision).
- Option B (LPNPU) collides with always-on jobs at 23-57 % effective load. A.
- Temporal neural denoise can smear fast motion; needs motion-aware gating (IPU already has optical-flow blur estimation per round 1). A.

## 5. Ranking
Kept at **0.58** (rank 47). The utilization correction raises cost for option B but not for the default (A); precedent grounds 4K30. No change to rank_all.py.

> **Update (round 193):** CVPR 2026 raw-to-raw UHD extreme-low-light (<1 lx) video denoise runs at 30 fps, <33 ms, <250 mA on mobile, grounding the 4K30 case. Raw-domain also supports the IPU-fabric default for Q7. Conf 0.7 -> 0.75, value 0.58 -> 0.62, rank unchanged. See round193/204-CAM5-SECOND-PASS.md.
