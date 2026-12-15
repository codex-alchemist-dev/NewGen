# Display and I/O numbers vs the GPU and SKU pages (V1, main e240fba)

Research only, not V2; this file gives numbers only. Sources: the overview display tile (`verbatim/Overview.txt` L1189–L1228), the overview I/O tile (L1312–L1329), the Sony α section (L1119), the X9-599HKX SKU (`verbatim/SKU_X9-599HKX.txt` L337–L399, L582–L598), and the generator (`scripts/eventide-sku-model.js` L361–L372). These are already logged and not repeated here: M8 (Druid floor), M10 (DX / OpenCL / "XeSS 3" on SKUs), M11 (iDP over PCIe 6.0 vs 7.0), M22 (2DKR 8K60), L17 (USB4 Gen 5 vs Gen 4×2).

## 1. Display ladder in the generator

| SKUs | Displays | Max resolution | PCIe | USB | Rule |
|---|---|---|---|---|---|
| 2 (X9-597HX, X9-599HKX) | 6 | 15,360 × 9,600 @ 1,200 Hz | 7.0 | USB4 Gen 4×2 (80 Gbps) | 4 Elementalist tiles |
| 8 (U3/U5/U7/U9 HX, X7 ×3, X9-598HK) | 4 | 7,680 × 4,320 @ 480 Hz | 6.0 | Gen 4×2 | 1–2 Elementalist tiles |
| 85 (all Atom / Atom Ultra / Core i500 / Core 500 U/H/V except below) | 2 | 5,120 × 2,880 @ 240 Hz | 6.0 | Gen 4×2 | no Elementalist |
| 12 (Core 500) | 2 | 5,120 × 2,880 @ 240 Hz | 6.0 | USB4 Gen 3×2 (40 Gbps) | no Elementalist, line C |

- **DI-1 (M).** The overview presents the display tile as "Up to 16K@1200Hz" and "6 simultaneous native" for the platform. Only 2 of 107 SKUs reach either figure. The generator ties both to the number of Elementalist tiles (`gpuTiles >= 4`), yet V1 puts the display engine on its own 14A-E tile and says "any GPU handles any display" (L1190). The X9-598HK (2 tiles) is capped at 8K@480 with 4 displays.

## 2. iDP link arithmetic (raw, before line coding)

| Quantity | Value |
|---|---|
| 15,360 × 9,600 @ 1,200 Hz | 1.77 × 10¹¹ pixels/s |
| at 24 / 30 / 96 bit per pixel | 4.25 / 5.31 / 16.99 Tbps |
| PCIe 6.0 ×16 (64 GT/s) × 3 | 3.07 Tbps per direction |
| PCIe 7.0 ×16 (128 GT/s) × 3 | 6.14 Tbps per direction |
| compression needed at 96-bit | ~5.5× (PCIe 6.0) / ~2.8× (PCIe 7.0) |

- **DI-2 (data).** The overview says VRV1/VRV2 codec transport is for "resolutions that would exceed PCIe 6.0 ×16×3 raw bandwidth" (L1197–L1198). That reads as if 16K@1200 itself fits raw. It doesn't at any bit depth over PCIe 6.0 (even 24-bit is 1.4× the link). Over PCIe 7.0 it fits raw only up to ~34 bits per pixel, so the headline 96-bit RGB+MCY mode always rides on VRV compression. "×16×3" also means 48 PCIe lanes on "a single cable" (L1195). These are numbers for the coordinator, not a ruling.

## 3. Thunderbolt and USB

- **DI-3 (L).** The Sony α section (L1119) says "USB-C and Thunderbolt 5". Every other mention, including the I/O tile and every SKU, says Thunderbolt 6. Real TB5 is 80 Gbps symmetric / 120 Gbps boost. V1's TB6 is 160 / 240, an exact 2× step, which is a consistent extrapolation.
- **DI-4 (L).** USB is split by family. Core 500 gets 40 Gbps (Gen 3×2); every other SKU, including phones, gets 80 Gbps (Gen 4×2). The overview I/O tile says "USB4 Gen 5" (L17). Real USB4 v2.0 tops out at 80 Gbps (120 asymmetric), so "Gen 4×2 (80 Gbps)" is the real-world name.
- **DI-5 (L).** On the X9 SKU, NVMe is "PCIe 6.0 NVMe · ~24 GB/s sustained". PCIe 6.0 ×4 is ~32 GB/s per direction raw (~30 usable), so ~24 GB/s is a plausible sustained figure. This is a consistency check that passes.
