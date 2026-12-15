# Dossier 11 — Killer SignalBoost S1 (wireless tile)

Source: `main` @ e240fba. `Tile_KillerS1.txt`, `HUB.txt:1271-1309`, catalog `killers1`, `tile-sizes.js` (compact variant).

## 1. What it is
Intel Killer × OPPO Semiconductor (BBK) wireless tile on **Intel 14A-E**: quad-band Wi-Fi 7 per chip, up to 2 chips (8 bands) on X500-class and Atom Ultra DX, Bluetooth Core 6.2, integrated 5G Sub-6 + mmWave modem, Killer Prioritization/Intelligence engines, OPPO AI LinkBoost, and "Intel SONAR" Wi-Fi presence radar (compute on LPNPU).

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Eyebrow | "Wireless · Killer SignalBoost S1 · Intel × OPPO · Intel 14A-E" |
| Kicker | "INTEL × OPPO" |
| Headline | "Eight Bands. / One Intelligence." |
| Lede | "Intel Killer's gaming network intelligence meets OPPO Semiconductor's signal engineering expertise in a single integrated tile…" |
| Badges | "Intel × OPPO" · "BBK Electronics" · "WiFi 7 (802.11be)" · "Bluetooth Core 6.2" · "5G mmWave + Sub-6" · "SONAR Presence" · "Intel 14A-E" |
| Stats | "8 WiFi Bands — 2× chip configuration" · "11.5 Gbps Combined" · "360° LinkBoost Coverage" · "<30ms Gaming Latency — With Killer Engine active" |
| Section heads | "Intel Killer × OPPO SignalBoost" · "WiFi 7 (802.11be) & Multi-Link Operation" · "Bluetooth Core 6.2: A New Era of Low-Latency Wireless Gaming" · "Dual-Chip Configuration: Eventide Standard vs. X500 Class" · "Intel SONAR: WiFi Signal as Presence Radar" · "5G Integration: Sub-6 & mmWave Dual-Mode" · "Killer Intelligence Center: Software Control" · "Complete Specifications Reference" · "Optimized Use Cases" · "The Wireless Foundation of Eventide" |
| Closing chips | "INTEL KILLER × OPPO" · "EVENTIDE WIRELESS PLATFORM" · "INTEL 14A-E" |
| Hub (`HUB.txt:1272-1286`) | "Wireless · Intel × OPPO/BBK · 14A-E" / "Killer SignalBoost S1" / "Intel® Killer™ × OPPO SignalBoost S1 · Intel 14A-E · Up to 2× chips" / "…maintaining consistent <30ms gaming latency even under maximum network contention." |
| Hub chips | "INTEL KILLER" · "OPPO SEMICONDUCTOR" · "BBK ELECTRONICS"; stats "8 WiFi bands (2× chip)" · "7 WiFi Generation" · "360° LinkBoost Antenna" |
| Catalog | tagline "Eight bands. One intelligence."; "across up to two **X1** chips"; "Powers SONAR — Wake-on-Wi-Fi presence sensing" |

## 3. Specs (tile page reference table)
Wi-Fi 7, quad-band/chip (2×5 GHz, 1×2.4, 1×6); dual = 8 bands (4×5, 2×2.4, 2×6); 320 MHz "(5/6 GHz)"; 4K-QAM; 5.8 Gbps single / 11.5 Gbps dual; full MLO; "8×8 capable per 2× chip configuration"; +25 % TX, 115 m coverage; BT Core 6.2 dual-mode; LE min latency 2–4 ms; LLL <8 ms controller / <20 ms audio; codecs aptX Lossless, LDAC, LC3, SBC; mesh <100 ms; LE range ~240 m; 5G Sub-6 "3GPP Release 16+ · up to 300 Mbps", mmWave FR2 gigabit sub-500 m, EN-DC, 3× Sub-6 CA, VoLTE; SONAR "~3m range · LPNPU-driven", "<10 mW continuous"; antenna 1× or 2× 360° LinkBoost; package "FOveros 2.0 Photonic Substrate"; power idle <50 mW, active Wi-Fi 7 ~800–1200 mW (dual 8×8), BT LLL ~120 mW. Killer Intelligence Center: Network Monitor, App Priorities, Game Mode, AI Learning, Traffic Visualization, Manual Override, Band Steering, Power Profile. Tech names: Killer Prioritization Engine, Killer Intelligence Engine, DoubleShot Pro, Dynamic Signal Source Changer, AI LinkBoost, Cloud Game Signal Algorithm.

