REJECTED pitch (Francis, Dec 18): combined-thread report, superseded by the per-tile V2 report.

# MFX QuickSync Low-Power · V2 report

Status: **complete V2 report, PROPOSED throughout.** Questions that are not node decisions are settled with a default, marked "default (proposed)", and listed for Francis's morning review. One node question (M3, decode lanes on 06E) stays open for him; the default keeps 14A-E. Working rounds: `README.md` (rounds 1–2), `ROUND3-DECODE.md`, `ROUND4-MX2-SIZING.md`, `ROUND5-4K60-CUT.md`.

## 1. V1 identity and framing (verbatim, kept)

Read in full: `Tile/MFX`. Read in context: hub (`Intel/Eventide/index.html`, "Media & Codec Tiles" and "Tile Mosaic"), `Tile/BionzXR`, `Tile/IPU`, `Family/CoreI500`, `Family/CoreUltra500`, `Family/Core500`, `Family/Atom500`, all `SKU/*` MFX blocks (107 pages, read this round).

Headline and identity (keep these words on any future page):
- "Streaming Without the Tax."
- "The always-on decode engine that handles the routine — so BionzXR stays free for the extraordinary."
- "It's not a compromise; it's a partition: let each tile do what it was built for."
- Hub: "Always-on low-power decode for streaming, playback, and background media tasks."
- Hub: "Offloads BionzXR from routine decode work, freeing the full codec engine for encode and capture pipelines."

Stats (V1): "−35% Power vs PTL"; "AV2 Decode Ready"; "14A-E Process Node"; "Decode-First Design Philosophy".

Power (V1):
- Table: "Typical Power 0.8–1.2W (streaming)"; "Thermal Design: Low-power, passive-friendly".
- "MFX QuickSync Low-Power on 14A-E delivers up to 35% lower power consumption than Panther Lake's previous-gen QuickSync".
- Chart: "1.85W PTL QuickSync (Previous Generation)", "1.2W MFX QuickSync LP (Intel 14A-E)", "1.15W BionzXR (Decode)".

Decode codec table (V1, the MFX page):
- H.264 4K 60 fps 0.6 W; H.265 8K 60 fps 0.8 W; AV1 8K 120 fps 1.0 W; AV2 8K 120 fps 1.2 W; VP9 4K 60 fps 0.7 W.
- Header table: "Max Resolution: 8K @ 60fps"; "Encode (Fallback): H.264, H.265 (Limited)".

Use-case claims (V1): "Netflix, YouTube, Disney+ ... run at native resolution with minimal power draw." "→ Battery life +15–20%." "→ Thermal headroom for encoding." "→ Stable frame rates, zero stutter."

Hub decode and encode lists (V1): Decode "AV2, AV1, H.266/VVC, H.265, H.264, VP9, VP8"; Encode (limited) "H.265, AV1, H.264".

SKU blocks (V1, all 107 SKUs): "Function: Low-power decode". Core i500 family text: "2DKanvas, MFX QuickSync, IPU camera pipeline".

## 2. What V2 does to the tile

V2 keeps "Streaming Without the Tax." and the partition: MFX takes routine decode, and BionzXR stays free for encode and capture. V2 adds three things:
- energy per pixel for every codec;
- a lane structure that scales by count;
- light-load figures that make 4K streaming a tens-of-milliwatts job.

HWTD gates every feature, using lane stall counters (MX-5).

## 3. V2 spec sheet (V1 vs V2)

| Spec | V1 | V2 (proposed) | Basis |
|---|---|---|---|
| Node | 14A-E, "LP Island" | 14A-E, label kept (coordinator ruling) | V1 |
| Top tier | "8K @ 60fps" header; AV1/AV2 8K120 in the codec table | **8K120 for AV1/AV2, 8K60 for H.265/VVC** (default); 8K240 or 16K60 as options (MX-9) | V1 codec table |
| Energy per pixel | watts per codec | AV1 0.25, AV2 0.30, H.265 0.40, H.264 1.21, VP9 1.41 nJ/px (MX-1) | V1 watts ÷ pixel rate |
| Lanes | — | 8 identical lanes at 0.5 Gpx/s (MX-4) | 4.0 ≥ 3.98 Gpx/s |
| 4K60 AV1, light load | — | **93 mW** at 0.65 V (M1, default); 45 mW to the ISSCC 2021 precedent (M2, option) | E ∝ V²; 0.12 nJ/px at 5 nm |
| Reference frames | — | In Kache, compressed: 5.7 mW at 4K60 (M4) | 3.0 GB/s on ZAM would be 29 mW |
| AV2 vs AV1 | "Future codec, advanced compression" | +20% decode energy per pixel for 22.8–29.8% fewer bits (MX-10) | arXiv 2605.15800 |
| Decode list | Page lacks VVC and VP8 (the hub has them) | VVC 8K60 0.8 W, VP8 4K60 0.7 W (MX-8) | Ruled: added |
| Typical power | "0.8–1.2W (streaming)" | Labelled as the 8K case; 4K60 AV1 at 0.12 W (V1 rate) or 93 mW (M1) | Conflict 9 |
| Battery | "+15–20%" | "0.65 W less decode power; +15% battery life at a 5 W streaming platform" (MX-6) | ΔP vs PTL QuickSync |
| Latency | — | ≤ one frame (8.3 ms at 120 fps) (MX-7) | Bound |

