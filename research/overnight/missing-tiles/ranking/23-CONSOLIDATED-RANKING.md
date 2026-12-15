# Consolidated ranking of every live proposal (rounds 1-13, all proposed)

This is research only, not V2. **Every item is proposed; Francis decides.** Scores are my judgment (A), computed in `rank_all.py`. Each item has:
- **Impact** (0-5) for the product.
- **Reach**: how many of the 6 families it helps.
- **Cost**: 0.5 for firmware on existing tiles, up to 5 for a big new tile.
- **Confidence**: 0.3 for speculative, up to 1 for grounded.

The two views use them like this:
- **Value** = impact × reach/6 × confidence ÷ cost.
- **Impact-led view** = the same without cost.

Withdrawn items aren't listed: Doze, DSP2, A6, A10, ST1-as-engine, and A2's standby %.

## Duplicates merged (found while consolidating)

Round 9's wireless items are round 1's candidates reached again from the S1 side:
- G1+N1 = **C6**
- U1+T1+F1 = **B4**
- W1 = **C9**
- iSIM = **B5**

Round 8's AUD3 = **B6**. Round 10's ST4 extends **B3**. Each appears once below, under both IDs.

## My morning top 10 (judgment, combining both views)

1. **B1 Memory tagging in ECC bits.** Top or near top in both views. 0.66 mm², every family.
2. **C2 PQC engine in the PSM.** 0.4 mm², every family, and the security story for the 2030s.
3. **A3 + MF1 Silicon lifecycle agents + in-field scan** (extends the approved 06E Island Sense Mesh + Edge Verify). This is the sensor and test layer that V1's TBM 5.0 and "factory-validated bin" already rely on.
4. ~~MF2 + MF3~~ **dropped: already decided** in FOveros 2.0 V2 (Known-good stack gate, Optical loopback test). The yield maths (~62 % → ~99.5 % good X9 packages) now supports that decision. In its place: **C6 (= G1 + N1) GNSS + satellite messaging**, which moves up from #8.
5. **TH2 Online thermal-path resistance.** Firmware on V1's existing sensors. It catches TIM/VC wear and gates the 2 kW dock ramp.
6. **ST4 + ST5 Inline storage crypto + crypto-erase.** A small extension of V1's PSM/Pluton.
7. **PW5 + PH5 Fuel gauge + brownout limit.** Every battery SKU.
8. **AUD1 Named capture path** (beamform → GNA → ambisonic). Firmware-cheap, every family.
9. **A2 Sensor front-end feeding GNA.** It also carries skin, hinge, free-fall and GNSS batching.
10. **DBG1 Cross-tile trace hub.** Debug for a 24-tile coherent photonic fabric.

**Flagship headline items.** These are narrow in reach, so they don't rank high on value, but they are the biggest X9 stories:
- **A4 + PW2** on-package 48 V with Intel DrGaN: ~84 balls vs ~5,000; ~99 W saved at 2 kW.
- **H1** ZAM row-grain activation: ~36 W at 2 kW.
- **C1** KV eviction + Kache placement on top of the kept XMX5 paged FP4 KV engine: 732 → 1,500 tok/s (2.05×, round 18 re-run).

## Value view (cost-weighted)

