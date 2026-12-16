# Round 9: networking and wireless against V1's Killer S1 (all proposed)

> **Merge note (consolidation pass):** G1+N1 = round 1's **C6**, U1+T1+F1 = **B4**, W1 = **C9**, iSIM = **B5**. This round re-derived them from the S1 side with V1 quotes and numbers; they are the same proposals, not new ones.

Research only, not V2. Francis decides every item. Numbers come from `wireless_model.py` / `.out` (**A** = my assumption, **G** = public or V1 figure).

## V1 baseline (verbatim, Killer S1 tile page + SKU pages)

- **Wi-Fi.** "WiFi 7 (802.11be) · Quad-band per chip", "320 MHz", "4K-QAM", "Full MLO", "5.8 Gbps" per chip, "11.5 Gbps" dual (X500 class, Atom Ultra "DX").
- **Bluetooth.** "Bluetooth Core 6.2 · Dual-mode LE+BR/EDR", LLL "<8ms controller, <20ms audio", enhanced CIS, mesh.
- **Cellular.** "5G Sub-6 3GPP Release 16+", "5G mmWave (FR2)", EN-DC, "Up to 3× Sub-6 carriers", VoLTE. Core i500 SKUs: "Cellular Not present". V1 also says: "fully software-configurable … allowing operators to push firmware updates for new 5G standards (e.g., 5G Advanced) without hardware redesign."
- **SONAR.** "WiFi Doppler radar · ~3m range · LPNPU-driven", "<10 mW continuous".
- **Other.** "Process Node Intel 14A-E", idle "<50 mW". The 2.4 GHz section names Zigbee only as an interference source.

**V1 grep (all page text + 107 SKU pages, scripts stripped), zero hits:** UWB, NTN/satellite, 6G, Wi-Fi 8/802.11bn, Thread/Matter/802.15.4, 802.11bf, GNSS/GPS, eSIM/iSIM, NFC, Channel Sounding.

## Reference points (checked live)

