# 17–18 · Killer SignalBoost S1 and the PSM tile

Overnight research dossier, product research only. **G** grounded, **S** speculation.

## V1 baselines

**Killer SignalBoost S1 (Tile/KillerS1, 14A-E, Intel × OPPO/BBK)** · "Eight Bands. One Intelligence." Quad-band WiFi 7 per chip (2× 5 GHz, 1× 2.4, 1× 6 GHz), up to 2 chips = 8 bands, 11.5 Gbps combined, 320 MHz, 4K-QAM, MLO gaming band (~8 ms) + bulk band, Killer Prioritization / Intelligence Engines, DoubleShot Pro, OPPO X1-derived Dynamic Signal Source Changer, +25% TX, AI LinkBoost ("200ms before congestion"), Cloud Game Signal Algorithm, Bluetooth Core 6.2 LLL (<8 ms controller, <20 ms audio, LDAC/aptX Lossless/LC3), BT mesh, 5G Sub-6 + mmWave + LTE/VoLTE/EN-DC, SONAR (<10 mW on LPNPU), 2× S1 = full 8×8 MIMO, +6 dB diversity. Floorplan: 2 Killer S1 on X9.

**PSM (Tile/PSM, 14A-E)** · "Security Beneath the Software." Dual root of trust: **EGP** (Eventide Guardian Protocol, for Alloy OS: AES-256 on-tile key vault, measured boot, per-app attestation, anti-rollback counters, HMAC'd measurement cache) and **Microsoft Pluton 2.1** (TPM 2.1, BitLocker, Hello, FIPS 140-3 L2). **CSME 2.0** (AMT out-of-band, HW DRM, signs all tile firmware), vPro, **TDT** with an NPU on the PSM tile (150+ MITRE ATT&CK behaviours), Boot Guard, CET, Key Locker, VT-d, **SGX-NG**, NIST SP800-193, EAL 3+; hub adds Platform PUNIT (all-tile sleep/wake sequencing). Already kept elsewhere: GPU confidential computing (inline AES-XTS off-tile, attestation through this tile), domain-isolated CPU predictors, TRNG split (security tile + CPU clusters).

## Scan (standards and real products)
| Item | Status |
|---|---|
| IEEE 802.11bn "Wi-Fi 8" (Ultra High Reliability) | in development, targeted ~2028: multi-AP coordination, seamless roaming, lower latency at the tail |
| 3GPP Rel-17/18 NTN | 5G direct-to-satellite (messaging, then data) in standards and early phones |
| Bluetooth 6.0 Channel Sounding (2024) | secure phase-based ranging to ~cm-class accuracy |
| UWB (FiRa) | secure ranging, digital keys |
| NIST FIPS 203/204/205 (Aug 2024) | ML-KEM, ML-DSA, SLH-DSA post-quantum standards; CNSA 2.0 requires PQC firmware signing on a 2025–2030 timeline |
| OCP Caliptra 2.x | open-source silicon root of trust with PQC (adopted by major CPU/GPU vendors) |
| Intel TME-MK / TDX / TDX Connect (TDISP) | multi-key memory encryption, confidential VMs, trusted device assignment |

## Speculation loops · Killer S1
**W1 · Wi-Fi 8-ready S1 (G roadmap).** For a 2028 product, make the S1 802.11bn-capable: multi-AP coordinated scheduling and seamless roaming attack exactly the tail latency the Killer engine fights today. Keeps V1's "<30 ms under load" promise honest in crowded spaces.

**W2 · Sky Link (S, grounded standard).** 3GPP NTN in the S1's 5G modem: direct-to-satellite messaging and low-rate data when no WiFi or cell exists. Fits "mobile supercomputer" and Atom phones.

**W3 · Trusted proximity (G/S).** Bluetooth Channel Sounding + UWB ranging signed into the PSM tile: walk-away lock, phone-as-key, and SONAR fused with ranging so presence is both private and spoof-resistant.

**W4 · Deterministic gaming slot (S).** Use 802.11bn coordinated scheduling plus the HWTD network channel (V1) to reserve a periodic airtime slot for the game flow, the WiFi analogue of the BT 6.2 "1 ms every 7.5 ms" controller slot V1 already describes.

## Speculation loops · PSM
**P1 · Quantum-safe EGP (G).** ML-KEM / ML-DSA in hardware for EGP's attestation, key wrapping and the firmware signing chain CSME enforces, hybrid with classical crypto. CNSA 2.0 makes this mandatory for government-deployable systems in Eventide's time frame, and V1 already claims "Government deployable".

**P2 · Caliptra-based EGP core (G/S).** Build EGP on an open, auditable root of trust core (Caliptra lineage) so "Intel-developed" EGP is also inspectable. Strengthens the V1 "eliminates vendor lock-in" argument for Xeon 500.

**P3 · Every tile a trusted device (S, grounded protocol).** Extend the kept GPU confidential computing to HNPU, BionzXR, IPU and Klangkerne via TDISP-style device attestation and per-context keys, with TME-MK-class multi-key encryption on ZAM for CPU domains. V1's "Hardware-Attested AI Inference" use case then covers the NPU path end to end.

**P4 · PUF-rooted keys (G).** Derive EGP's master keys from an SRAM/ring-oscillator PUF instead of storing them in on-tile NVM: no key at rest to probe. Intel has published PUF circuits; commercial SRAM PUFs ship.

**P5 · Shared-cache side-channel fence (S).** Tie PSM domains to Kache Lanes (04 dossier K2) so different security domains never share Kache ways, the cache-level counterpart of the kept domain-isolated CPU predictors.

## Verdicts (proposals, Francis decides)
| # | Item | Type | Strength |
|---|---|---|---|
| W1 | Wi-Fi 8-ready | G | Strong |
| W2 | Sky Link NTN | S (G std) | Medium-strong |
| W3 | Trusted proximity | G/S | Medium |
| W4 | Deterministic gaming slot | S | Medium |
| P1 | Quantum-safe EGP | G | Strong, compliance-driven |
| P2 | Caliptra-based EGP | G/S | Medium |
| P3 | Every tile a trusted device | S | Strong |
| P4 | PUF-rooted keys | G | Medium |
| P5 | Kache side-channel fence | S | Medium |
