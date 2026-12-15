# V1 units and ™/® marks: consistency list

Overnight research (not V2). This is a list of findings only: nothing on any page was edited, and nothing is proposed.

Scope: the hub, 19 tile/technology pages, 5 CPU pages, 3 GPU pages, 6 family pages and `tile-catalog.js`. The counts come from a script over the extracted page text, `sources/` (whitespace collapsed). A count is a pattern match, so a few hits may be IDs rather than units; examples are given so each one can be checked.

Real-company trademark styling is checked against the owners' own sources in [TRADEMARK-STYLING.md](TRADEMARK-STYLING.md).

## A. Units

### A1. Bytes: decimal symbols, binary sizes
- V1 uses **GB / MB / KB / TB** throughout (271 hits) and **never GiB/MiB/KiB** (0 hits).
- The sizes behind them are binary. Three examples:
  - The hub's "96MB · 1,572,864 CACHE LINES · 64B/LINE" works out exactly as 96 MiB ÷ 64 B.
  - "Kache Kore™ delivers over 4,000 MB" fits 4 GB = 4,096 MB.
  - "40× AMD V-Cache" is 4,096 ÷ 96 ≈ 42.7.
- This matches the industry habit for caches and memory, where JEDEC uses "GB" for binary sizes. It is consistent across every page; there's just no note saying so.

### A2. Spacing between number and unit
| Unit | Spaced | Unspaced | Where the minority form appears |
|---|---|---|---|
| GB/MB/KB | 264 | 7 | Hub "4GB bLLC" (×2), "96MB"; Elementalist "512KB" (×2); Solar Eclipse "4MB L2"; catalog "24MB L3" |
| W | 9 | 149 | Spaced form: HNPU "~6–8 W sustained; ~12–14 W turbo", "~0.3–0.5 W"; IPU "8.5 W … / 0.3 W"; Elementalist "2,000 W workstation" (everywhere else "2,000W") |
| GHz | 107 | 2 | Atom Ultra 500 "5.0GHz", "4.3-5.0GHz" |
| ns | 23 | 21 | Split. Unspaced on TD, Darkmont, hub ("<100ns"); spaced on Elementalist, ZAM, Sonoral |
| ms | 39 | 47 | Split. Klangkerne uses both |
| Hz | 16 | 17 | Split. Display uses both |
| nm | — | most | "0.4nm", "0.6nm", "1310nm" unspaced; "TSMC 3nm" follows TSMC's own style |

### A3. TOPS and precision
- "TOPS" appears 82 times. Only **9** carry a precision label in the same phrase (hub 3, HNPU 3, Druid 2, Elementalist 1).
- The headline TOPS each come from a different precision:
  - HNPU 256: INT2 (HNPU table).
  - Druid ~553: INT4 (Druid page).
  - E1080 ~67,830: matches FP4-sparse against the RTX 5090 (COMPETITOR-CLAIMS).
  - LPNPU 88: precision not stated next to the number. The hub lists "INT4, INT8, FP8, BF16".
- "**T**" is used two ways:
  - As TOPS shorthand: "256T", "88T", "180T", "48T" on the HNPU chart and the family pages.
  - As threads: "2T Per Core", "8T … 288T" on Sunset Cove and Venusmont.
- See [NUMBERS-TABLE](NUMBERS-TABLE.md) "HNPU per precision" and [RESOLUTION-OPTIONS](RESOLUTION-OPTIONS.md) §3.

### A4. Power terms
- **"TDP"** appears 20 times (hub 13, Lunar Eclipse 4, Venusmont, TD, BionzXR).
- **"envelope"** appears 20 times, mostly TD and hub ("envelope caps", "Power Envelope").
- **"sustained"** appears 29 times (Druid, hub, Solar Eclipse, HNPU).
- **PL1/PL2: 0.**
- In short, V1 has three power vocabularies:
  - TDP, for SKUs and the hub's "Typical TDP 55–95W".
  - AFFINITY profile bands, for TD's "55 – 175 W".
  - Per-block sustained/turbo, for HNPU, Druid and the CPU pages.
- Pages don't say how the three relate (CROSS-CHECKS "Performance profile"; NUMBERS-TABLE "Performance band").
- "W/m·K" for thermal conductivity (hub, Solar Eclipse "peak 850 W/m·K") is spaced and correct.

