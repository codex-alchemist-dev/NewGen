# IPU round 5: XR passthrough on the locked path (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03Z): every unapproved proposal in this file is rejected.** Francis's own decisions still stand (the IPU's move from 14A-E to 06E, Dec 15). No new rounds. See `V1-AUDIT.md` for the verbatim V1 audit and the list of places this work missed or contradicted V1.

Status: **Proposed, awaiting Francis.** Arithmetic: `round5_calc.py` (same folder).

Scope: an Eventide machine drives a tethered headset. The headset's passthrough cameras feed the IPU, the display tile's late-warp engine reprojects each band with the shared predicted pose (Vision/XR pitch P3, `new-pages/PITCHES.md` §9), and the frames go to the headset panels. This is Eventide tile content. It is not CRT-VR page content, which keeps passthrough and MR off the page.

## V1 basis
- IPU: "Sub-40 ms video pipeline latency"; "Live tethered 4K preview (<85 ms latency)".
- BionzXR: VRV1 "foveal compression"; VRV2 "predictive frame interpolation for head motion compensation"; "Encode latency: <6ms @ 1080p120".
- Hub: "Codec Transport VRV1 / VRV2 over iDP for >raw bandwidth resolutions".
- Hub XeLL Pro+: "hardware frame warp" that "shifts the completed frame in the direction of motion before it reaches the display".

## Inputs

| Item | Figure | Basis |
|---|---|---|
| Passthrough cameras | 2 × 3,000 × 3,000 (9 MP per eye), rolling stacked readout across the whole frame period | Assumption |
| Headset panels | 2 × 3,840 × 3,840 | Assumption |
| Stripe = warp band | 64 rows | Display D12 band height |
| Camera link | 200 Gb/s lane (IP-8); 2.4 pJ/bit per end | IP-8; camera Tx ledger round 3 |
| ISP lanes | 0.6 Gpx/s each; 4 lanes at 120 Hz, 3 at 90 Hz | IP-1/IP-12 lane rate |
| Warp look-ahead | 10% of rows (300 rows) for camera undistort, reprojection and lens pre-distortion together | Assumption; the largest open figure |
| Display tunnel, panel response | 0.1 ms each | V1 IO "<100 μs"; Druid round 5 value |
| Camera and panel | Phase-locked (the round 4 1.3 ms case) | Round 4 |

## XP-1. Photon-to-photon latency, per row (PROPOSED)

| Stage | 120 Hz | 90 Hz |
|---|---|---|
| Stripe readout (64 rows) | 0.18 ms | 0.24 ms |
| Transport to the package | 0.02 ms | 0.02 ms |
| ISP stripe | 0.16 ms | 0.21 ms |
| Warp look-ahead (300 rows) | 0.83 ms | 1.11 ms |
| Display tunnel + panel | 0.20 ms | 0.20 ms |
| **Total, camera row to panel row** | **1.39 ms** | **1.78 ms** |

- Add half the exposure. At a 4 ms indoor exposure (assumption) that is +2 ms, so about **3.4 ms at 120 Hz** and **3.8 ms at 90 Hz** photon-to-photon.
- Precedent: Apple R1 in Vision Pro, 12 ms photon-to-photon (Apple specifications). That is about 3.5× lower at 120 Hz.
- Head motion: each band is warped with the pose predicted for its own scan time. The pose is at most one band old: 0.18 ms at 120 Hz and 0.24 ms at 90 Hz (64 rows of 3,000). The predictor is the Klangkerne round 6 one (≈0.005° error at a 1.3 ms horizon), so the residual is below that.
- The warp look-ahead is now the largest line, at 60% of the total. Halving the distortion range (matched camera and display scan direction, lens-matched camera mounting) gives 0.42 / 0.56 ms. Not designed here.

## XP-2. VRV2 Transport profile for the headset link (new, PROPOSED)

