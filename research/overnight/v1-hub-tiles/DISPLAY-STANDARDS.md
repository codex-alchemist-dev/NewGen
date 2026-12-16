# Display output standards vs the real roadmap (Round 53, reference only)

Research only, not V2. This adds the real-standards side to OPEN-QUESTIONS #35. The link arithmetic is in [DISPLAY-LINK](DISPLAY-LINK.md) and #52; the V1 quotes are in [dossier 07](dossiers/07-Display.md). Web-checked. Nothing is ruled; Francis decides.

## What V1 lists (I/O comparison table and catalog)
- iDP 1.0: "16K (16384×9600) 1200 Hz", up to 96-bit, PCIe 6.0 ×16×3.
- DisplayPort: "DP 2.1b UHBR20 · 16K (16384×9600) 480 Hz, 32-bit, DisplayPort ×2".
- eDP: "eDP 1.6 · 8K 144 Hz". The catalog has "eDP 1.5" and "Intel×Sony eDP 2.0 (over PCIe 7.0)".
- HDMI: "HDMI 2.2 · 10K (10240×4320) 120 Hz". The catalog has "HDMI 2.1 FRL".

## The real standards (web-checked)

| Item | Real status | Source |
|---|---|---|
| HDMI 2.2 | Full spec released **June 2025**: 96 Gbps over new "Ultra96" cables. **16K60 and 12K120 need chroma subsampling.** First devices are expected in **2027**. | Tom's Hardware (Jun 2025), PCGH / Wccftech |
| DisplayPort | **DP 2.1b** is still the latest version: UHBR10 / 13.5 / 20, 80 Gbps over 4 lanes, DP54 / DP80 / DP80LL cables (DP80LL reaches ~3 m at UHBR20). VESA's own examples top out at 10K60 (24-bit) and 10K72 (30-bit) uncompressed. No DP 2.2 or 3.0 had been announced as of VESA's Nov 2025 briefing. | VESA DP Tech Update 2025 briefing (PDF) |
| eDP | VESA's briefing refers to **eDP 2.0** (with DP 2.1a as the base for its automotive extension). So **"eDP 2.0" is a real VESA name.** "eDP 1.6" was not found in this check. | VESA briefing |

## What it shows

1. **HDMI 2.2 is a correct 2028 pick.** 2.2 is final and devices arrive from 2027. The catalog's "HDMI 2.1 FRL" is the outdated row. "10K120" on 96 Gbps needs DSC (DISPLAY-LINK), which fits real HDMI 2.2 practice.
2. **DP 2.1b is still the newest DisplayPort, so V1 is current.** "16K 480 Hz 32-bit" over 2× UHBR20 still needs ~15:1, which is question #52. Real VESA examples stop at 10K uncompressed.
3. **eDP naming.** The catalog's "eDP 2.0" matches a real VESA version, while the tile page's "eDP 1.6" was not found. A grounded internal panel row would be "eDP 2.0". "Intel×Sony eDP 2.0" would then collide with the real VESA eDP 2.0, which strengthens the case for V1's own "iDP 1.0" name for the in-house link.
4. **iDP stays NewGen's own.** No real standard comes near 16K1200. iDP over PCIe 6.0 ×16×3 (3.07 Tbps) or an optical iDP (dossier 07 question 3) is the right place for that claim.

## Options for Francis (none chosen)
- **eDP row:** A "eDP 2.0" (real VESA version); B keep "eDP 1.6".
- **Catalog HDMI:** align it to HDMI 2.2 (hub and tile already say 2.2).
- **In-house link name:** keep "iDP 1.0" (avoids a clash with VESA eDP 2.0), or keep "Intel×Sony eDP 2.0" as a co-brand.
- **DP row:** see #52 (lower the 16K480 figure, or credit VRV compression).

## Sources
- [Tom's Hardware: HDMI 2.2 final spec, Ultra96, 16K/12K with chroma subsampling (Jun 2025)](https://www.tomshardware.com/tech-industry/hdmi-2-2-is-here-with-new-ultra96-cables-up-to-16k-resolution-higher-maximum-96-gbps-bandwidth-than-displayport-backwards-compatibility-and-more)
- [PCGH: HDMI 2.2 devices likely in 2027](https://www.pcgameshardware.de/Monitor-Display-Hardware-154105/News/HDMI-2-2-96-Gbps-Geraete-2027-Bericht-1545751)
- [Wccftech: first HDMI 2.2 devices expected in 2027](https://wccftech.com/first-devices-with-the-hdmi-2-2-interface-expected-to-arrive-in-2027/)
- [VESA DP Tech Update 2025 press briefing (Shenzhen, PDF)](https://vesa.org/wp-content/uploads/2025/11/VESA-DP-Tech-Update-2025-Press-Briefing-Shenzhen_CN.pdf)
