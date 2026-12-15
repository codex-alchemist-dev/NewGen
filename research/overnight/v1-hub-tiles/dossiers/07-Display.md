# Dossier 07 — Eventide Display Engine (Unified Display Controller)

Source: `main` @ e240fba. `Tile_Display.txt`, `HUB.txt:1183-1228`, catalog `display`.

## 1. What it is
A single **14A-E** display-controller tile that every GPU (Elementalist, Druid, 2DKR) renders into: no MUX, no GPU-to-GPU copies, any GPU → any display, up to six displays. Flagship output **iDP 1.0** (Intel Display Protocol, eDP derivative over PCIe 6.0 ×16×3), 16K@1200 Hz, 96-bit "RGB+MCY" colour for Sony XCD-LED.

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Eyebrow | "Unified Display Engine · Intel 14A-E" |
| Headline | "One Controller. Six Displays. No Limits." |
| Lede | "A unified display architecture that decouples rendering from presentation. Any GPU can output to any display simultaneously—without MUX switching, without latency, without compromise." |
| Stats | "6 Simultaneous Displays" · "16K@1200Hz Max Resolution (iDP)" · "96-bit Color Depth (MCY)" · "∞ No MUX Required" |
| Partner | "Intel Architecture" |
| Section heads | "The No-MUX Architecture" · "iDP 1.0: Intel Display Protocol Evolution" · "The 16K Math" · "Target Devices: Sony XCDLED & Future Micro-LED" · "Output Interfaces: Specification Comparison" · "96-Bit Color: RGB + MCY Spectral Correction" · "HDR & Variable Refresh Rate" · "Use Cases & Real-World Scenarios" |
| Closer | "Six displays, unlimited flexibility. The Unified Display Engine erases the false choice between discrete power and integrated efficiency." |
| Hub title (`HUB.txt:1185-1186`) | "Eventide Display Engine" / "Unified Multi-GPU Display Controller · Intel 14A-E · No MUX Required" |
| Hub body | "…Any GPU handles any display simultaneously: Wallpaper Engine on LPiGPU, desktop UI on 2DKR, and a game on HPiGPU — all concurrently, with zero contention. The flagship output interface is iDP 1.0 (Intel Display Protocol, an in-house eDP derivative over PCIe 6.0 ×16×3), capable of 16K at 1200Hz on a single cable — the backbone of the Sony XCDLED display ecosystem. Codec signal transport (VRV1/VRV2) allows resolutions that would exceed PCIe 6.0 ×16×3 raw bandwidth to be carried compressed without quality loss." |
| Hub stats | "16K iDP Max Res" · "1200 Hz (iDP)" · "6 Simultaneous Displays" · "96 Bit Color (iDP)" |
| Catalog | tagline "One controller. Six displays. No limits."; "Drives up to six native displays across **eDP 1.5, Intel×Sony eDP 2.0 (over PCIe 7.0)**, DisplayPort 2.1 UHBR20 and **HDMI 2.1 FRL**." |
| Hub 14A-E list | "Display partial logic" (`HUB.txt:88`) |

## 3. Specs
| Spec | Hub | Tile page |
|---|---|---|
| iDP 1.0 | up to 16K@1200Hz, PCIe 6.0 ×16×3, up to 96-bit, up to 2× iDP ports | 16K (16384×9600) 1200 Hz, HDR10+ Ultra/Dolby Vision 2, Full VRR + Adaptive Sync |
| DP | DP 2.1b UHBR20 | 16K (16384×9600) 480 Hz, 32-bit, "DisplayPort ×2" |
| eDP | eDP 1.6 | 8K 144 Hz |
| HDMI | HDMI 2.2 | 10K (10240×4320) 120 Hz |
| Displays | 6 simultaneous native | 6 |
| VRR/HDR | "Full VRR · XCD-LED DIAC · HDR10+ Ultra · Dolby Vision 2" | "No upper refresh cap"; per-display HDR & VRR |
| Codec transport | VRV1/VRV2 over iDP | "VRV2 visually-lossless compression bridges the gap" |
| Colour | — | "32-bit RGB foundation plus 16-bit Cyan and 16-bit Yellow MCY correction channels"; channel cards R 32-bit, G 32-bit, B 32-bit, C 16-bit, Y 16-bit, A reserved |
| VR | — | "Dual high-refresh (1200 Hz) stereo output… per-eye 8K@1200Hz + full VRR" |
| HDR10+ Ultra | — | "Peak brightness up to 10,000 nits with 10-bit precision per channel" |