Family placement: X500-class dual; Core Ultra single (implied "Eventide Standard"); Atom 500 "Single, compact Killer S1 (4 bands)"; Atom Ultra DX "full-size dual Killer S1 (8 bands)" — "Signature dual-ISP WiFi bonding".

## 4. Connections
LPNPU (SONAR compute), Display (SONAR wake/dim), Klangkerne (BT audio codecs), Thread Director/AFFINITY (power profile), PSM (none stated), OPPO (NewGen member company).

## 5. Lineage
Intel Killer ("over a decade"; "15+ years"); OPPO "Reno13 series (2024) introduced the X1 SignalBoost chip".

## 6. Inconsistencies & errors
1. **S1 vs X1**: catalog says "two X1 chips"; X1 is OPPO's phone chip; Eventide's is S1.
2. **8×8 MIMO vs 5.8 Gbps/chip**: 5.76 Gbps = 2 streams × 320 MHz × 4K-QAM. Two chips → 4 streams, not 8×8. True 8×8 at 320 MHz would be ~23 Gbps per chip.
3. **320 MHz on 5 GHz**: real Wi-Fi 7 allows 320 MHz only in 6 GHz.
4. **BT history**: "Bluetooth Core 6.2 (approved 2024)" — real: 6.0 Sep 2024, 6.1 2025, 6.2 late 2025 (verify). **LC3** is LE Audio's codec from 2020 (BT 5.2), not "6.2's new mandatory codec". **"Low-Latency LE (LLL)"** is not a real SIG profile. "40 channels… 1600 times per second" mixes LE (40 ch) and Classic (79 ch, 1600 hops/s).
5. **SONAR details differ from LPNPU page**: 5/6 GHz + <10 mW here vs "WiFi 6 / 6E" + "Negligible" there. Naming: "Intel SONAR" here vs "SONAR (Signal Observation and Nearfield Analysis Radar)" there.
6. **"Bluetooth 6.2 Mesh"** — Bluetooth Mesh is a separate SIG spec.
7. **5G release**: Rel-16+ for a 2028 chip; 5G-Advanced (Rel-18/19) or early 6G would be expected.
8. **Wi-Fi 8** (802.11bn, UHR) is expected around 2028; V1 ships Wi-Fi 7.
9. "Eventide Standard vs X500 Class" — hub family cards never say which non-X SKUs get one chip; Atom Ultra DX dual contradicts "X500 class" exclusivity.
10. "Dual 5G mmWave on-device backup" implies two modems; spec says one integrated modem.

## 7. Derived
- Catalog box 4.6×5.2 ×1.96 ≈ 46.9 mm² (compact 3.1×3.5 ×1.96 ≈ 21.3 mm²).
- SONAR <10 mW vs LPNPU peak 1.4 W → SONAR uses ≤0.7 % of LPNPU peak.

## 8. Open questions
1. Upgrade to Wi-Fi 8 / BT 6.x / 5G-Advanced for 2028?
2. Fix MIMO/stream math (2×2 per chip, or real 4×4/8×8 with higher Gbps)?
3. SONAR owner and bands (Killer RF + LPNPU compute)?
4. Single vs dual chip by family?

## Web-check addendum (Dec 15 night)
- 320 MHz channels exist only in **6 GHz** ([Zebra](https://docs.zebra.com/us/en/mobile-computers/software/wi-fi-7-android-devices-in-cisco-wlan-infrastructure/c-wifi7-wi-fi-7-devices-capabilities-and-features/c-wifi7-320-mhz-channels.html)). §6.3 confirmed.
- Bluetooth Core 6.2 was released in **November 2025**, after 6.1 in May 2025 ([CNX Software](https://www.cnx-software.com/2025/11/05/bluetooth-6-2-gets-more-responsive-improves-security-usb-communication-and-testing-capabilities)). Its real features are shorter connection intervals down to 375 µs, Channel Sounding amplitude-attack resilience, USB bulk serialization for LE Audio, and an over-the-air test mode. LC3 dates from Bluetooth 5.2 / LE Audio (CES 2020) ([Wikipedia](https://en.wikipedia.org/wiki/LC3_(codec))). §6.4 confirmed. 6.2's 375 µs interval is a real hook for the low-latency audio story.
