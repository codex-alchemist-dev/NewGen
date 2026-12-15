# X9 round 12: B5 (Dec 15 2026)

Francis rejected Kache under the E1080s: the B3 layout has Kache Kore central, and V1 agrees (X9 SKU page: "4 GB · shared
cache interposer at the physical center of the package"). B5 = B4 with Kache back in the centre:
- Kache Kore 4 GB is built in place as **2 stacked 06E SRAM tiers** (553 mm² at 06E -> 2 x 276 mm², 16.6 x 16.6 mm), in the
  B3 central slot. The CPU-row spacing stays at B3's 20.34 mm. Around Kache: HNPU, LPNPU, LP Island and Druid to the west,
  BionzXR, MFX, Klangkerne and IPU to the east (LP Island, BionzXR and HNPU touch Kache again). Blank Si fills the rest of
  the gap.
- E1080 on 2 logic tiers. Net logic die is now **309 mm²** (Elementalist V1 re-read, PR 195), so 2 x 154.5 mm²
  (12.4 x 12.4 mm). L2 = 12 MB per tile (V1, was 64 MB assumed). Kachelraster bin buffers, L0d/L0i and the XMX5 512 KB L1 AI
  SRAM stay on the 04A logic die. KPA pruning ALUs are in the 512 MB stacked L3 die (no footprint).
- **Thread Director = 8 director cores** (Francis: one per compute tile, one per E1080, one root): 6.8 mm² on 06E, beside 2DKR.
  ASSUMPTION: today's tile is ~2-core equivalent, so logic, SRAM and watts are scaled x4.
- Kept from B4: I/O and photonic E/O zone on the top edge, ZAM bank at the bottom, 14A-E at 14.0x, 06E always-on 0.052,
  Foveros 2.0 V2 hops.
- 14A-E tile-size bug (`tile-sizes.js` scales edges, not area): **fp.py does not inherit it**. Areas come from per-area
  density factors on parts, and Klangkerne's 18 mm² is V1's stated die size.

Package: **58.1 x 67.2 mm (3,904 mm²)**.

| Case | Peak | E1080 | CPU | ZAM | Kache | Photonic zone |
|---|---|---|---|---|---|---|
| 176 W laptop, game | 81.7 C | 80.4 | 80.5 | 77.2 | 80.1 | 78.7 |
| 176 W laptop, CPU render | 84.8 C | 80.5 | 84.8 | 82.3 | 82.3 | 81.1 |
| 2 kW, canon VC-fin dock (pumpless LHP, base point) | **93.9 C** | 93.9 | 87.9 | 79.2 | 75.9 | 67.2 |
Limit: Tj 105 C (V1). Everything passes with >= 11 K margin.

Hop table (Foveros 2.0 V2): GPU->MC 51.6 mm 0.39 ns circuit / 0.89 ns packet; all->MC 0.34 / 0.84; GPU->Kache 28.2 mm
0.22 / 0.72; GPU<->GPU 0.29 / 0.79; longest 0.67 / 1.17; electrical fallback 3.9-7.1 ns.

## V1 conflicts found on re-read (X9-599HKX SKU page + hub)
1. **Package size.** V1: "Package Size 58.5mm × 51mm". B5 is 58.1 x 67.2. The width matches; the extra ~16 mm of height is
   the bottom ZAM bank (two rows of 4 x 13.8 x 12.0 mm dies + MC bar, ~27 mm). Fitting 51 mm would need ZAM on the sides or
   smaller ZAM dies. That is for Francis to decide.
2. **Compute L3.** V1: "L3 per Tile (shared) 12 MB, L3 Total 48 MB". fp.py uses 24 MB/tile (an earlier Francis rule). Flagged, not changed.
3. **2DKR area.** Hub: "~4 mm²". fp.py: 10.8 mm² (sized from parts after Francis said 2DKR was too small). Flagged.
4. **Thermal spec.** V1: "TCASE 81°C", "Thermal Solution Specification Datacenter liquid / air, OEM-specified". The canon
   dock is lidless (no IHS), so TCASE has no meaning in V2. Flagged.

## Rulings (coordinator, Dec 15) and V1 page-fix list
- Compute L3: **keep 24 MB per tile** (Francis's rule overrides V1). Page fix: X9 SKU "L3 per Tile 12 MB / Total 48 MB" -> 24 MB / 96 MB.
- 2DKR: **keep 10.8 mm²** (Francis asked for it bigger). Page fix: hub "~4 mm²" -> ~11 mm².
- Thermal spec: **drop TCASE**. Page fix: X9 SKU package specs list Tj max 105 C, and the thermal solution becomes "laptop vapor
  chamber (176 W); VC-fin cooling dock, pumpless wick loop (2 kW)". This replaces "TCASE 81°C" and "Datacenter liquid / air, OEM-specified".
- Package size (V1 58.5 x 51 mm vs B5 58.1 x 67.2 mm): **open, with Francis**.

## Package-size options (for Francis, geometry only)
`package_options_side_by_side.png` (same mm scale):
- **Option 1, B5:** 58.1 x 67.2 mm (3,904 mm²), ZAM bank at the bottom.
- **Option 2, B5w:** ZAM moved to the sides (4 dies per side, one controller bar per side), with the logic block unchanged:
  **88.6 x 50.8 mm (4,495 mm²)**. That meets V1's 51 mm height, but it is 30 mm wider than V1's 58.5 mm.
- V1's 58.5 x 51 mm cannot hold this logic block plus 8 ZAM dies at 13.8 x 12.0 mm: the logic alone is ~55 x 38.6 mm, which
  leaves ~10.7 mm of width or ~10.4 mm of height, less than one ZAM die (12 mm). Hitting 58.5 x 51 would need fewer, taller
  ZAM stacks or smaller ZAM dies (that breaks the one-size rule).
No HotSpot was run for option 2.