- **Wi-Fi 8 (802.11bn UHR)** ([TechSpot](https://www.techspot.com/article/3103-wifi-8/)):
  - No peak-rate increase over Wi-Fi 7. The aim is "more reliable, lower-latency" links.
  - Features: Multi-AP coordination, Co-BF, Co-SR, ELR/dRU, UEQM, and Single Mobility Domain roaming.
  - Ratification is given as Sept 2028. First phones and routers are expected late 2026/2027, from Broadcom, Qualcomm FastConnect 8800 and MediaTek Filogic 8000.
- **3GPP** ([FirstNet](https://firstnet.gov/newsroom/blog/3gpp-completes-release-19-while-progress-begins-6g-work)):
  - Rel-19 was frozen in Dec 2025, with NR-NTN enhancements and IoT-NTN.
  - Rel-20 is 6G *studies* only. "R21 will provide the first normative 6G specifications."
- **UWB 802.15.4ab** ([ST/ABI white paper](https://www.st.com/resource/en/white_paper/whitepaper-ieee-802-15-4ab-unlocking-uwb-potential.pdf)):
  - Narrowband-assisted multi-millisecond ranging gives +18 dB per MMS, and up to +30 dB link budget.
  - Range goes to "several hundred meters".
  - Adds standardized sensing: presence, gesture and vital signs.
  - Completion is expected in 2026.
- **iPhone 17 (all models)** ([MacRumors](https://www.macrumors.com/2025/09/09/iphone-17-n1-chip/)): Apple's own N1 chip "supports Wi-Fi 7, Bluetooth 6, and Thread". Not re-checked tonight: satellite SOS/messaging on iPhone and recent Galaxy, and UWB on iPhone Pro and Galaxy Ultra. These are well-known features, but I didn't confirm them live.

## Coverage and proposals

| Item | V1 coverage | Verdict | Proposed addition |
|---|---|---|---|
| **Wi-Fi 8 (UHR)** | Wi-Fi 7 + MLO; Killer "Low-Latency Gaming Band", DoubleShot Pro | **Partial.** V1's Killer story already targets what UHR standardizes (reliability, latency) | **W1. Wi-Fi 8 UHR on the S1** (baseband + MAC rev; same 320 MHz / 4K-QAM RF, A). Multi-AP coordination and SMD roaming plug straight into Killer Intelligence ("Smart AP Selection"). Timing: products late 2026/27, standard 2028, so it is "Wi-Fi 8-ready" in the product's lifetime. Francis's call whether V1's product year carries it. |
| **NTN / satellite direct-to-device** | "5G Advanced" via firmware; nothing on NTN | **Gap** (part of it fits V1's own firmware claim) | **N1. NR-NTN (Rel-19) on the S1 modem.** Firmware alone can't do all of it. LEO Doppler is ±40–50 kHz at 1.6–2 GHz, so the phone needs its own position + ephemeris pre-compensation (→ G1). Path loss is 154–162 dB against ~120–130 dB for terrestrial, at a 23 dBm power-class-3 PA. That gives messaging and low-rate data; it is not broadband. It needs L/S-band (NTN band) support in the RF front-end. Every cellular SKU. |
| **GNSS** | None | **Gap** | **G1. Dual-frequency GNSS (L1+L5) receiver on the S1.** It is also the timing source N1 needs. Continuous tracking at ~15 mW (A) would be 150 % of the PH1 standby budget. Batched at ~10 % duty it is ~1.5 mW, and the batching belongs in the **A2 sensor front-end** (same batching role as for the IMU). Every family. |
| **UWB (802.15.4ab)** | None. SONAR already does Wi-Fi Doppler presence at ~3 m | **Gap** (ranging). Sensing overlaps SONAR | **U1. UWB 802.15.4ab radio on the S1** (~1.5 mm² 14A-E with AoA chains, A). Ranging costs ~0.5 mW at 1 Hz and ~5 mW at 10 Hz (A). Its sensing mode is framed as an **extension of V1's SONAR**: centimetre-level presence, gesture and vital signs alongside SONAR's room-scale Doppler. BT 6.x handover to UWB saves power, per the white paper. Phones and laptops; Xeon optional. |
| **Thread / Matter** | None (Zigbee named only as interference) | **Gap (small)** | **T1. 802.15.4 Thread 1.4 radio** sharing the S1's 2.4 GHz front-end (~0.2 mm², A). Matter controller in software. Border-router mode (~9 mW listening, A) only on charger or laptops; phones run as a sleepy end device. PSM holds the Matter device-attestation keys, which fits V1's PSM isolation. |
| **Bluetooth Channel Sounding** | "Bluetooth Core 6.2". Channel Sounding entered the spec in Core 6.0, so V1's version already allows it | **Covered by version, not named** | Name it: phase-based distance ranging for find-my and for BT→UWB handover (U1). No silicon. |
| **Wi-Fi sensing (802.11bf)** | SONAR (proprietary Wi-Fi Doppler, <10 mW) | **Covered** | Optional: say SONAR interoperates with 11bf-standard sensing. No silicon. |
| **6G** | None. V1 is Rel-16+ with a 5G-Advanced firmware path | **Horizon only** | **X6. "6G-ready" front-end headroom** (FR3 7–24 GHz candidate band) is the most V1 could honestly claim, because the first normative 6G spec is Rel-21. Francis's call. I'd keep it out unless the product year moves past ~2029. |
| **NFC** (outside the asked list) | None | **Gap** on phones | **F1. NFC controller** with the payment secure element inside the PSM (Pluton/CSME already isolated, "active in standby"). Phones and tablets first. |
| **eSIM / iSIM** (outside the asked list) | None | **Gap** on cellular SKUs | **S1-iSIM. Integrated SIM in the PSM's secure domain** (no separate eUICC chip). Cellular SKUs only. |

## Short read

- **Biggest real gaps:** GNSS (G1), which also unlocks satellite (N1), and UWB (U1). V1's S1 has no positioning at all.
- **Cheapest wins:** Thread (T1) on the existing 2.4 GHz front-end; Channel Sounding and 11bf need only naming.
- **Wi-Fi 8** fits the Killer story well, but whether to claim it depends on the product year. 6G is a horizon claim only.
- **Phone power:** every new radio must duty-cycle through the A2 front-end and stay inside PH1's ~10 mW Connected Standby budget. Unbatched GNSS alone would blow it.
- **Area:** G1 + U1 + T1 + F1 ≈ 3–4 mm² of 14A-E on the S1 (A), the right node for RF per the node rule. A fit check on Atom's 12 × 10 mm package is still open, together with CAM1 from round 8.

> **Update (round 101):** Broadcom BCM4778 (7 nm) tracks L1+L5 at ~6 mW typical (4 mW L1 only), not the ~15 mW assumed here. Batched at ~10 % that is ~0.6 mW. See round101/106-G1-ASSUMPTION-AUDIT.md.
