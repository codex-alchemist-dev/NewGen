# SONAR vs real Wi-Fi sensing (Round 54, reference only)

Research only, not V2. Covers OPEN-QUESTIONS #28: whether SONAR is Killer RF plus LPNPU compute, and whether its band is Wi-Fi 7 rather than 6/6E. Web-checked. Nothing is ruled; Francis decides. V1 quotes come from [dossier 02](dossiers/02-LPNPU.md) and [dossier 11](dossiers/11-KillerS1.md).

## What V1 says (verbatim)
- LPNPU: "SONAR (Signal Observation and Nearfield Analysis Radar)"; "proximity sensing without the power cost of dedicated proximity hardware".
- LPNPU tile: range "~3 m"; "wakes the display from black screen at sub-100ms latency"; band "WiFi 6 / 6E"; method "Doppler analysis"; "Power Draw: Negligible"; "Privacy Impact: Zero imaging".
- Killer S1: "Powers SONAR — Wake-on-Wi-Fi presence sensing that detects a user approaching before they touch the device."
- Hub (LPNPU card): "running SONAR presence detection from WiFi signal analysis".

## The real precedent (web-checked)

| Item | Real status | Source |
|---|---|---|
| **Intel Wi-Fi Proximity Sensing** | Intel already ships this. **"Walk Away Lock"**: Wi-Fi senses that you left and locks the PC "in seconds". **"Wake on Approach"**: Wi-Fi senses your return and wakes the PC "in seconds". Available "on select new Intel platforms with Intel Wi-Fi 6E (Gig+)", eligible Evo and vPro designs, on Windows 11. | Intel Wi-Fi Sensing infographic (doc 765162) |
| IEEE 802.11bf (WLAN Sensing) | Published as **IEEE 802.11bf-2025**. It standardises sensing in the sub-7 GHz bands and at 60 GHz (DMG). | ANSI webstore listing, IEEE Beyond Standards |
| Qualcomm | FastConnect 8800 (Mar 2026) adds Wi-Fi sensing and "Proximity AI" for direction and distance. | KILLER-STANDARDS (Round 49) |

## What it shows

1. **SONAR has a direct Intel lineage that V1 never names.** V1's "WiFi 6 / 6E" band matches the real Intel Wi-Fi Proximity Sensing exactly, since that ships on Wi-Fi 6E. The band row looks like it was carried over from the real feature. That makes it a real "based on" line: SONAR is the next generation of Intel's Walk Away Lock / Wake on Approach.
2. **SONAR's step-ups over the real feature are clear.** Wake time goes from "in seconds" (real) to "sub-100 ms" (V1), roughly 10–30× faster. Detection moves from the Wi-Fi module's own sensing to LPNPU Doppler inference. V1 also adds a stated ~3 m range.
3. **Band.** The only radio on Eventide is Killer S1 (Wi-Fi 7). Real Intel sensing runs on 6E, and 802.11bf covers all sub-7 GHz bands, so SONAR on Wi-Fi 7 (with 6/6E as a fallback) is grounded. Using the 6 GHz band and 320 MHz channels improves range resolution: c / (2 × 320 MHz) ≈ 0.47 m, against ≈ 0.94 m at 160 MHz.
4. **Ownership.** The real split is the radio front-end in the Wi-Fi module plus host software. V1's Killer RF + LPNPU compute is the natural NewGen version and matches the hub ("LPNPU … running SONAR") and Killer ("Powers SONAR").
5. **Doppler check** (dossier 02): walking at 1 m/s at 5.5 GHz gives a round-trip shift of ~37 Hz. It is easy to detect, which is consistent with "negligible" power.

## Options for Francis (none chosen)
- **Band:** A "Wi-Fi 7 (6 GHz, 320 MHz), Wi-Fi 6/6E fallback"; B keep "WiFi 6 / 6E" (matches the real Intel feature); C "802.11bf WLAN Sensing on Wi-Fi 7".
- **Ownership line:** "Killer S1 radio + LPNPU inference" on both pages.
- **Lineage line (optional):** "Builds on Intel Wi-Fi Proximity Sensing (Walk Away Lock, Wake on Approach)". That gives the page a real "based on" anchor.

## Sources
- [Intel: Wi-Fi Proximity Sensing infographic (Walk Away Lock, Wake on Approach, Wi-Fi 6E)](https://cdrdv2-public.intel.com/765162/765162_Intel_Wi-Fi_Sensing_Infographic.pdf)
- [ANSI webstore: IEEE 802.11bf-2025](https://webstore.ansi.org/standards/ieee/ieee80211bf2025)
- [IEEE Beyond Standards: 802.11bf WLAN Sensing](https://standards.ieee.org/beyond-standards/ieee-802-11bf-aims-to-enable-a-new-application-of-wlan-technology-wlan-sensing)
- [arXiv: An Overview on IEEE 802.11bf](https://arxiv.org/pdf/2207.04859)