| # | ID | Proposal | Rounds | Impact | Reach /6 | Cost | Conf. | Value | V2 status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | TH2 | Online thermal-path resistance (TIM/VC/dock contact) | r12 | 3.0 | 6 | 0.5 | 0.8 | 4.80 | N |
| 2 | B1 | Memory tagging in ECC bits | r1 | 4.8 | 6 | 1.0 | 0.9 | 4.32 | N |
| 3 | C2 | PQC engine in the PSM | r1 | 4.4 | 6 | 1.0 | 0.9 | 3.96 | N |
| 4 | MF4 | Signed RMA black box in MRAM over CSME out-of-band | r13 | 2.0 | 6 | 0.5 | 0.9 | 3.60 | N |
| 5 | AUD1 | Named capture path (beamform -> GNA -> ambisonic) | r8 | 2.0 | 6 | 0.5 | 0.9 | 3.60 | N |
| 6 | TH1 | Virtual hotspot sensors (+ per-tier sensors if stacked) | r12 | 2.0 | 6 | 0.5 | 0.7 | 2.80 | E |
| 7 | ST4+ST5(+B3) | Inline storage crypto keyed from PSM + one-command crypto-erase | r1,r10 | 3.0 | 6 | 1.0 | 0.9 | 2.70 | N |
| 8 | XB6 | Killer S1 <-> Klangkerne Wi-Fi 7 direct audio + head pose | r14 | 1.5 | 6 | 0.5 | 0.8 | 2.40 | N |
| 9 | A3+MF1 | Silicon lifecycle agents + HWTD-scheduled in-field scan / NPU known-answer tests | r1,r13 | 3.9 | 6 | 1.5 | 0.9 | 2.34 | E |
| 10 | PW5+PH5 | Impedance fuel gauge + brownout current limit | r7,r11 | 3.0 | 5 | 1.0 | 0.9 | 2.25 | N |
| 11 | DBG1 | Cross-tile trace hub with global FOveros timestamp | r13 | 2.5 | 6 | 1.0 | 0.9 | 2.25 | N |
| 12 | A2 | Sensor I/O + batching front-end feeding GNA (incl. skin, hinge, free-fall inputs) | r1,r7,r12 | 3.0 | 5 | 1.0 | 0.9 | 2.25 | N |
| 13 | A9 | Camera privacy engine | r1 | 1.2 | 6 | 0.5 | 0.9 | 2.16 | N |
| 14 | TH4 | Ambient-masked fan control via GNA | r12 | 2.5 | 3 | 0.5 | 0.8 | 2.00 | N |
| 15 | P1 | PSM memory integrity + anti-replay | r5 | 2.5 | 6 | 1.0 | 0.8 | 2.00 | E |
| 16 | AUD2(+XB5) | Speaker-protection DSP (wH105 page credits Klangkerne with it) | r8,r14 | 1.5 | 4 | 0.5 | 0.95 | 1.90 | N |
| 17 | CAM2-4 | Genlock, S-Log3 preset, APV codec | r8 | 1.5 | 4 | 0.5 | 0.9 | 1.80 | N |
| 18 | PH2 | Instant verified cold/update boot via UFS 5.0 inline hashing | r7,r10 | 2.0 | 6 | 1.0 | 0.8 | 1.60 | N |
| 19 | P2 | Secure biometric mode on LPNPU | r5 | 1.5 | 4 | 0.5 | 0.8 | 1.60 | N |
| 20 | B5 | Integrated SIM in the PSM | r1,r9 | 1.0 | 4.5 | 0.5 | 0.9 | 1.35 | N |
| 21 | PH3+TH3 | Skin-temperature limits and predictive skin throttle | r7,r12 | 2.5 | 4 | 1.0 | 0.8 | 1.33 | N |
| 22 | ST1 | Storage-DMA front-end feeding the approved Elementalist engine + decoder IP for 97 Druid-only SKUs | r10 | 3.0 | 5 | 1.5 | 0.8 | 1.33 | E |
| 23 | C6=G1+N1 | Dual-frequency GNSS + NR-NTN satellite messaging | r1,r9 | 3.5 | 5 | 2.0 | 0.9 | 1.31 | N |
| 24 | ST3 | Battery-backed persistence domain | r10 | 2.5 | 5 | 1.0 | 0.6 | 1.25 | N |
| 25 | C1(+H4) | KV eviction + bandwidth-balanced KV placement in Kache gain-cell tiers on top of the kept XMX5 paged FP4 KV engine (2.05x vs kept, r18) | r1,r3,r18 | 3.4 | 4.5 | 1.5 | 0.7 | 1.19 | E |
| 26 | XB4 | Hexa RAW 6-channel path in IPU 8.2 (alpha0) | r14 | 2.0 | 5 | 1.0 | 0.7 | 1.17 | N |
| 27 | XB1 | Puretone + Skip-Scan feeder in the Display Engine (CRT-VR scan silicon) | r14 | 3.0 | 5 | 1.5 | 0.7 | 1.17 | E |
| 28 | PW3+PW4 | Charge-aware AFFINITY + bypass charging | r11 | 2.5 | 3 | 1.0 | 0.9 | 1.12 | N |
| 29 | PW1 | Dual-EPR input aggregation | r11 | 2.5 | 3 | 1.0 | 0.9 | 1.12 | N |
| 30 | B6=AUD3 | Audio-haptic waveform engine | r1,r8 | 0.8 | 4.5 | 0.5 | 0.9 | 1.08 | N |
| 31 | P3 | HNPU partitions as HWTD-schedulable cores | r5 | 2.0 | 4 | 1.0 | 0.8 | 1.07 | E |
| 32 | H1 | ZAM row-grain activation | r3 | 4.0 | 3 | 1.5 | 0.8 | 1.07 | N |
| 33 | R1-R7 | RAS bundle (poison, patrol scrub, chipkill ZAM, lockstep HWTD root, FOveros retry/sparing, Kache ECC) | r6 | 3.5 | 3 | 1.5 | 0.9 | 1.05 | E |
| 34 | B4=U1+T1+F1 | UWB 802.15.4ab (extends SONAR) + Thread + NFC | r1,r9 | 2.5 | 5 | 2.0 | 0.9 | 0.94 | N |
| 35 | PH1 | Phone-tier budget inside V1 Connected Standby | r7 | 3.5 | 2 | 1.0 | 0.8 | 0.93 | N |
| 36 | C9=W1 | Wi-Fi 8 UHR | r1,r9 | 2.1 | 6 | 1.5 | 0.6 | 0.84 | N |
| 37 | DSP3 | Display-pipe scaler/colour engine | r8 | 1.0 | 6 | 1.0 | 0.8 | 0.80 | N |
| 38 | CAM1 | In-chassis multi-sensor camera ports | r8 | 3.5 | 3 | 2.0 | 0.9 | 0.79 | N |
| 39 | A5 | DLB inside the HWTD for every family | r1 | 1.5 | 3.5 | 1.0 | 0.8 | 0.70 | N |
| 40 | A7 | Vision & XR pose unit (kHz IMU/VIO); warp itself already kept | r1 | 3.0 | 4 | 2.0 | 0.7 | 0.70 | E |
| 41 | CAM5 | Per-pixel night-video denoise | r8 | 2.5 | 3 | 1.5 | 0.7 | 0.58 | N |
| 42 | C7 | MRAM state retention for non-06E tiles | r1 | 2.7 | 5 | 2.5 | 0.6 | 0.54 | E |
| 43 | XB2 | Display-stream AV2 encoder for XCD-LED (link question open) | r14 | 2.5 | 4 | 2.0 | 0.6 | 0.50 | N |
| 44 | C4 | CXL 3.2 / 4.0 | r1,r5 | 2.5 | 2 | 1.5 | 0.9 | 0.50 | N |
| 45 | C5 | ZAM logic-layer PIM | r1 | 3.5 | 3 | 2.0 | 0.5 | 0.44 | N |
| 46 | C10 | Neuromorphic event-vision core | r1 | 1.9 | 4 | 1.5 | 0.5 | 0.42 | N |
| 47 | A4+PW2 | On-package 48 V power delivery with Intel DrGaN stages | r1,r11 | 5.0 | 2.5 | 4.0 | 0.7 | 0.36 | E |
| 48 | ST2 | NVMe Computational Programs + near-storage filter | r10 | 1.5 | 2 | 1.5 | 0.7 | 0.23 | N |
| 49 | DSP1 | One-lane iDP Lite (low priority) | r8 | 1.0 | 2 | 1.0 | 0.7 | 0.23 | N |
| 50 | XB7 | Ruby-lifetime chassis thermometer | r14 | 0.8 | 3 | 1.0 | 0.4 | 0.16 | N |
| 51 | A1 | Home tile for Xeon accelerators | r1,r6 | 4.0 | 1 | 4.0 | 0.8 | 0.13 | N |
| 52 | H2 | LPDDR6X/DDR6 per-bank PIM | r3 | 1.0 | 2 | 1.5 | 0.5 | 0.11 | N |
| 53 | X6 | 6G-ready front-end headroom | r9 | 1.0 | 4 | 2.0 | 0.3 | 0.10 | N |
| 54 | A8 | High-speed Ethernet / RDMA NIC | r1 | 1.7 | 2 | 4.0 | 0.7 | 0.10 | N |
| 55 | C3 | Photonic external I/O chiplet | r1,r6 | 3.6 | 1.5 | 5.0 | 0.5 | 0.09 | N |
| 56 | C8 | CGRA / eFPGA fabric tile | r1,r6 | 2.3 | 1.5 | 5.0 | 0.5 | 0.06 | N |
| 57 | P4 | UCIe partner-chiplet port over FOveros | r5 | 2.0 | 1 | 3.0 | 0.5 | 0.06 | N |