## 4. Connections
Elementalist ("HPiGPU"), Druid ("LPiGPU"), 2DKR (sole renderer in Supersaver), I/O tile (iDP/DP tunnelled over TB6; PCIe 6.0 reserve for iDP), BionzXR/VRV codecs, Sony XCD-LED (NewGen sibling product), CRT-VR (VR output), SONAR display wake, AFFINITY ("display drops below the industry 1Hz floor to true refresh-on-demand", Supersaver "0Hz refresh-on-demand").

## 5. Lineage
No-MUX vs "traditional discrete+integrated GPU laptops". eDP lineage → iDP. Sony XCD-LED ecosystem.

## 6. Inconsistencies & errors
1. **The 16K math is wrong**: 16384×9600×1200×96 = **18.1 Tbps**, not "~4.7 Tbps". (4.7 Tbps is what 15360×8640@1200 at **30 bpp** gives.)
2. **PCIe bandwidth mislabelled**: page says "~256 GB/s per ×16 lane" (that's bidirectional bytes for a ×16 *link*), then "~768 Gbps raw" and "~786 Gbps" (typo). Correct: PCIe 6.0 ×16 = 1,024 Gbps per direction; ×3 = **3,072 Gbps (3.07 Tbps)**. So 18.1 Tbps needs ~5.9:1 compression; 4.7 Tbps needs 1.55:1.
3. **96-bit doesn't add up**: R32+G32+B32 = 96 before C and Y; the prose says "32-bit RGB foundation + 16 C + 16 Y" = 64. Pick one: e.g. 6 × 16-bit = 96 (RGBMCY at 16 bpc) is the clean reading.
4. **"RGB+MCY" but only C and Y**: Magenta is missing from the channel list; XCD-LED is described as a "5-channel display" with "native RGB with independent cyan and yellow subpixels". NewGen canon (Puretone™, shared by CRT-VR and XCD-LED) is **6-primary RGBMCY**. V1 Display page contradicts the XCD-LED product.
5. **XCD-LED naming**: "XCDLED", "XCD-LED DIAC", "XCD-DIAC", "Direct In-Array Color micro-LED" all appear.
6. **Catalog vs hub**: eDP 1.5 vs 1.6; "Intel×Sony eDP 2.0 over PCIe 7.0" vs "iDP 1.0 over PCIe 6.0"; HDMI 2.1 FRL vs 2.2.
7. **"16K" resolution**: 16384×9600 (non-standard, ~16:9.4) vs standard 16K 15360×8640.
8. **DP 2.1b 16K@480Hz** is impossible: 1.8 Tbps at 24 bpp vs 80 Gbps UHBR20 (22:1, beyond DSC's ~3:1).
9. **HDMI 2.2 10K@120**: 127 Gbps at 24 bpp vs 96 Gbps → needs DSC; OK if DSC stated.
10. **"HPiGPU (High-Performance Discrete GPU)"** — Elementalist is integrated; page calls it "Discrete"/"dGPU" in several places.
11. **Two iDP ports × ×16×3** = 96 PCIe 6.0 lanes for display alone; plus "iDP over TB6 tunnel" in I/O page (a TB6 port is only 160 Gbps).
12. **I/O page says 16K@60 over TB6**; hub says "16K at 1200Hz on a single cable". Which cable?
13. **Process**: hub "Display partial logic" on 14A-E — implies part of the display logic lives elsewhere; never explained.

## 7. Derived numbers
- 16384×9600@1200 at 30 bpp = 5.66 Tbps; at 48 bpp (RGBMCY 8-bit) = 9.06 Tbps; at 96 bpp = 18.1 Tbps.
- Dual 8K@1200 VR at 30 bpp = 2.39 Tbps — fits uncompressed in one ×16×3 iDP (3.07 Tbps).
- Catalog box 4.2×4.8 mm ×1.96 ≈ 39.5 mm².

## 8. Open questions
1. 96-bit = RGBMCY × 16 bpc? (aligns with Puretone/XCD-LED)
2. Standard 16K (15360×8640) or keep 16384×9600?
3. iDP physical layer: three PCIe 6.0 ×16 links, or a new optical iDP (FOveros-style) cable?
4. iDP 1.0 vs "Intel×Sony eDP 2.0" — which name?
5. Should DP/HDMI rows state DSC?