### A5. Rates and throughput
- **Links** use Gbps/Tbps (59 hits: hub, I/O, Display, Killer). **Memory** uses TB/s / GB/s (30 hits). That split is clean.
- **"GT/s"** is used for GPU texture fill ("2,200 GT/s/tile", "634 GT/s") on the hub lineup. GT/s is also the standard PCIe transfer-rate unit, so the same symbol carries two meanings on one page. Elsewhere, texture fill is "TT/s" and pixel fill "GPix/s"/"TPix/s".
- "pJ/bit" is consistent (hub 5, Elementalist 2).

### A6. Ranges and multipliers
- **Ranges** use the en dash 79 times and the hyphen 53 times. Some hyphen hits are names, not ranges. Real hyphen ranges include "4.3-5.0GHz", "0-2×", "6-8×", "8-24 GB", "12-28 GB" (hub Atom cards) and several on PSM and the catalog.
- **Multipliers** use "×" 290 times and the letter "x" once (Killer S1 "Diversity Gain (Dual) 2x").

### A7. Area and temperature
- "mm²" is used consistently (18 hits, no "mm2").
- "°C" does not appear on the hub, tile or family pages. Tj max is on the SKU pages (X9-599HKX: "T Junction Max 105°C", "TCASE 81°C").

## B. ™ / ® marks inside V1

### B1. NewGen / Eventide names (V1's own marks)
| Name | With ™ | Bare | Where the ™ appears |
|---|---|---|---|
| Kache Kore | 32 | 51 | Hub, all 5 CPU pages, ZAM, catalog |
| AFFINITY | 25 | 15 | Hub, TD, Ultra and Xeon family pages, catalog |
| Sonoral | 10 | 12 | Hub, Sonoral, AcoustX, Klangkerne, catalog |
| Klangkerne | 6 | 50 | Hub, Sonoral, AcoustX, Klangkerne |
| Sonica | 4 | 6 | Klangkerne |
| AcoustX | 1 | 20 | Catalog only. The AcoustX page itself is unmarked, which fits its "open, royalty-free" framing |
| BionzXR, HyperBOOST, Supersaver, Druid, Elementalist, 2DKR, FOveros 2.0, SignalBoost, Alloy OS | 0 | all | — |

The usual practice is ™ at first or prominent use per page. V1 follows that on the hub and is lighter on the tile pages.

### B2. Intel names
| Name | Marked | Bare | Notes |
|---|---|---|---|
| Intel® | 19 (hub only) | ~120 hub + every tile page | Tile, CPU and GPU pages never use ® |
| Core™ | 6 (hub, TD) | — | "Core 500", "Core™ Xeon® 9" on hub/TD; family pages bare |
| Xeon® | 5 (hub, TD) | 22 | — |
| Arc® | 10 (5 family pages, catalog) | 84 | Intel's own list styles it **Arc™** (TRADEMARK-STYLING) |
| Killer™ | 3 (hub, catalog) | 48 | — |
| vPro® | 3 (hub, PSM) | 15 | — |
| Atom, Thunderbolt, OpenVINO, Thread Director, QuickSync, PowerVia, Turbo Boost | 0 | all | The hub footer legend names Thunderbolt, Thread Director, QuickSync, PowerVia, Foveros, Turbo Boost as Intel trademarks |

### B3. Third-party marks
None of these carries a ™/® mark on any V1 page:
- Wi-Fi/WiFi
- Bluetooth
- Dolby Atmos, Dolby Vision
- DTS:X
- HDMI, DisplayPort, USB4
- PCIe, NVMe
- Vulkan, DirectX
- Windows, Copilot+
- ProRes
- RTX, GeForce, Snapdragon

The hub footer legend covers Intel, Sony and BionzXR. It doesn't list Dolby, DTS, Wi-Fi Alliance, Bluetooth SIG, USB-IF, HDMI, PCI-SIG, Khronos, Microsoft, Apple, NVIDIA, Qualcomm or AMD.

### B4. Spellings that touch marks
- **WiFi vs Wi-Fi:** 64 vs 4. The Wi-Fi Alliance writes "Wi-Fi", hyphenated.
- **QuickSync vs Quick Sync:** V1 always writes "QuickSync" (35). Intel's brand is "Intel Quick Sync Video".
- **Foveros in the footer legend:** the legend lists "Foveros" (Intel's real copper Foveros) as an Intel trademark. The V1 canon name **FOveros 2.0** (FiberOptic-VEROS) is not in the legend; its line there is "Lightmatter FiberOptic integration is proprietary to the Intel-Lightmatter joint photonic development program."
- **BionzXR vs Sony's styling:** V1's tile name is "BionzXR", and the legend says "Sony, BionzXR are trademarks of Sony Group Corporation". Sony styles its real engine "BIONZ XR™" (newest: "BIONZ XR2™").