## Impact-led view (impact x reach/6 x confidence, cost ignored)
| # | ID | Proposal | Score |
|---|---|---|---|
| 1 | B1 | Memory tagging in ECC bits | 4.32 |
| 2 | C2 | PQC engine in the PSM | 3.96 |
| 3 | A3+MF1 | Silicon lifecycle agents + HWTD-scheduled in-field scan / NPU known-answer tests | 3.51 |
| 4 | ST4+ST5(+B3) | Inline storage crypto keyed from PSM + one-command crypto-erase | 2.70 |
| 5 | C6=G1+N1 | Dual-frequency GNSS + NR-NTN satellite messaging | 2.62 |
| 6 | TH2 | Online thermal-path resistance (TIM/VC/dock contact) | 2.40 |
| 7 | PW5+PH5 | Impedance fuel gauge + brownout current limit | 2.25 |
| 8 | DBG1 | Cross-tile trace hub with global FOveros timestamp | 2.25 |
| 9 | A2 | Sensor I/O + batching front-end feeding GNA (incl. skin, hinge, free-fall inputs) | 2.25 |
| 10 | ST1 | Storage-DMA front-end feeding the approved Elementalist engine + decoder IP for 97 Druid-only SKUs | 2.00 |
| 11 | P1 | PSM memory integrity + anti-replay | 2.00 |
| 12 | B4=U1+T1+F1 | UWB 802.15.4ab (extends SONAR) + Thread + NFC | 1.88 |
| 13 | MF4 | Signed RMA black box in MRAM over CSME out-of-band | 1.80 |
| 14 | AUD1 | Named capture path (beamform -> GNA -> ambisonic) | 1.80 |
| 15 | C1(+H4) | KV eviction + bandwidth-balanced KV placement in Kache gain-cell tiers on top of the kept XMX5 paged FP4 KV engine (2.05x vs kept, r18) | 1.78 |
| 16 | XB1 | Puretone + Skip-Scan feeder in the Display Engine (CRT-VR scan silicon) | 1.75 |
| 17 | PH2 | Instant verified cold/update boot via UFS 5.0 inline hashing | 1.60 |
| 18 | H1 | ZAM row-grain activation | 1.60 |
| 19 | R1-R7 | RAS bundle (poison, patrol scrub, chipkill ZAM, lockstep HWTD root, FOveros retry/sparing, Kache ECC) | 1.57 |
| 20 | CAM1 | In-chassis multi-sensor camera ports | 1.57 |
| 21 | A4+PW2 | On-package 48 V power delivery with Intel DrGaN stages | 1.46 |
| 22 | TH1 | Virtual hotspot sensors (+ per-tier sensors if stacked) | 1.40 |
| 23 | A7 | Vision & XR pose unit (kHz IMU/VIO); warp itself already kept | 1.40 |
| 24 | C7 | MRAM state retention for non-06E tiles | 1.35 |
| 25 | PH3+TH3 | Skin-temperature limits and predictive skin throttle | 1.33 |
| 26 | C9=W1 | Wi-Fi 8 UHR | 1.26 |
| 27 | ST3 | Battery-backed persistence domain | 1.25 |
| 28 | XB6 | Killer S1 <-> Klangkerne Wi-Fi 7 direct audio + head pose | 1.20 |
| 29 | XB4 | Hexa RAW 6-channel path in IPU 8.2 (alpha0) | 1.17 |
| 30 | PW3+PW4 | Charge-aware AFFINITY + bypass charging | 1.12 |
| 31 | PW1 | Dual-EPR input aggregation | 1.12 |
| 32 | A9 | Camera privacy engine | 1.08 |
| 33 | P3 | HNPU partitions as HWTD-schedulable cores | 1.07 |
| 34 | XB2 | Display-stream AV2 encoder for XCD-LED (link question open) | 1.00 |
| 35 | TH4 | Ambient-masked fan control via GNA | 1.00 |
| 36 | AUD2(+XB5) | Speaker-protection DSP (wH105 page credits Klangkerne with it) | 0.95 |
| 37 | PH1 | Phone-tier budget inside V1 Connected Standby | 0.93 |
| 38 | CAM2-4 | Genlock, S-Log3 preset, APV codec | 0.90 |
| 39 | CAM5 | Per-pixel night-video denoise | 0.88 |
| 40 | C5 | ZAM logic-layer PIM | 0.88 |
| 41 | P2 | Secure biometric mode on LPNPU | 0.80 |
| 42 | DSP3 | Display-pipe scaler/colour engine | 0.80 |
| 43 | C4 | CXL 3.2 / 4.0 | 0.75 |
| 44 | A5 | DLB inside the HWTD for every family | 0.70 |
| 45 | B5 | Integrated SIM in the PSM | 0.68 |
| 46 | C10 | Neuromorphic event-vision core | 0.63 |
| 47 | B6=AUD3 | Audio-haptic waveform engine | 0.54 |
| 48 | A1 | Home tile for Xeon accelerators | 0.53 |
| 49 | C3 | Photonic external I/O chiplet | 0.45 |
| 50 | A8 | High-speed Ethernet / RDMA NIC | 0.40 |
| 51 | ST2 | NVMe Computational Programs + near-storage filter | 0.35 |
| 52 | C8 | CGRA / eFPGA fabric tile | 0.29 |
| 53 | DSP1 | One-lane iDP Lite (low priority) | 0.23 |
| 54 | X6 | 6G-ready front-end headroom | 0.20 |
| 55 | P4 | UCIe partner-chiplet port over FOveros | 0.17 |
| 56 | H2 | LPDDR6X/DDR6 per-bank PIM | 0.17 |
| 57 | XB7 | Ruby-lifetime chassis thermometer | 0.16 |

