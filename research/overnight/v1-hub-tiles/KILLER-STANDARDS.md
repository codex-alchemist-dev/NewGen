# Killer S1 radio standards vs the real 2026–2029 roadmap (Round 49, reference only)

Research only, not V2. Covers OPEN-QUESTIONS #37 (Wi-Fi 8 / BT 6.2+ / 5G-Advanced for a 2028 product; MIMO; 320 MHz band). Real-world dates and parts were web-checked. Nothing here is ruled; Francis decides.

## What V1 says (Killer S1 tile page and hub, verbatim)
- "Drives Intel® Killer™ Wi-Fi 7 (802.11be) across up to two X1 chips, quad-band each, for eight total simultaneous bands."
- "Bluetooth Core 6.2 and 5G Sub-6/mmWave cellular share the same tile and antenna-steering logic."
- Spec rows: "Channel Width | 320 MHz (5/6 GHz), 80/160 MHz (legacy)"; "MIMO | 8×8 capable per 2× chip configuration"; "Cellular | 5G Sub-6 + mmWave · 4G LTE · VoLTE".
- "Powers SONAR — Wake-on-Wi-Fi presence sensing that detects a user approaching before they touch the device."

## The real roadmap (web-checked)

| Item | Real status | Source |
|---|---|---|
| Wi-Fi 8 (IEEE 802.11bn) | IEEE approval expected **May 2028**. Wi-Fi Alliance certification expected to launch at **CES (January) 2028**. Chips ship before certification. | Wi-Fi NOW (Jun 2026) |
| First Wi-Fi 8 client chip | **Qualcomm FastConnect 8800** (MWC, Mar 2026): Wi-Fi 8, 11.6 Gbps peak PHY, first mobile **4×4** Wi-Fi radio, **Bluetooth 7** with High Data Throughput, UWB and Thread on one chip. Broadcom has also shown Wi-Fi 8 chips. | CNX Software, Qualcomm, heise |
| Wi-Fi 8 focus | Ultra High Reliability: latency, packet loss and range, rather than peak speed. | Qualcomm OnQ (Jul 2025), Tom's Hardware |
| Bluetooth | Core **6.2** released Nov 2025. Core **6.3** has since been released (Bluetooth SIG "Just released" blog; date not captured). Qualcomm markets "Bluetooth 7" on FastConnect 8800. | TechPowerUp, CNX, bluetooth.com |
| Cellular | 3GPP **Release 19** (5G-Advanced) frozen; Release 20 carries the last 5G-Advanced work plus the 6G study. Qualcomm X105 = 5th-gen 5G modem (Mar 2026). Qualcomm targets the first **6G** launches in **2029**. | FirstNet, 9to5Google |
| 320 MHz channels | In 802.11be, 320 MHz is defined **only in 6 GHz**. 5 GHz tops out at 160 MHz (240 MHz exists only as a vendor option). | IEEE 802.11be (general knowledge; matches CROSS-CHECKS note) |

## What it shows

1. **For a 2028 product, V1's radio set is one generation behind real 2026 parts.** A real client chip already shipped Wi-Fi 8 + "Bluetooth 7" + UWB + Thread in March 2026. V1's Wi-Fi 7 + BT 6.2 lines describe 2024–2025 silicon.
2. **V1's MIMO claim is real-world-plausible and ahead of today's phones and laptops.** "8×8 per 2× chip" = 4×4 per chip, which is exactly what FastConnect 8800 introduced as a mobile first. Two such chips on one package is the NewGen addition.
3. **"Eight total simultaneous bands"** (quad-band × 2): real Wi-Fi 7/8 radios are tri-band (2.4/5/6 GHz) or quad-band with 5 GHz split into low and high. Real access points go to penta-band (Qualcomm Dragonwing). So quad-band per client chip is a stretch but has a real basis.
4. **"320 MHz (5/6 GHz)"** says more than the standard allows: 320 MHz is 6 GHz only.
5. **SONAR is on-trend.** Real Wi-Fi sensing (802.11bf) and Qualcomm "Proximity AI" do similar presence and direction work. V1's wake-on-Wi-Fi presence fits that direction.
6. **Cellular.** "5G Sub-6 + mmWave" is right for a 2028 device. In 2028 that means 5G-Advanced (Rel-18/19); 6G devices only arrive from 2029.

## Options for Francis (none chosen)
- **A. Keep V1 as written** (Wi-Fi 7, BT 6.2), and treat 2028 as a conservative ship target.
- **B. Move up to the real 2028 set:** Wi-Fi 8 (802.11bn) with UHR, Bluetooth 6.3+ / "7"-class HDT, UWB + Thread, and 5G-Advanced (Rel-19), keeping 2× 4×4.
- **C. B plus a 6G-ready note** (Rel-20 6G arrives in 2029), since the cellular modem sits on the same tile.
- In every option, the 320 MHz row would read "320 MHz (6 GHz), up to 160 MHz (5 GHz)".

## Sources
- [Wi-Fi NOW: Wi-Fi 8 on track for 1H2028; certification January 2028](https://wifinowglobal.com/news-blog/wi-fi-8-standard-on-track-for-completion-in-1h2028-with-certification-scheduled-for-january-2028/)
- [CNX Software: FastConnect 8800 specs (Wi-Fi 8, 11.6 Gbps, 4×4, Bluetooth 7, UWB, Thread)](https://www.cnx-software.com/2026/03/03/qualcomm-wifi-8-solutions-fastconnect-8800-mobile-client-and-qualcomm-dragonwing-networking-platforms/)
- [Qualcomm FastConnect 8800 product page](https://www.qualcomm.com/wi-fi/products/fastconnect/fastconnect8800)
- [heise: Broadcom's first Wi-Fi 8 chips](https://heise.de/-10777473)
- [Tom's Hardware: Wi-Fi 8 focuses on reliability](https://www.tomshardware.com/networking/next-gen-wi-fi-8-focuses-on-reliability-instead-of-speed-ultra-high-reliability-initiative-boosts-performance-lowers-latency-and-packet-loss-in-challenging-conditions)
- [TechPowerUp: Bluetooth Core 6.2 released (Nov 2025)](https://www.techpowerup.com/342634/the-bluetooth-sig-releases-bluetooth-core-6-2-specifications)
- [Bluetooth SIG: Just released Bluetooth Core 6.3](https://www.bluetooth.com/de/blog/just-released-bluetooth-core-6-3/)
- [FirstNet: 3GPP completes Release 19, 6G work begins](https://firstnet.gov/newsroom/blog/3gpp-completes-release-19-while-progress-begins-6g-work)
- [9to5Google: Qualcomm X105 and 6G launches from 2029](https://9to5google.com/2026/03/01/qualcomm-debuts-first-wi-fi-8-ready-chip-6g-networks-2029/)