## 4. V2 technologies (all PROPOSED)

| ID | Technology | Figures | Status |
|---|---|---|---|
| MX-1 | nJ/px per codec on the page | Table above | Default (proposed) |
| MX-2 | AV2 at AV1's energy per pixel | Needs −16.7%; wide-slow lanes only (10 × 0.4 Gpx/s, V × 0.913, +25% lane area) | Default (proposed): option A, keep 1.2 W + HWTD DVFS (coordinator); 1.0 W as option B |
| MX-3 | Concurrent-stream budget | 4 × 1080p60 + 1 × 4K60 HEVC = 1.0 Gpx/s, 0.40 W | Default (proposed) |
| MX-4 | Eight identical lanes | 0.5 Gpx/s each | Default (proposed) |
| MX-5 | Lane stall counters to HWTD | Counter logic only | Default (proposed) |
| MX-6 | Computed battery line | +15% at 5 W, +28% at 3 W, +48% at 2 W | Default (proposed) |
| MX-7 | Latency bound | ≤ one frame | Default (proposed) |
| MX-8 | VVC and VP8 | 0.8 W / 0.7 W (neighbouring V1 rows) | Ruled |
| MX-9 | Higher top tier | A 8K120 (kept); B 8K240 / C 16K60 at 2.0 W AV1, 2.4 W AV2, 16 lanes | Options |
| MX-10 to MX-12 | AV2 trade, bitstream traffic, chain latency | See spec sheet | Addition |
| M1 | Light-load point at 0.65 V | 4K60 AV1 124 → 93 mW | Default (proposed); no V1 change |
| M2 | Decode lanes to the 2021 precedent | 45 mW at 4K60; 8K120 AV1 peak becomes ≈0.48 W | Option (V1 spec change, lower) |
| M3 | Decode lanes on 06E at 0.30 V | 23 mW at 4K60 | Node decision: Francis |
| M4 | Kache-resident, compressed references | 29 mW (ZAM) → 5.7 mW | Default (proposed) |

## 5. Power sheet (AV1 unless stated)

| Case | Pixel rate | V1 rate (0.25 nJ/px) | V2 default (M1 + M4) | M2 option | M3 option |
|---|---|---|---|---|---|
| 1080p30 (call receive) | 62 Mpx/s | 16 mW | 12 mW + refs | 6 mW | 3 mW |
| 4K60 | 0.50 Gpx/s | 124 mW | **93 + 5.7 mW** | 45 mW | 23 mW |
| 8K60 | 1.99 Gpx/s | 0.50 W | 0.37 W | 0.18 W | 0.09 W |
| 8K120 | 3.98 Gpx/s | 1.0 W (V1) | 1.0 W peak (V1) | 0.48 W | — |

Families ledger effect (4K video, 16"/70 Wh): the MFX line goes from 124 mW to about 99 mW with the default, or 51 mW with M2.

## 6. V1 conflicts and the defaults taken

| # | Conflict | Default (proposed) |
|---|---|---|
| 1 | "LP Island" on a 14A-E tile | Kept (ruling) |
| 2 | Header 8K60 vs codec table 8K120 | 8K120 for AV1/AV2, 8K60 for HEVC/VVC |
| 3 | Hub decode list (VVC, VP8) vs page | Added (MX-8) |
| 4 | Hub encode list ("H.265, AV1, H.264") vs page ("H.264, H.265 (Limited)") | Page wins; AV1 encode belongs to BionzXR |
| 5 | Battery "+15–20%" | MX-6 |
| 6 | "Up to 35%" vs Intel's 14A-vs-18A 35% | Kept apart by wording |
| 7 | AV2 costs more per pixel than AV1 | Stated as a trade (MX-10) |
| 8 | Hub "~35% lower power than BionzXR" vs page "efficiency parity with BionzXR decode" | Compare against PTL QuickSync, as the page does |
| 9 | "Typical Power 0.8–1.2W (streaming)" | Labelled as the 8K case, with the 4K60 figure added |

## 7. Morning list for Francis (work continues on the defaults)
1. **M3, node:** decode lanes on 06E (23 mW at 4K60), following the IPU's move. The default keeps 14A-E.
2. M2: lower the AV1 8K120 peak to about 0.48 W, to the 2021 precedent.
3. MX-2 option B: AV2 at 1.0 W, at +25% lane area.
4. MX-9: the top tier (B 8K240 or C 16K60).
5. The wording of conflicts 2, 8 and 9 and MX-6.

## 8. Open figures
- The 0.75 V reference behind M1 and M2.
- Reference reads at 2× the frame; the −40% from reference compression.
- VVC and VP8 power (neighbouring rows).
- Equal capacitance on 06E and 14A-E (M3).

## Sources
- V1: `Intel/Eventide/Tile/MFX`, hub, families, 107 SKU MFX blocks.
- ISSCC 2021 paper 4.8, "An Area and Energy Efficient 0.12nJ/Pixel 8K 30fps AV1 Video Decoder in 5nm CMOS Process"; [MIT 4K HEVC decoder](https://mtlsites.mit.edu/annual_reports/2013/people/mehul-tikekar); [arXiv 2402.09001](https://arxiv.org/abs/2402.09001); [arXiv 2605.15800](https://arxiv.org/abs/2605.15800).
- V2: 14A-E ELECTRICAL.md (0.65–0.75 V); 06E ELECTRICAL.md; families ACTIVE-LEDGER.md.
