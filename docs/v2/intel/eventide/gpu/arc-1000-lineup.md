# Arc 1000 lineup (V1 ledger and arithmetic)

Source: Eventide index, "Arc GPU Family · Performance Tiers" and "Arc 1000 Series · GPU Lineup" sections (V1, quoted as written).

## V1 framing (verbatim)
- Headline: "The Arc 1000 Series. A new tier is born."
- "Intel Arc is structured around performance tiers from everyday to extreme. The 1000 Series is the first tier to leave dedicated desktop flagships behind — in every metric."
- Tier cards: "300 Entry Level", "500 Midrange", "700 High End", "1000 Elementalist · Xe5 · Enthusiast". The 1000 card: "The first Arc tier to decisively surpass dedicated desktop flagships. ... Up to ×4 FOveros tiles, unified as a single render device."
- Lineup lede: "E-series carries Elementalist Xe5 from the flagship ×4-tile E1080 down to the budget E310. D-series carries Druid Xe4E for thermally-constrained LP mobile platforms."
- E1080: "Purpose-built for multi-tile iGPU. A single E1080 tile delivers ~5× the raster performance of the RTX 5090 desktop. Four tiles on the X500 via FOveros 2.0 deliver ~20× RTX 5090 raster performance and ~67,830 combined AI TOPS."
- Tags on E-series: "RTX 5090", "PRO 6000", "RTX 5090 tier", "RTX 5080 tier", "RTX 5070Ti tier", "RTX 5070 tier", "RTX 5060Ti tier", "RTX 5060 tier", "RTX 5050 tier", and "rivals RTX 5090" on E770.
- D-series: D390 "RTX 5060M-class raster at 22W peak", D380 "RTX 5050M tier", D310 "Budget Mobile".

## Arithmetic check (internal consistency)

| Check | Result | Status |
|---|---|---|
| E1080 Xe5 lanes: 220 cores × 512 | 112,640. Matches the V1 "112,640 shaders" | G |
| E1080 XMX5 per tile: 1,760 units; 8 per core | Matches 220 cores × 8 | G |
| XMX5 TOPS per unit: 16,958 / 1,760 | 9.6 TOPS per unit per tile (the same as the headlines.md assumption) | G (internal) |
| Four tiles: 4 × 16,958 | 67,832, matches "~67,830" | G |
| Pixel fill: 320 ROPs × 2.5 GHz | 800 GPix/s per tile, matches | G |
| Texture fill: 880 TMUs × 2.5 GHz | 2,200 GT/s per tile, matches | G |
| E770: 48 cores × 512 | 24,576 lanes, matches | G |
| E310: 6 cores × 512 | 3,072 lanes, matches | G |
| D390: 14 Xe4E cores × 256 | 3,584 lanes, matches. Xe4E is half of Xe5 per core | G |
| D380: 10 × 256 = 2,560; D310: 6 × 256 = 1,536 | Both match | G |
| D-series XMX4E per unit: 553/112, 395/80, 237/48 | 4.9 TOPS per unit in all three. Matches | G |
| RTU4 per core: 56/14, 40/10, 24/6 | 4 per core, matches | G |
| RTU5 per core: 880/220, 192/48 (E770) | 4 per core, matches | G |

## Ledger

| # | V1 claim | Gap | Label |
|---|---|---|---|
| A1 | "The first Arc tier to decisively surpass dedicated desktop flagships" and "leave dedicated desktop flagships behind — in every metric" | Framing superlative. A single E1080 tile at ~5× an RTX 5090 is the claim that needs support, and the headlines.md V2 figures replace it (about 12× per tile at base) | S (framing; V1 words kept, V2 figures added under them) |
| A2 | E1080 "~5× the raster ... of the RTX 5090"; "~20×" on four tiles | Scaling by lanes and clock and a generation factor. Headlines.md gives the V2 numbers | S (V1 figure kept; V2 headline table added beside it) |
| A3 | "~67,830 combined AI TOPS" with no precision | Precision unstated. V2 gives per-precision dense and sparse rows | P (V2 spec sheet) |
| A4 | E770 "rivals RTX 5090" | 24,576 lanes at 3.3 GHz is about 1.5× the RTX 5090 lane-clock product (21,760 lanes at 2.41 GHz). "Rivals" is a comparison claim, not a measurement | S |
| A5 | RTX-tier labels on every E and D SKU | External comparisons with no measurement basis in the repo | V1 record kept; removal is a proposal awaiting Francis (OPEN-QUESTIONS Q10) |
| A6 | Memory: "Kache Kore™ L4 (4 GB bLLC)" on the E1080 lineup row. Other V1 pages give L3 as 12 MB and 24 MB. These are different cache levels (L4 and L3), so they are not a contradiction by themselves. The L3 12 vs 24 MB difference is the V1 conflict to check. | Not a contradiction unless V1 says one is | G (note) / check L3 values |
| A7 | "ZAM 2 TB" (Elementalist V1) vs "1 TB" (Eventide) | Settled by V2: 2 TB X9 ZAM (Francis, floorplan). DDR6 +2 TB vs +1 TB awaiting Francis | P (V2 settled) |
| A8 | "Druid D390 ... always-on ... near-zero power" plus "3W sustained active floor" applied to all D-SKUs | Floors differ per SKU (D380 2 W, D310 1 W). The floor is per SKU | G (fix wording, see druid/claims-ledger.md D5) |
| A9 | Clocks: D390 "2.4 GHz"; E1080 "2.5 GHz"; E770 "3.3 GHz" | Matches clocks.md Base column | G |
| A10 | E1080 "Max tile config (X500) ×4 · single render device" | Matches the V2 notes (four tiles, one device) | G |

## Notes for the lineup page
- The E-series and D-series arithmetic is consistent, so the V2 spec table can be generated from the V1 counts, with V2 clocks (clocks.md) and V2 precision rows.
- RTX-tier labels: V1 labels stay as the record; any removal awaits Francis (OPEN-QUESTIONS Q10).
- The D-series page label "Eventide LP" is V1 naming. Keep the name unless the coordinator decides otherwise.
