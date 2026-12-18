# Media tiles V2 summary: BionzXR, IPU 8.2, MFX (rounds 1–8)

Status: every V2 item here is **PROPOSED**. Nothing is decided until Francis rules. This is a one-sheet for the morning. The complete V2 report for each tile is `bionzxr/REPORT.md`, `ipu/REPORT.md` and `mfx/REPORT.md`. Non-node questions are settled there with proposed defaults. Working rounds live beside them.

## 1. What each tile is (V1, kept)

| Tile | V1 identity (verbatim) | Node | V2 keeps |
|---|---|---|---|
| BionzXR | "Camera-Grade. Codec-Complete." The "world's first camera-grade media engine integrated in a consumer mobile processor." | 06E | Encode owner, Sony BIONZ lineage, 8 cores on Xeon, VRV1/VRV2 |
| IPU 8.2 | "201 Megapixels. Zero Compromise." | 06E (Francis, Dec 15; V1 page says 14A-E) | 8-stage RAW ISP, Sony α / Cinema Line plug-and-play, LPNPU scene AI |
| MFX QuickSync LP | "Streaming Without the Tax." "It's not a compromise; it's a partition." | 14A-E, "LP Island" label kept | Always-on routine decode, frees BionzXR for encode |

HWTD scheduling and True Tile Power-Cut are V1 givens and are not counted as V2 work.

## 2. V1 vs V2 sheet (headline figures)

| Item | V1 | V2 proposed | Status |
|---|---|---|---|
| BionzXR efficiency unit | "1.2 mW/MHz" (no clock) | 2.3 nJ/px at the 8K240 peak (BX-3) | V1 CHANGE, unit only |
| BionzXR VRV latency, 1080p120 | VRV2 <6 ms, VRV1 <8 ms | ≤2 ms / ≤3 ms, frame-sliced (BX-2); one 64-row band, about 0.18 ms, in the Transport profile (XP-2) | V1 CHANGE, tighter |
| BionzXR sustained | 18 W peak, >30 s burst | 4.5 W at 8K60 (BX-6) | Addition |
| BionzXR 1080p30 call encode | none | 143 → **31 mW** (one core at 0.25 V, call preset) | Addition, no V1 change |
| Call path, IPU + BionzXR, 1080p30 | none | 180 → **19.8 mW** at 0.25 V, 14.1 mW at 0.20 V (Vmin ISP, call-mode stages, LPNPU segmentation, ROI encode; round 8) | Addition, no V1 change |
| BionzXR quality per bit | "World-First" AV2 | −22.8% PSNR / −27.2% VMAF BD-rate vs AV1 (BX-7) | Addition |
| IPU on-die memory | 256 MB SRAM + 1 GB eSRAM (≈151 mm² at 06E density, tile is 30 mm²) | 27 MB stripe working set; models in ZAM (IP-5, IP-7) | V1 CHANGE, area |
| IPU raw ingest | USB 3.2 tunnel, 20 Gbps (6.2 fps at 201 MP) | TB5 PCIe tunnel, 19.9 fps (IP-3); fibre dock 30 fps at 96.5 Gbps (IP-8) | V1 CHANGE + addition |
| IPU encoder | "Hardware video encode (H.265/VP9)" | Removed; BionzXR encodes (IP-6) | V1 CHANGE |
| IPU ISP energy | 8.5 W active (≈4.2 nJ/px all-in) | 600 pJ/px stage budget, 1.21 W at 2.01 Gpx/s (IP-10) | Addition |
| IPU camera-to-display, 4K120 | "Sub-40 ms video" | 1.3 ms per row phase-locked; 1.8 ms with Quick Scan (round 4) | Addition |
| XR passthrough (tethered) | none | 1.39 ms row-to-row at 120 Hz, about 3.4 ms photon-to-photon; 433 mW (XP-1, XP-3) | Addition |
| MFX AV2 8K120 decode | 1.2 W | 1.0 W (MX-2); coordinator kept option A (1.2 W) | Option for Francis |
| MFX top tier | 8K60 (header) vs 8K120 (codec table) | A keep; B 8K240; C 16K60 (MX-9) | Options for Francis |
| MFX 4K60 AV1 decode | none (0.25 nJ/px implied) | 124 → **45 mW** (M1+M2); 23 mW on 06E (M3) | V1 CHANGE (8K120 peak 1.0 → 0.48 W) / node |
| MFX typical streaming power | "Typical Power 0.8–1.2W (streaming)" | Label it the 8K case; 4K60 AV1 is 0.12 W at V1's own rate (MFX conflict 9) | V1 CHANGE, wording |
| MFX battery line | "+15–20%" | "0.65 W less decode power; +15% at a 5 W streaming platform" (MX-6) | V1 CHANGE, wording |
| MFX decode list | page lacks VVC, VP8 (hub has them) | VVC 8K60 0.8 W, VP8 4K60 0.7 W (MX-8) | Ruled: added |

