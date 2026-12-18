> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

# Core Ultra 500: V2 content (rounds 1–2, PROPOSED)

Status: PROPOSED. Product voice. Content only.

## V1 framing (verbatim)

From `scripts/generate-eventide-family-pages.js` (CoreUltra500).
- Eyebrow: "Product Family · High to Enthusiast"
- Headline: "The everyday / Eventide flagship."
- Sub: "Everything, at once — Compute Tile, full LP Island, Elementalist GPU, BionzXR, and the complete AFFINITY™ system."
- Stats: "1 Compute Tile + full LP Island", "1× Arc E1080 (X-suffix)", "256T HNPU AI"
- Features: "Single Compute Tile with limited SPE cores"; "Up to ×1 Arc® Elementalist E1080 (X-suffix only)"; "BionzXR media cores (up to 4)"; "Full AFFINITY™ power system, Supersaver → Unleashed"
- Use: "The everyday Eventide experience. Flagship laptop tier."

V1 conflict (round 1): the stat "1× Arc E1080 (X-suffix)" applies to the whole family, but the SKU model puts E1080 on U9-595HX only. **Superseded in round 2:** Francis directed an Elementalist on every Core Ultra part (Dec 17), E980 is retired, and U7-575HX carries E1070. See Round 2 below.

## V2 technologies that apply

- Solar Eclipse (UHP, 04A) and Sunset Cove (DP, 04A), with the L0 and L1 changes above (Francis, Dec 16).
- Venusmont (SPE, 04A) clusters of 9 cores, 9–36 per tile (V1 tier table). No V2 change decided yet.
- Compute Tile L3 24 MB (Francis, Dec 16).
- Kache Kore 8–12 GB, SRAM hot tier on 04A (Francis card, Dec 17).
- Diamond CVD carrier under the 04A backside power network (Francis card, Dec 16).
- Lunar Eclipse and Arctic Wolf (V1: Darkmont) on 06E with micro steps and the Vmin ladder (Francis, Dec 16–17).
- ZAM on 06E with 06E-M long-retention cells (Francis, Dec 16).
- HNPU and LPNPU per the V1 family page and hub (round 3l; Francis, Dec 18: the family pages win): HNPU "up to 256 TOPS", LPNPU 88 TOPS. The SKU pages' per-part figures (HNPU 65 / 192 / 173, LPNPU 20–32) are dropped.
- Power: fully dynamic, idles below 1 W (Francis, Dec 16).

## Figures that roll up

- Kache: V1 2–4 GB → V2 8–12 GB.
- L3: 24 MB per SKU.
- Director cores: open.

## Open for Francis

- Director core count for this family.
- ~~LPNPU TOPS per tier.~~ Settled: 88 TOPS (V1 family text, round 3l).

## Round 2: figures from the tile V2 rounds (PROPOSED)

Full table: [ROUND-2-ROLLUP.md](ROUND-2-ROLLUP.md).
- **Graphics: Elementalist on every part (Francis direction, Dec 17).** Druid stays only on HK and HX parts (U3 D310, U5 D330, U7 D360, U9 D390) and is off whenever there is no 3D work. Per tier, suffix order V / U / H / HK / HX:
  - U3: E310 / E310 / E380 / E390 / E580
  - U5: E380 / E390 / E560 / E580 / E770
  - U7: E390 / E560 / E750 / E770 / E1070
  - U9: E580 / E750 / E770 / E1060 / E1080
- Laptop GPU compute runs from about 16 TFLOPS FP32 (U3-537V) to about 491 TFLOPS (U9-595HX).
- HX power (Francis, Dec 16): PBP about 55 W; MTP U3 125 / U5 160 / U7 200 / U9 250 W; peaks 165 / 210 / 265 / 330 W.
- AI: HNPU up to 256 TOPS INT2 (about 512 with 2:4 sparsity) at 6–8 W. 8B model decode about 665–745 tok/s (W4A8 with speculation), stretch about 2,000 tok/s (NPU-V2-SUMMARY). LPNPU 88 TOPS (V1).
- Media: BionzXR 2 / 3 / 4 / 4 cores. Sustained AV2 8K60 about 4.5 W. VRV2 2 ms or less. IPU 64–160 MP.
- Audio: two SoRT dies, 1.04 M ray paths per block, 758 mW combined peak.
- Memory: "Z-Angle Memory + optional DDR6 expansion" (V1 family page). Capacity 64–512 GB is a SKU-page figure kept as a working figure (`A`). Stack peaks U3/U5 10.5, U7 21, U9 31.5 TB/s (ZAM report ed. 2, PR 790). Kache latency ~8 ns (Kache tile page; the SKU pages' 9 ns is dropped).

## V1 restored (Dec 18 audit)

Restored from the V1 audit (Dec 18, [V1-AUDIT.md](V1-AUDIT.md) §5); coordinator-approved. V1 facts, not proposals.

- Cellular: "5G Sub-6 / mmWave, 4G LTE, VoLTE" (SKU). Integrated 5G modem on the Killer S1 (hub L1370).
- Kache latency: the SKU pages give 9 ns and 12 ns; the tooltip says "~8ns".
- Package: 35×30 mm (SKU).
- Elementalist on the SKU pages: U3-535HX E580, U5-555HX E770, U7-575HX E980 (E980 is not in the hub lineup), U9-595HX E1080. The hub says "Up to ×1 Arc E1080" (X-suffix only, hub L1516). Francis decided Elementalist goes on every Core Ultra part.