## Dropped as already decided in V2
- MF2+MF3: foveros-2/PROPOSED-TECHNOLOGIES.md #3 Known-good stack gate, #4 Optical loopback test (decided)

## Notes

- Cheap firmware items (TH2, MF4, AUD1, TH1) top the value view because their cost is near zero. The impact-led view brings the security and manufacturing items forward.
- The reach scores follow `09-PER-FAMILY-FIT.md` and the SKU facts gathered tonight. Elementalist is on 10 SKUs; Atom and Atom Ultra have no Kache or ZAM; Core i500 has no NPU.

## Round 14 addendum (now re-scored in rank_all.py, Dec 16)
- New: XB1 (Puretone + Skip-Scan feeder, CRT-VR names Eventide as scan silicon) would enter the value view near DSP3/A7; XB2 (display-stream AV2 for XCD-LED) mid-table, gated on Francis's link question; XB4 (Hexa RAW in IPU 8.2) and XB6 (Wi-Fi 7 direct audio + head pose) mid-low; XB7 low.
- Strengthened: AUD2 (wH105 page already credits Klangkerne with driver-aware excursion/thermal DSP); B4/F1 (wH105 SwiftTap NFC 2.0 pairing).

## V2 cross-check (Dec 16)
- Every row now carries a V2 status (N/E); MF2+MF3 dropped as already decided in FOveros 2.0. Details: 24-V2-CROSSCHECK.md.
