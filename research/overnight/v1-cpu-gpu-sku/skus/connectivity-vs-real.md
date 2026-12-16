# Wireless per SKU (Wi-Fi, Bluetooth, cellular) vs the real 2026–2028 timeline

This is research only, not V2. Real dates were web-checked on Dec 16 2026 (R39). The missing-tiles folder already has Wi-Fi 8 readiness as a tile idea (`missing-tiles/03-CATEGORY-C-FUTURE-TECH.md` C9, rank 16) and a radio-energy study (`round26/38-RADIO-ENERGY-SOC.md`). This file stays at SKU level and doesn't repeat them.

## V1 per family (generator output, all 107)

| Family | Wi-Fi | Radios | Bluetooth | Cellular |
|---|---|---|---|---|
| Atom 500 (24) | Killer Wi-Fi 7 (802.11be) via Killer SignalBoost S1 | 1× X1 (4 bands) | Core 6.2 | 5G Sub-6 / mmWave, 4G LTE, VoLTE |
| Atom Ultra 500 (25) | same | 1× X1; **2× X1 (8 bands) on DX/DXL/DXXL** | Core 6.2 | same |
| Core 500 (12) | same | 1× X1 | Core 6.2 | same |
| Core i500 (20) | same on H/HX/HK; **"Not present (Killer S1 tile disabled)" on 8 F/T** | 1× X1 / — | Core 6.2 / — | Not present |
| Core Ultra 500 (20) | same | 1× X1 | Core 6.2 | same as Atom |
| Core Xeon 500 (6) | same | 2× X1 (8 bands) | Core 6.2 | same as Atom |

## Real timeline (R39)

| Item | Date | Source |
|---|---|---|
| Wi-Fi 8 (802.11bn) | Standard on track for 1H 2028; **Wi-Fi Alliance certification scheduled for Jan 2028**. Broadcom shipped the first Wi-Fi 8 chips in 2025. Qualcomm FastConnect 8800 (MWC 2026): Wi-Fi 8, 4×4, 11.6 Gbps, consumer products by end 2026 | Wi-Fi NOW; heise; PurePC |
| Bluetooth | Core 6.2 released Nov 2025; **Core 6.3 released 6 May 2026**. FastConnect 8800 markets "Bluetooth 7.0" HDT (2 → 7.5 Mbps), a vendor name not yet SIG-confirmed in what I found | TechPowerUp; Bluetooth SIG; PurePC |
| 6G | 3GPP Release 21 (first 6G release) final ASN.1 freeze **March 2029**. Commercial 6G comes after that | Qualcomm OnQ |

## Findings

- **CN-1 (M): V1 launches in 2028 on Wi-Fi 7, the year Wi-Fi 8 is certified.**
  - All 99 SKUs with a Killer tile print Wi-Fi 7 (802.11be) with Q2 or Q4 2028 launch dates.
  - Real Wi-Fi 8 certification is scheduled for Jan 2028, and Wi-Fi 8 client silicon (FastConnect 8800) reaches consumer products by end 2026.
  - So a 2028 flagship platform on Wi-Fi 7 would be a generation behind real 2027–28 laptops and phones.
  - Missing-tiles C9 already carries the Wi-Fi 8 idea; this is the SKU-sheet side of it.
- **CN-2 (L): Bluetooth Core 6.2 is already superseded.** 6.3 shipped in May 2026, and a vendor "7.0" exists. A 2028 part printing 6.2 reads as a 2025 spec.
- **CN-3 (Backed): 5G, not 6G, is right for 2028.** The first 6G release freezes in March 2029, so "5G Sub-6 / mmWave" fits a 2028 launch. *Extend:* "5G-Advanced" wording, and RedCap/NTN satellite are absent (missing-tiles lists GNSS/satellite among the things V1 never mentions).
- **CN-4 (Strength): dual radios on the phone flagships and Xeon.** 2× X1 (8 bands) on DX/DXL/DXXL and Xeon ("Two radios. One phone.") has no real phone equivalent at the radio-chip level. This is already **Backed** in naming-story. IO-2 (Xeon lists 2 chips vs 1 Killer tile) still applies.
- **CN-5 (pointer).** The 8 Core i500 F/T parts disable Killer S1 entirely (no Wi-Fi, no Bluetooth). That fits their "Desktop" vertical (TS-2), where Wi-Fi is often a separate card.

## Extend openings

- **E-CN-a.** Wi-Fi 8 (802.11bn) plus Bluetooth 6.3/7-class on the Killer S1 SKU line, matching the real 2028 timeline (with missing-tiles C9).
- **E-CN-b.** "5G-Advanced + NTN satellite" on the phone families.