## 3. Proposals by tile

**BionzXR**
- BX-1 identical cores, count-only SKU scaling (1.0 Gpx/s per core).
- BX-2 frame-sliced VRV pipeline. BX-3 nJ/px replaces mW/MHz.
- BX-4 ProRes 4444 XQ 12-bit 8K60 (needs licence basis). BX-5 same-die IPU table store (4 MB, about 0.5 mm²), which resolves the copper line.
- BX-6 sustained 8K60 at 4.5 W. BX-7 AV2 quality per bit. BX-8 preset ladder. BX-9 VRV2 over VRV1.
- Round 5: call-encode cut (one core at 0.25 V, call preset): 31 mW. Round 8: ROI encode from an LPNPU person mask (C4): 12.4 mW at 0.25 V, 7.9 mW at 0.20 V. XP-2 VRV2 Transport profile: 142 mW with the link, against 8.1 W for a full encode.

**IPU 8.2**
- IP-1 ISP lanes at 0.6 Gpx/s, count by SKU tier (1–4 lanes). IP-2 scene-AI cadence (two contexts, or every second frame).
- IP-3 TB5 ingest. IP-4 preview lane ≤40 ms. IP-5 stripe memory. IP-6 one encoder. IP-7 models in ZAM.
- IP-8 fibre-dock ingest: one 200 G wavelength. Option A dock comb, camera draw 0.23 W. Warm standby 0.67 W + TEC, warm wake 1 ms, cold start minutes.
- IP-10 ISP stage budget. IP-11 AI RAW denoise on the LPNPU, 32 pJ/px. IP-12 HDR merge, 18 stops.
- Rounds 4–5: row streaming plus Quick Scan latency. XR passthrough XP-1 and XP-3.
- Round 8: call path under 30 mW (C1–C6). The ISP runs on the Vmin with a call-mode stage set (3.5 / 2.2 mW). LPNPU segmentation is 0.05 mW. The camera link receiver (3.9 mW) is now booked. Same-die handoff to BionzXR cuts ZAM frame traffic from 5 to 1 mW. Total 19.8 mW at 0.25 V, 14.1 mW at 0.20 V.

**MFX**
- MX-1 nJ/px per codec. MX-2 AV2 at AV1 energy (sized in round 4: needs −16.7%; wide-slow lanes only, +25% lane area).
- MX-3 concurrent-stream budget. MX-4 eight lanes at 0.5 Gpx/s. MX-5 stall counters to HWTD. MX-6 battery line. MX-7 latency bound. MX-8 VVC and VP8. MX-9 top-tier options.
- MX-10 AV2 trade (+20% decode energy for 22.8–29.8% fewer bits). MX-11 bitstream traffic. MX-12 decode in the chain.
- Round 5: M1 light-load 0.65 V (93 mW), M2 to the ISSCC 2021 precedent (45 mW), M3 06E move (23 mW), M4 Kache references (5.7 mW).

## 4. Francis list (decisions only he can make)

1. **IPU memory re-plan (IP-5 + IP-7).** V1's 256 MB + 1 GB does not fit 30 mm². Recommend the stripe working set with models in ZAM.
2. **IPU raw ingest (IP-3).** Recommend the TB5 tunnel in place of USB 3.2, with USB as fallback.
3. **One encoder (IP-6).** Recommend dropping the IPU's own H.265/VP9 encode.
4. **IPU latency headline.** Recommend picking one of "Sub-100ms", "<85 ms" or "Sub-40 ms" and naming its pipeline. V2 adds 1.3 ms per row for live view.
5. **BionzXR VRV latency (BX-2).** Recommend ≤2 / ≤3 ms in place of <6 / <8 ms.
6. **BionzXR unit and die share (BX-3).** Recommend nJ/px in place of mW/MHz. The 3.2% share implies 1,312 mm² of AP silicon.
7. **Copper line (BX-5).** Recommend a same-die table store, since IPU and BionzXR are both on 06E.
8. **0-core SKUs that list "AV2 (hardware encode)".** Keep the line, or limit it to SKUs with BionzXR cores.
9. **ProRes 4444 XQ (BX-4).** Needs the licence basis.
10. **MFX AV2 8K120 (MX-2).** The coordinator recommends A (keep 1.2 W + HWTD DVFS). B is 1.0 W with +25% lane area.
11. **MFX top tier (MX-9)** and the header 8K60 vs codec table 8K120.
12. **MFX battery wording (MX-6), and the hub's "~35% lower power than BionzXR"** against the page's "efficiency parity with BionzXR decode" (MFX conflict 8). Recommend comparing with PTL QuickSync, as the page does.
13. **MFX 4K60 cut.** M1+M2 lowers the 8K120 AV1 peak to about 0.48 W (a better figure, but a spec change). M3 moves the decode lanes to 06E (node change, IPU precedent).
14. **Fibre-dock ingest (IP-8),** with dock-comb option A and warm standby (5.9 kWh/yr).
15. **MFX "Typical Power 0.8–1.2W (streaming)"** (MFX conflict 9). Recommend labelling it the 8K case and adding the 4K60 figure.