- V1 sends VRV2 over iDP for resolutions beyond raw bandwidth. The full BionzXR encode costs too much for this job. At the BX-3 figure (2.3 nJ/px), 2 × 3,840² at 120 Hz (3.54 Gpx/s) costs **8.1 W**. At the round 5 Vmin point (0.455 nJ/px at 0.20 V) it is still **1.6 W**.
- Proposal: a **VRV2 Transport profile**: intra-only, band-sliced (64 rows), low complexity, in the class of DSC. Design figure 20 pJ/px (assumption; no sourced DSC encoder energy found). The latency is one band, about 0.18 ms, against V1's "<6ms" frame figure, so it stays inside V1.
- Headset link at 120 Hz: raw at 30 bpp is 106 Gb/s. At 4 pJ/bit electrical (Display D27 working figure) that is **425 mW**; with the Transport profile at 6:1, it is 71 mW link + 71 mW encode = **142 mW**; iDP-Light at 0.5 pJ/bit (D17), raw, is **53 mW** with no encode.
- The full VRV1/VRV2 encode stays for wireless headsets and recording (V1 use cases). Foveal compression there cuts the pixel rate. Not sized this round.

## XP-3. Power, Eventide side (PROPOSED estimates)

| Line | 120 Hz | 90 Hz | Basis |
|---|---|---|---|
| Camera link receiver (2.16 / 1.62 Gpx/s × 12 bit × 2.4 pJ/bit) | 62 mW | 47 mW | IP-8 |
| IPU passthrough ISP, 180 pJ/px at 0.45 V | 389 mW | 292 mW | IP-10 stages with HDR merge off and light denoise: front end 20, demosaic 60, denoise 50, colour and tone 50 (assumption) |
| Same at 0.30 V (06E Vmin, E ∝ V²) | 173 mW | 130 mW | Needs about 2.2× the lanes for the clock drop (06E Ion 28 vs 61); area not sized |
| Warp look-ahead buffer in Kache, YUV 4:2:0, write + read | 21 mW | 16 mW | Kache 0.4 pJ/bit (2DKR working figure). On-tile SRAM instead: 2.7 MB ≈ 0.57 mm² at 38.1 Mbit/mm² |
| Late warp, 10 pJ per output pixel | 35 mW | 27 mW | Assumption |
| Pose predictor (Vision/XR tile) | 0.02 mW | 0.02 mW | Pitch §9 |
| VRV2 Transport encode + 6:1 electrical link | 142 mW | 106 mW | XP-2 |
| **Total, ISP at 0.30 V** | **433 mW** | **325 mW** | |
| **Total, ISP at 0.45 V** | **649 mW** | **487 mW** | |

- With iDP-Light (D17, needs Francis) in place of the Transport profile and electrical link: 344 / 260 mW at 0.30 V.
- The ISP is the largest line. Its per-pixel stage figures are the open item.
- The camera-side transmitter (about 62 mW at 120 Hz) is on the headset, not in these totals.

## What has to come true
1. Camera and display are phase-locked (round 4 open item 3).
2. The 10% warp look-ahead holds or is cut by matched scan direction.
3. The Vision/XR tile (P3) ships the shared predicted pose per band.
4. A 20 pJ/px intra band codec holds for VRV2 Transport.
5. Francis rules on C9 (stereo 8K at 1,200 Hz). This round uses 3,840² at 90–120 Hz, which needs no C9 ruling.

## Sources
- V1: IPU, BionzXR, hub (XeLL Pro+, Codec Transport) pages.
- V2: Display D12, D17, D22, D27 (`tiles/display/README.md`); `new-pages/PITCHES.md` §9; Klangkerne round 6; IPU round 4 (`LATENCY-CAMERA-TO-DISPLAY.md`); 06E ELECTRICAL.md (Ion vs V).
- Precedent: [Apple Vision Pro specifications](https://www.apple.com/apple-vision-pro/specs) (R1, 12 ms).
