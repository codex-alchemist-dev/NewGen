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
3. **A3 + MF1 Silicon lifecycle agents + in-field scan.** This is the sensor and test layer that V1's TBM 5.0 and "factory-validated bin" already rely on.
4. **MF2 + MF3 Photonic test access + known-good-die stage.** A 24-tile X9 at V1's 98 %/tile ships ~62 % good packages without it and ~99.5 % with it.
5. **TH2 Online thermal-path resistance.** Firmware on V1's existing sensors. It catches TIM/VC wear and gates the 2 kW dock ramp.
6. **ST4 + ST5 Inline storage crypto + crypto-erase.** A small extension of V1's PSM/Pluton.
7. **PW5 + PH5 Fuel gauge + brownout limit.** Every battery SKU.
8. **C6 (= G1 + N1) GNSS + satellite messaging.** V1 has no positioning at all.
9. **A2 Sensor front-end feeding GNA.** It also carries skin, hinge, free-fall and GNSS batching.
10. **DBG1 Cross-tile trace hub.** Debug for a 24-tile coherent photonic fabric.

**Flagship headline items.** These are narrow in reach, so they don't rank high on value, but they are the biggest X9 stories:
- **A4 + PW2** on-package 48 V with Intel DrGaN: ~84 balls vs ~5,000; ~99 W saved at 2 kW.
- **H1** ZAM row-grain activation: ~36 W at 2 kW.
- **C1** LLM context engine on Kache: 289 → 1,240 tok/s.

## Value view (cost-weighted)