## 5. V1 conflicts still open (V1 pages not edited)

- **BionzXR:** copper vs photonic IPU link (1); 0-core SKUs that list AV2 encode (2); Core 500 family text vs SKU block (3); mW/MHz without a clock (5); 3.2% die share (6); decode overlap with MFX, compatible as burst vs sustained (8).
- **IPU:** SRAM does not fit the tile (1); latency headline vs table (2); USB tunnel caps 201 MP at 6.2 fps (3); second encoder (4); retired "Lunar Lake / Meteor Lake era" wording (5); "L3 cache" named on the BionzXR page (6); scene-AI cadence (7); camera class by SKU tier (8); where the AI models run (9).
- **MFX:** header 8K60 vs codec table 8K120 (2); hub encode list vs page (4); battery claim (5); "Up to 35%" kept apart from Intel's 35% (6); AV2 decode costs more per pixel than AV1 (7); hub "~35% lower than BionzXR" vs page parity (8, new); typical streaming power (9, new).
- Settled by coordinator ruling: "LP Island" kept (MFX 1); decode list extended (MFX 3); "World-First" AV2 and ProRes "First Non-Apple" withdrawn as product claims (BionzXR 4, 7).

## 6. Open figures (not sourced; design figures or assumptions)
- A stacked sensor readout faster than 8.33 ms; the 10% warp look-ahead; the 4 ms XR exposure.
- The 10% hardware gap to AVM (BX-7); the call-preset −30% (B2); the 20 pJ/px Transport codec (XP-2).
- 0.45 V at BionzXR's peak; equal capacitance on 06E and 14A-E (M3); reference reads at 2× frame (M4); Kache 0.4 pJ/bit.
- The FOveros 2.0 ledger serialiser unit (read as pJ per coordinator ruling; ledger author to confirm).
- Warm-standby TEC power.
- Round 8: ROI share 25%, background block cost 20%, call-mode ISP 180 pJ/px, segmentation 50 MMAC per frame. Ledger camera module 300 mW vs the sourced OV02C 82.2 mW (mode unstated).

## 7. Round 7 self-audit (Dec 17)

- **Wording:** no "speculative" or "target" wording in any media file. "FOveros 2.0" is spelled correctly everywhere. Three READMEs and MX-5 named the banned "envelope gated" phrase while negating it; now they just say HWTD gates the features.
- **V1 quotes:** every quoted string was checked against the extracted text of all 137 V1 Eventide pages, including the `skus.json` blocks. One misquote fixed: the MFX page says "on 14A-E", not "on Intel 14A-E". Table quotes are label and value cells, and match.
- **Stale figures:** IP-8 now points to the sourced comb figures in rounds 4–5 (its 2 × 0.4 W and 2.6 W ledger figures are superseded). Round 3b's 0.1–0.3 W DFB bracket is marked closed (1.8 W sourced, round 4). MX-2 carries the coordinator's option A status.
- **New V1 conflicts found:** MFX 8 and 9 (above).
- **Rounding:** BX-3 is 2.26 nJ/px, shown as 2.3 in ledgers. BX-6's 4.5 W uses 2.26.

## 8. Round 8 finding for the families ledger

- The ledger books the camera module at 300 mW (assumption). A shipping 1080p laptop sensor, the OmniVision OV02C, is 82.2 mW active (product brief; mode unstated).
- With 300 mW, even a zero-watt media path caps a 16"/70 Wh call at about 67 h. With 82.2 mW and the round 8 call path, the call reaches 85 h on 70 Wh and 120 h on 99 Wh.
- This is the families thread's line. It was passed on through the coordinator, not edited here.

## 9. Records
- PRs into v2-docs: 506, 509, 512, 514, 515, 516, 593, 609, 639, 648 (summary), 659 (round 7 audit), 673 (round 8), and this refresh.
- IP-4 to IP-7 were lost from `ipu/README.md` in the round 2 merge. They were restored unchanged from round 1 with this summary.
- Withdrawn by coordinator ruling: BionzXR "World-First" AV2 and ProRes "First Non-Apple" as conflicts (product claims for concept hardware).
