# Deep dive: Atom phone gap vs a 2026 flagship phone SoC

V1 source: Atom Ultra 9 599HF SKU page + Atom Ultra 500 family page (main). Comparison: Qualcomm Snapdragon 8 Elite Gen 5 product brief (exact wording quoted). Eventide Atom ships Q2 2028, so a 2026 flagship is the floor, not the bar.

V1 framing to keep (verbatim): "One architecture. Now in your pocket." / "Two radios. One phone." / "The top phone tier — dual-ISP WiFi bonding is the signature, headline feature."

| Area | Snapdragon 8 Elite Gen 5 (brief wording) | V1 Atom Ultra 599HF | Gap? |
|---|---|---|---|
| Always-on sensing | "Sensing Hub: Dual Micro NPUs for audio, voice, and sensors"; "Dual Always-Sensing ISPs" | LPNPU 88 TOPS always-on, GNA 6 TOPS, SONAR; no IMU/ALS/hinge owner | **Yes → A2** (sensor hub with micro-NPU; always-sensing camera path could live in A2 or IPU) |
| Positioning | "Concurrent GPS, Glonass, BeiDou, Galileo, QZSS, NavIC"; "Triple frequency GNSS (L1/L2C/L5)" | none | **Yes → C6** (match triple-frequency) |
| Satellite | "Fully integrated NB-NTN support" | none | **Yes → C6** |
| UWB | "Integrated Ultra Wideband (UWB)"; "IEEE 802.15.4z, FiRA, CCC" | none | **Yes → B4** (CCC = digital car keys; Ford synergy) |
| NFC | not in brief (separate chip on phones) | none | B4 option (phones need it somewhere; package or board) |
| Secure element | "Secure Processing Unit (SPU)... Strongbox" | PSM: EGP + Pluton 2.1 + CSME, FIPS 140-3 L2 | Covered (PSM ≥ SPU). iSIM (B5) is the extra. |
| Modem | X85, 12.5 Gbps DL, Rel-18 | Killer S1 5G Sub-6 + mmWave + LTE | Covered; Rel-18/NTN detail → C6 |
| Wi-Fi/BT | Wi-Fi 7, 5.8 Gbps, BT 6.0 | Wi-Fi 7 quad-band (8 bands DX), BT 6.2 | **Eventide ahead** |
| ISP | "Triple 20-bit AI-ISPs" | IPU 8.2, 160-201 MP, Sony native | Covered |
| Storage | UFS 4.1 | UFS 5.0 ~7 GB/s | **Eventide ahead** |
| Memory | LPDDR5x up to 24 GB | LPDDR6X-9800 up to 28 GB, in-band ECC | **Eventide ahead** |

## Atom-specific shortlist (in order)
1. **A2 Sensor hub with micro-NPU** (lets LPNPU sleep; the 599HF page states Supersaver 0.05 W "assured minimum running power", and a 50-200 µW hub fits inside that, whereas waking LPE for every IMU sample does not).
2. **C6 GNSS triple-frequency + NB-NTN** (a phone cannot ship without positioning; NTN is now in the modem on every flagship).
3. **B4 UWB (802.15.4z, FiRA, CCC) + Thread + NFC** in Killer S1. On DX parts, two Killer S1 chips could even carry two UWB radios for angle-of-arrival without extra antennas (S, needs antenna co-design).
4. **B5 iSIM** inside PSM (board space on HF foldables).

## How it fits V1's Atom story
All four land in tiles Atom already carries (LP Island, Killer S1, PSM), so the 14-tile count on 599HF does not change. That keeps V1's phone framing intact and only fills the table-stakes holes.

## Power check for the sensor hub (A2), from c3_a2_numbers.out
V1 Darkmont minimum is 0.18 W per core. If the LPE handles sensors by waking at 50-200 Hz for 0.5-1 ms bursts, that alone is 9-18 mW, i.e. **18-36% of the 599HF's 0.05 W Supersaver budget** (and that ignores wake/sleep overheads). A dedicated hub runs at ~0.1-0.5 mW continuous (0.2-1% of the budget). This is the strongest single number for adding A2 to Atom.

> **Update (round 102):** a shipping discrete hub (Bosch BHI260AB, 1.8 V) does IMU fusion at ~1.0 mA (~1.8 mW) at 100 Hz, 8 µA standby. Quote A2 as ~0.05-0.5 mW batching and ≤~2 mW with continuous fusion. That is still 5-10× below LPE wakes. See round102/107-A2-ASSUMPTION-AUDIT.md.