| # | ID | Proposal | Rounds | Impact | Reach /6 | Cost | Conf. | Value |
|---|---|---|---|---|---|---|---|---|
| 1 | TH2 | Online thermal-path resistance (TIM/VC/dock contact) | r12 | 3.0 | 6 | 0.5 | 0.8 | 4.80 |
| 2 | B1 | Memory tagging in ECC bits | r1 | 4.8 | 6 | 1.0 | 0.9 | 4.32 |
| 3 | C2 | PQC engine in the PSM | r1 | 4.4 | 6 | 1.0 | 0.9 | 3.96 |
| 4 | MF4 | Signed RMA black box in MRAM over CSME out-of-band | r13 | 2.0 | 6 | 0.5 | 0.9 | 3.60 |
| 5 | AUD1 | Named capture path (beamform -> GNA -> ambisonic) | r8 | 2.0 | 6 | 0.5 | 0.9 | 3.60 |
| 6 | TH1 | Virtual hotspot sensors (+ per-tier sensors if stacked) | r12 | 2.0 | 6 | 0.5 | 0.7 | 2.80 |
| 7 | ST4+ST5(+B3) | Inline storage crypto keyed from PSM + one-command crypto-erase | r1,r10 | 3.0 | 6 | 1.0 | 0.9 | 2.70 |
| 8 | XB6 | Killer S1 <-> Klangkerne Wi-Fi 7 direct audio + head pose | r14 | 1.5 | 6 | 0.5 | 0.8 | 2.40 |
| 9 | A3+MF1 | Silicon lifecycle agents + HWTD-scheduled in-field scan / NPU known-answer tests | r1,r13 | 3.9 | 6 | 1.5 | 0.9 | 2.34 |
| 10 | PW5+PH5 | Impedance fuel gauge + brownout current limit | r7,r11 | 3.0 | 5 | 1.0 | 0.9 | 2.25 |
| 11 | DBG1 | Cross-tile trace hub with global FOveros timestamp | r13 | 2.5 | 6 | 1.0 | 0.9 | 2.25 |
| 12 | A2 | Sensor I/O + batching front-end feeding GNA (incl. skin, hinge, free-fall inputs) | r1,r7,r12 | 3.0 | 5 | 1.0 | 0.9 | 2.25 |
| 13 | A9 | Camera privacy engine | r1 | 1.2 | 6 | 0.5 | 0.9 | 2.16 |
| 14 | TH4 | Ambient-masked fan control via GNA | r12 | 2.5 | 3 | 0.5 | 0.8 | 2.00 |
| 15 | P1 | PSM memory integrity + anti-replay | r5 | 2.5 | 6 | 1.0 | 0.8 | 2.00 |
| 16 | AUD2(+XB5) | Speaker-protection DSP (wH105 page credits Klangkerne with it) | r8,r14 | 1.5 | 4 | 0.5 | 0.95 | 1.90 |
| 17 | MF2+MF3 | Photonic stack test access (IEEE 1838 analogue) + KGD stage | r13 | 4.5 | 6 | 2.0 | 0.8 | 1.80 |
| 18 | CAM2-4 | Genlock, S-Log3 preset, APV codec | r8 | 1.5 | 4 | 0.5 | 0.9 | 1.80 |
| 19 | PH2 | Instant verified cold/update boot via UFS 5.0 inline hashing | r7,r10 | 2.0 | 6 | 1.0 | 0.8 | 1.60 |
| 20 | P2 | Secure biometric mode on LPNPU | r5 | 1.5 | 4 | 0.5 | 0.8 | 1.60 |
| 21 | B5 | Integrated SIM in the PSM | r1,r9 | 1.0 | 4.5 | 0.5 | 0.9 | 1.35 |
| 22 | PH3+TH3 | Skin-temperature limits and predictive skin throttle | r7,r12 | 2.5 | 4 | 1.0 | 0.8 | 1.33 |
| 23 | ST1 | Storage-DMA front-end feeding the approved Elementalist engine + decoder IP for 97 Druid-only SKUs | r10 | 3.0 | 5 | 1.5 | 0.8 | 1.33 |
| 24 | C6=G1+N1 | Dual-frequency GNSS + NR-NTN satellite messaging | r1,r9 | 3.5 | 5 | 2.0 | 0.9 | 1.31 |
| 25 | ST3 | Battery-backed persistence domain | r10 | 2.5 | 5 | 1.0 | 0.6 | 1.25 |
| 26 | XB4 | Hexa RAW 6-channel path in IPU 8.2 (alpha0) | r14 | 2.0 | 5 | 1.0 | 0.7 | 1.17 |
| 27 | XB1 | Puretone + Skip-Scan feeder in the Display Engine (CRT-VR scan silicon) | r14 | 3.0 | 5 | 1.5 | 0.7 | 1.17 |
| 28 | PW3+PW4 | Charge-aware AFFINITY + bypass charging | r11 | 2.5 | 3 | 1.0 | 0.9 | 1.12 |
| 29 | PW1 | Dual-EPR input aggregation | r11 | 2.5 | 3 | 1.0 | 0.9 | 1.12 |
| 30 | B6=AUD3 | Audio-haptic waveform engine | r1,r8 | 0.8 | 4.5 | 0.5 | 0.9 | 1.08 |
| 31 | P3 | HNPU partitions as HWTD-schedulable cores | r5 | 2.0 | 4 | 1.0 | 0.8 | 1.07 |
| 32 | H1 | ZAM row-grain activation | r3 | 4.0 | 3 | 1.5 | 0.8 | 1.07 |
| 33 | R1-R7 | RAS bundle (poison, patrol scrub, chipkill ZAM, lockstep HWTD root, FOveros retry/sparing, Kache ECC) | r6 | 3.5 | 3 | 1.5 | 0.9 | 1.05 |
| 34 | C1(+H4) | LLM context engine / decode lane on Kache gain-cell tiers | r1,r3 | 4.6 | 4.5 | 2.0 | 0.6 | 1.03 |
| 35 | B4=U1+T1+F1 | UWB 802.15.4ab (extends SONAR) + Thread + NFC | r1,r9 | 2.5 | 5 | 2.0 | 0.9 | 0.94 |
| 36 | PH1 | Phone-tier budget inside V1 Connected Standby | r7 | 3.5 | 2 | 1.0 | 0.8 | 0.93 |
| 37 | C9=W1 | Wi-Fi 8 UHR | r1,r9 | 2.1 | 6 | 1.5 | 0.6 | 0.84 |
| 38 | DSP3 | Display-pipe scaler/colour engine | r8 | 1.0 | 6 | 1.0 | 0.8 | 0.80 |
| 39 | CAM1 | In-chassis multi-sensor camera ports | r8 | 3.5 | 3 | 2.0 | 0.9 | 0.79 |
| 40 | A5 | DLB inside the HWTD for every family | r1 | 1.5 | 3.5 | 1.0 | 0.8 | 0.70 |
| 41 | A7 | Vision & XR processing unit | r1 | 3.5 | 4 | 2.5 | 0.7 | 0.65 |
| 42 | CAM5 | Per-pixel night-video denoise | r8 | 2.5 | 3 | 1.5 | 0.7 | 0.58 |
| 43 | C7 | MRAM state retention | r1 | 2.7 | 5 | 2.5 | 0.6 | 0.54 |
| 44 | XB2 | Display-stream AV2 encoder for XCD-LED (link question open) | r14 | 2.5 | 4 | 2.0 | 0.6 | 0.50 |
| 45 | C4 | CXL 3.2 / 4.0 | r1,r5 | 2.5 | 2 | 1.5 | 0.9 | 0.50 |
| 46 | C5 | ZAM logic-layer PIM | r1 | 3.5 | 3 | 2.0 | 0.5 | 0.44 |
| 47 | C10 | Neuromorphic event-vision core | r1 | 1.9 | 4 | 1.5 | 0.5 | 0.42 |
| 48 | A4+PW2 | On-package 48 V power delivery with Intel DrGaN stages | r1,r11 | 5.0 | 2.5 | 4.0 | 0.7 | 0.36 |
| 49 | ST2 | NVMe Computational Programs + near-storage filter | r10 | 1.5 | 2 | 1.5 | 0.7 | 0.23 |
| 50 | DSP1 | One-lane iDP Lite (low priority) | r8 | 1.0 | 2 | 1.0 | 0.7 | 0.23 |
| 51 | XB7 | Ruby-lifetime chassis thermometer | r14 | 0.8 | 3 | 1.0 | 0.4 | 0.16 |
| 52 | A1 | Home tile for Xeon accelerators | r1,r6 | 4.0 | 1 | 4.0 | 0.8 | 0.13 |
| 53 | H2 | LPDDR6X/DDR6 per-bank PIM | r3 | 1.0 | 2 | 1.5 | 0.5 | 0.11 |
| 54 | X6 | 6G-ready front-end headroom | r9 | 1.0 | 4 | 2.0 | 0.3 | 0.10 |
| 55 | A8 | High-speed Ethernet / RDMA NIC | r1 | 1.7 | 2 | 4.0 | 0.7 | 0.10 |
| 56 | C3 | Photonic external I/O chiplet | r1,r6 | 3.6 | 1.5 | 5.0 | 0.5 | 0.09 |
| 57 | C8 | CGRA / eFPGA fabric tile | r1,r6 | 2.3 | 1.5 | 5.0 | 0.5 | 0.06 |
| 58 | P4 | UCIe partner-chiplet port over FOveros | r5 | 2.0 | 1 | 3.0 | 0.5 | 0.06 |

## Impact-led view (impact x reach/6 x confidence, cost ignored)
| # | ID | Proposal | Score |
|---|---|---|---|
| 1 | B1 | Memory tagging in ECC bits | 4.32 |
| 2 | C2 | PQC engine in the PSM | 3.96 |
| 3 | MF2+MF3 | Photonic stack test access (IEEE 1838 analogue) + KGD stage | 3.60 |
| 4 | A3+MF1 | Silicon lifecycle agents + HWTD-scheduled in-field scan / NPU known-answer tests | 3.51 |
| 5 | ST4+ST5(+B3) | Inline storage crypto keyed from PSM + one-command crypto-erase | 2.70 |
| 6 | C6=G1+N1 | Dual-frequency GNSS + NR-NTN satellite messaging | 2.62 |
| 7 | TH2 | Online thermal-path resistance (TIM/VC/dock contact) | 2.40 |
| 8 | PW5+PH5 | Impedance fuel gauge + brownout current limit | 2.25 |
| 9 | DBG1 | Cross-tile trace hub with global FOveros timestamp | 2.25 |
| 10 | A2 | Sensor I/O + batching front-end feeding GNA (incl. skin, hinge, free-fall inputs) | 2.25 |
| 11 | C1(+H4) | LLM context engine / decode lane on Kache gain-cell tiers | 2.07 |
| 12 | ST1 | Storage-DMA front-end feeding the approved Elementalist engine + decoder IP for 97 Druid-only SKUs | 2.00 |
| 13 | P1 | PSM memory integrity + anti-replay | 2.00 |
| 14 | B4=U1+T1+F1 | UWB 802.15.4ab (extends SONAR) + Thread + NFC | 1.88 |
| 15 | MF4 | Signed RMA black box in MRAM over CSME out-of-band | 1.80 |
| 16 | AUD1 | Named capture path (beamform -> GNA -> ambisonic) | 1.80 |
| 17 | XB1 | Puretone + Skip-Scan feeder in the Display Engine (CRT-VR scan silicon) | 1.75 |
| 18 | A7 | Vision & XR processing unit | 1.63 |
| 19 | PH2 | Instant verified cold/update boot via UFS 5.0 inline hashing | 1.60 |
| 20 | H1 | ZAM row-grain activation | 1.60 |
| 21 | R1-R7 | RAS bundle (poison, patrol scrub, chipkill ZAM, lockstep HWTD root, FOveros retry/sparing, Kache ECC) | 1.57 |
| 22 | CAM1 | In-chassis multi-sensor camera ports | 1.57 |
| 23 | A4+PW2 | On-package 48 V power delivery with Intel DrGaN stages | 1.46 |
| 24 | TH1 | Virtual hotspot sensors (+ per-tier sensors if stacked) | 1.40 |
| 25 | C7 | MRAM state retention | 1.35 |
| 26 | PH3+TH3 | Skin-temperature limits and predictive skin throttle | 1.33 |
| 27 | C9=W1 | Wi-Fi 8 UHR | 1.26 |
| 28 | ST3 | Battery-backed persistence domain | 1.25 |
| 29 | XB6 | Killer S1 <-> Klangkerne Wi-Fi 7 direct audio + head pose | 1.20 |
| 30 | XB4 | Hexa RAW 6-channel path in IPU 8.2 (alpha0) | 1.17 |
| 31 | PW3+PW4 | Charge-aware AFFINITY + bypass charging | 1.12 |
| 32 | PW1 | Dual-EPR input aggregation | 1.12 |
| 33 | A9 | Camera privacy engine | 1.08 |
| 34 | P3 | HNPU partitions as HWTD-schedulable cores | 1.07 |
| 35 | XB2 | Display-stream AV2 encoder for XCD-LED (link question open) | 1.00 |
| 36 | TH4 | Ambient-masked fan control via GNA | 1.00 |
| 37 | AUD2(+XB5) | Speaker-protection DSP (wH105 page credits Klangkerne with it) | 0.95 |
| 38 | PH1 | Phone-tier budget inside V1 Connected Standby | 0.93 |
| 39 | CAM2-4 | Genlock, S-Log3 preset, APV codec | 0.90 |
| 40 | CAM5 | Per-pixel night-video denoise | 0.88 |
| 41 | C5 | ZAM logic-layer PIM | 0.88 |
| 42 | P2 | Secure biometric mode on LPNPU | 0.80 |
| 43 | DSP3 | Display-pipe scaler/colour engine | 0.80 |
| 44 | C4 | CXL 3.2 / 4.0 | 0.75 |
| 45 | A5 | DLB inside the HWTD for every family | 0.70 |
| 46 | B5 | Integrated SIM in the PSM | 0.68 |
| 47 | C10 | Neuromorphic event-vision core | 0.63 |
| 48 | B6=AUD3 | Audio-haptic waveform engine | 0.54 |
| 49 | A1 | Home tile for Xeon accelerators | 0.53 |
| 50 | C3 | Photonic external I/O chiplet | 0.45 |
| 51 | A8 | High-speed Ethernet / RDMA NIC | 0.40 |
| 52 | ST2 | NVMe Computational Programs + near-storage filter | 0.35 |
| 53 | C8 | CGRA / eFPGA fabric tile | 0.29 |
| 54 | DSP1 | One-lane iDP Lite (low priority) | 0.23 |
| 55 | X6 | 6G-ready front-end headroom | 0.20 |
| 56 | P4 | UCIe partner-chiplet port over FOveros | 0.17 |
| 57 | H2 | LPDDR6X/DDR6 per-bank PIM | 0.17 |
| 58 | XB7 | Ruby-lifetime chassis thermometer | 0.16 |

## Notes

- Cheap firmware items (TH2, MF4, AUD1, TH1) top the value view because their cost is near zero. The impact-led view brings the security and manufacturing items forward.
- The reach scores follow `09-PER-FAMILY-FIT.md` and the SKU facts gathered tonight. Elementalist is on 10 SKUs; Atom and Atom Ultra have no Kache or ZAM; Core i500 has no NPU.

## Round 14 addendum (now re-scored in rank_all.py, Dec 16)
- New: XB1 (Puretone + Skip-Scan feeder, CRT-VR names Eventide as scan silicon) would enter the value view near DSP3/A7; XB2 (display-stream AV2 for XCD-LED) mid-table, gated on Francis's link question; XB4 (Hexa RAW in IPU 8.2) and XB6 (Wi-Fi 7 direct audio + head pose) mid-low; XB7 low.
- Strengthened: AUD2 (wH105 page already credits Klangkerne with driver-aware excursion/thermal DSP); B4/F1 (wH105 SwiftTap NFC 2.0 pairing).
