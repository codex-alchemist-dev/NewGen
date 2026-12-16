# Consolidated ranking of every live proposal (rounds 1-18, all proposed)

> **Live count (r49):** 10 merges into tile-tech, r31-r41: 7 whole items (C2 → P1 is outside the 59 rows; C10, C5, TH1, XB1, C9 and C4 are the 6 M rows) and 3 partial merges whose remainders stay live (C6's NTN half → W2, leaving G1; CAM2 genlock → B3, leaving CAM3-4; ST1's P2P path → IO4, leaving ST1b). 59 rows − 6 M rows = 53 live.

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
| 1 | B1 | Memory tagging in ECC bits, checked at the MC for every engine (ChkTag-compatible) | r1,r31,r62-77,r92,r94 | 5.0 | 6 | 1.0 | 0.9 | 4.50 | N |
| 2 | TH2 | Online thermal-path resistance + HWTD thermal ping (TIM/VC/dock, undocked too); dock ramp gate, 5 sensor pairs | r12,r31,r61-70 | 3.5 | 6 | 0.7 | 0.85 | 4.25 | N |
| 3 | MF4 | Signed RMA black box in MRAM over CSME out-of-band | r13 | 2.0 | 6 | 0.5 | 0.9 | 3.60 | N |
| 4 | AUD1 | Named capture path (beamform -> GNA -> ambisonic) + multichannel AEC via a Klangkerne reference tap (r57) | r8 | 2.0 | 6 | 0.5 | 0.9 | 3.60 | N |
| 5 | TH1=tile-tech T4 | Virtual hotspot sensors (+ per-tier sensors if stacked) | r12 | 2.0 | 6 | 0.5 | 0.7 | 2.80 | M |
| 6 | ST4+ST5(+B3) | Inline storage crypto keyed from PSM + one-command crypto-erase | r1,r10 | 3.0 | 6 | 1.0 | 0.9 | 2.70 | E |
| 7 | DBG1 | Cross-tile trace hub with global FOveros timestamp; Jank Ledger trigger, selective capture | r13,r69,r105 | 3.0 | 6 | 1.0 | 0.9 | 2.70 | E |
| 8 | XB6 | Killer S1 <-> Klangkerne Wi-Fi 7 direct audio + head pose | r14 | 1.5 | 6 | 0.5 | 0.85 | 2.55 | N |
| 9 | A3+MF1 | Silicon lifecycle agents + HWTD-scheduled in-field scan / NPU known-answer tests | r1,r13 | 3.9 | 6 | 1.5 | 0.9 | 2.34 | E |
| 10 | PW5+PH5 | Impedance fuel gauge + brownout current limit | r7,r11 | 3.0 | 5 | 1.0 | 0.9 | 2.25 | N |
| 11 | G1 | Dual-frequency GNSS (batched via A2; prerequisite for tile-tech W2 NTN) | r1,r9,r31 | 3.0 | 5 | 1.0 | 0.9 | 2.25 | N |
| 12 | A2 | Sensor I/O + batching front-end feeding GNA (incl. skin, hinge, free-fall inputs) | r1,r7,r12 | 3.0 | 5 | 1.0 | 0.9 | 2.25 | E |
| 13 | A9 | Camera privacy engine | r1 | 1.2 | 6 | 0.5 | 0.9 | 2.16 | N |
| 14 | TH4 | Ambient-masked fan control via GNA | r12 | 2.5 | 3 | 0.5 | 0.85 | 2.12 | N |
| 15 | P1 | PSM memory integrity + anti-replay | r5 | 2.5 | 6 | 1.0 | 0.85 | 2.12 | E |
| 16 | D1 | Content-adaptive refresh governor (2DKR velocity hint -> HWTD, beyond V1 ROD) | r24 | 2.0 | 4 | 0.5 | 0.75 | 2.00 | E |
| 17 | AUD2(+XB5) | Speaker-protection DSP (wH105 page credits Klangkerne with it) | r8,r14 | 1.5 | 4 | 0.5 | 0.95 | 1.90 | N |
| 18 | C10=tile-tech I2 | Event-sensor port + event binner feeding the LPNPU (Sony/Prophesee; 36 uW ULP, r18 re-scope) | r1,r18 | 2.0 | 4 | 0.5 | 0.7 | 1.87 | M |
| 19 | CAM3-4 | S-Log3 preset, APV codec (genlock merged into tile-tech B3) | r8 | 1.5 | 4 | 0.5 | 0.9 | 1.80 | N |
| 20 | PH1-Z | Sleep refresh: 06E-M ZAM >=10x JEDEC retention + temp-compensated SR, contents kept (512 GB 322 -> 32 mW; PASR only as alt, r20) | r7,r20 | 3.0 | 3 | 0.5 | 0.6 | 1.80 | E |
| 21 | ST3 | Guaranteed-hibernate battery reserve for TB-memory SKUs (r18 re-scope; image capped to SSD fast-write window, 0.1-1.3 Wh; full 2 TB ~10.8 Wh, r117) | r10,r18 | 2.5 | 3 | 0.5 | 0.7 | 1.75 | N |
| 22 | P2 | Secure biometric mode on LPNPU | r5 | 1.5 | 4 | 0.5 | 0.85 | 1.70 | E |
| 23 | PH2 | Instant verified cold/update boot via UFS 5.0 inline hashing | r7,r10 | 2.0 | 6 | 1.0 | 0.8 | 1.60 | E |
| 24 | PH3+TH3 | Skin-temperature limits and predictive skin throttle | r7,r12 | 2.5 | 4 | 1.0 | 0.8 | 1.33 | N |
| 25 | ST1b | (P2P path = tile-tech IO4) decoder IP for 97 Druid-only SKUs | r10 | 3.0 | 5 | 1.5 | 0.8 | 1.33 | E |
| 26 | D4 | Luminance-only perceptual budgeting on NPU (opt-in, Puretone-safe) | r24 | 2.0 | 4 | 0.5 | 0.5 | 1.33 | N |
| 27 | B5 | Integrated SIM in the PSM | r1,r9 | 1.0 | 4.5 | 0.5 | 0.85 | 1.27 | E |
| 28 | C9=W1 (=tile-tech W1) | Wi-Fi 8 UHR (shipping silicon: Qualcomm FastConnect 8800, Broadcom; r18) | r1,r9,r18 | 2.1 | 6 | 1.5 | 0.9 | 1.26 | M |
| 29 | R1 | Tail-aware radio traffic batching via HWTD/LP Island (standby ~-3 mW of 18.9) | r26 | 1.5 | 4 | 0.5 | 0.6 | 1.20 | N |
| 30 | C1(+H4) | KV eviction + bandwidth-balanced KV placement in Kache gain-cell tiers on top of the kept XMX5 paged FP4 KV engine (2.05x vs kept, r18) | r1,r3,r18 | 3.4 | 4.5 | 1.5 | 0.7 | 1.19 | E |
| 31 | XB4 | Hexa RAW 6-channel path in IPU 8.2 (alpha0) | r14 | 2.0 | 5 | 1.0 | 0.7 | 1.17 | N |
| 32 | XB1=tile-tech DS1+DS2 | Puretone + Skip-Scan feeder in the Display Engine (CRT-VR scan silicon) | r14 | 3.0 | 5 | 1.5 | 0.7 | 1.17 | M |
| 33 | PW3+PW4 | Charge-aware AFFINITY + bypass charging | r11 | 2.5 | 3 | 1.0 | 0.9 | 1.12 | N |
| 34 | B6=AUD3 | Audio-haptic waveform engine | r1,r8 | 0.8 | 4.5 | 0.5 | 0.9 | 1.08 | N |
| 35 | P3 | HNPU partitions as HWTD-schedulable cores | r5 | 2.0 | 4 | 1.0 | 0.8 | 1.07 | E |
| 36 | H1 | ZAM row-grain activation | r3 | 4.0 | 3 | 1.5 | 0.8 | 1.07 | N |
| 37 | R1-R7 | RAS bundle (poison, patrol scrub, chipkill ZAM, lockstep HWTD root, FOveros retry/sparing, Kache ECC) | r6 | 3.5 | 3 | 1.5 | 0.9 | 1.05 | E |
| 38 | PW1 | Dual-EPR input aggregation | r11 | 2.5 | 3 | 1.0 | 0.8 | 1.00 | N |
| 39 | B4=U1+T1+F1 | UWB 802.15.4ab (extends SONAR) + Thread + NFC | r1,r9 | 2.5 | 5 | 2.0 | 0.9 | 0.94 | N |
| 40 | PH1 | Phone-tier budget inside V1 Connected Standby | r7 | 3.5 | 2 | 1.0 | 0.8 | 0.93 | E |
| 41 | R2 | MLO link parking at low load (extends V1 Full MLO; Killer gaming band exempt) | r26 | 1.0 | 3 | 0.5 | 0.8 | 0.80 | E |
| 42 | DSP3 | Display-pipe scaler/colour engine | r8 | 1.0 | 6 | 1.0 | 0.8 | 0.80 | N |
| 43 | CAM1 | In-chassis multi-sensor camera ports | r8 | 3.5 | 3 | 2.0 | 0.9 | 0.79 | N |
| 44 | C5=tile-tech Z3 | GEMV/decode op in the kept ZAM base-die logic, power-matched (~3.2x 70B decode, r18) | r1,r18 | 3.5 | 3 | 1.5 | 0.6 | 0.70 | M |
| 45 | A5 | DLB inside the HWTD for every family | r1 | 1.5 | 3.5 | 1.0 | 0.8 | 0.70 | E |
| 46 | A7 | Vision & XR pose unit (kHz IMU/VIO); warp itself already kept | r1 | 3.0 | 4 | 2.0 | 0.7 | 0.70 | E |
| 47 | CAM5 | Per-pixel night-video denoise (extends V1 IPU Per-Scene Denoising; LPNPU 11-28 %, r41) | r8 | 2.5 | 3 | 1.5 | 0.75 | 0.62 | E |
| 48 | C7 | MRAM state retention for non-06E tiles | r1 | 2.7 | 5 | 2.5 | 0.6 | 0.54 | E |
| 49 | XB2 | Display-stream AV2 encoder for XCD-LED (link question open) | r14 | 2.5 | 4 | 2.0 | 0.6 | 0.50 | N |
| 50 | C4=tile-tech IO3 | CXL 3.2 / 4.0 dock memory (two-machine pooling remains, r41) | r1,r5 | 2.5 | 2 | 1.5 | 0.9 | 0.50 | M |
| 51 | H2 | LPDDR6-PIM command support in the MC (JEDEC standard nearing completion; Atom 8B 17-20 -> 34-82 tok/s, r140) | r3,r18 | 2.0 | 2 | 1.0 | 0.7 | 0.47 | N |
| 52 | A4+PW2 | On-package 48 V power delivery (input stage of a chain with tile-tech R4-5 IVR) with Intel DrGaN stages | r1,r11 | 5.0 | 2.5 | 4.0 | 0.8 | 0.42 | E |
| 53 | P4 | UCIe partner-chiplet port on the photonic base (reuses approved 14A-E UCIe 1.1 48G, r18) | r5,r18 | 2.0 | 1.5 | 1.5 | 0.7 | 0.23 | E |
| 54 | DSP1 | Phone panel link: 1-lane eDP 1.6 is already in V1; remaining gap = MIPI DSI-2 v2.2 TX on Atom, sharing CAM1 C-PHY (r143) | r8,r143 | 1.0 | 2 | 1.0 | 0.7 | 0.23 | N |
| 55 | ST2 | Inline near-storage filter in the I/O-tile NVMe path (+ NVMe Computational Programs host support, optional; r141) | r10 | 1.5 | 2 | 1.5 | 0.6 | 0.20 | N |
| 56 | A1 | Home tile for Xeon accelerators (QAT/DSA/IAA complex on 06E; DLB already homed in TD tile r136) | r1,r6,r146 | 4.0 | 1 | 3.0 | 0.8 | 0.18 | E |
| 57 | C3 | Photonic external I/O chiplet (Lightmatter L200/L200X class, 8-17x V1 UPI, r18; L20-class 6.4 Tbps dock link, r147) | r1,r6,r18,r147 | 3.6 | 2.0 | 5.0 | 0.7 | 0.17 | E |
| 58 | D2 | Compressed 2DKR layer surfaces: decode already in floorplan 2DKR layer pipes; residual = one shared compressed-surface format across producers (r145) | r24,r145 | 0.3 | 2 | 1.0 | 0.8 | 0.08 | E |
| 59 | A8 | High-speed Ethernet / RDMA NIC + IEEE 1588 HW timestamps (extends V1 Intel 2.5GbE; Xeon only, laptops via TB6/C3 dock, r148) | r1,r148 | 1.7 | 1 | 4.0 | 0.7 | 0.05 | E |

## Impact-led view (impact x reach/6 x confidence, cost ignored)
| # | ID | Proposal | Score |
|---|---|---|---|
| 1 | B1 | Memory tagging in ECC bits, checked at the MC for every engine (ChkTag-compatible) | 4.50 |
| 2 | A3+MF1 | Silicon lifecycle agents + HWTD-scheduled in-field scan / NPU known-answer tests | 3.51 |
| 3 | TH2 | Online thermal-path resistance + HWTD thermal ping (TIM/VC/dock, undocked too); dock ramp gate, 5 sensor pairs | 2.98 |
| 4 | ST4+ST5(+B3) | Inline storage crypto keyed from PSM + one-command crypto-erase | 2.70 |
| 5 | DBG1 | Cross-tile trace hub with global FOveros timestamp; Jank Ledger trigger, selective capture | 2.70 |
| 6 | PW5+PH5 | Impedance fuel gauge + brownout current limit | 2.25 |
| 7 | G1 | Dual-frequency GNSS (batched via A2; prerequisite for tile-tech W2 NTN) | 2.25 |
| 8 | A2 | Sensor I/O + batching front-end feeding GNA (incl. skin, hinge, free-fall inputs) | 2.25 |
| 9 | P1 | PSM memory integrity + anti-replay | 2.12 |
| 10 | ST1b | (P2P path = tile-tech IO4) decoder IP for 97 Druid-only SKUs | 2.00 |
| 11 | C9=W1 (=tile-tech W1) | Wi-Fi 8 UHR (shipping silicon: Qualcomm FastConnect 8800, Broadcom; r18) | 1.89 |
| 12 | B4=U1+T1+F1 | UWB 802.15.4ab (extends SONAR) + Thread + NFC | 1.88 |
| 13 | MF4 | Signed RMA black box in MRAM over CSME out-of-band | 1.80 |
| 14 | AUD1 | Named capture path (beamform -> GNA -> ambisonic) + multichannel AEC via a Klangkerne reference tap (r57) | 1.80 |
| 15 | C1(+H4) | KV eviction + bandwidth-balanced KV placement in Kache gain-cell tiers on top of the kept XMX5 paged FP4 KV engine (2.05x vs kept, r18) | 1.78 |
| 16 | XB1=tile-tech DS1+DS2 | Puretone + Skip-Scan feeder in the Display Engine (CRT-VR scan silicon) | 1.75 |
| 17 | A4+PW2 | On-package 48 V power delivery (input stage of a chain with tile-tech R4-5 IVR) with Intel DrGaN stages | 1.67 |
| 18 | PH2 | Instant verified cold/update boot via UFS 5.0 inline hashing | 1.60 |
| 19 | H1 | ZAM row-grain activation | 1.60 |
| 20 | R1-R7 | RAS bundle (poison, patrol scrub, chipkill ZAM, lockstep HWTD root, FOveros retry/sparing, Kache ECC) | 1.57 |
| 21 | CAM1 | In-chassis multi-sensor camera ports | 1.57 |
| 22 | TH1=tile-tech T4 | Virtual hotspot sensors (+ per-tier sensors if stacked) | 1.40 |
| 23 | A7 | Vision & XR pose unit (kHz IMU/VIO); warp itself already kept | 1.40 |
| 24 | C7 | MRAM state retention for non-06E tiles | 1.35 |
| 25 | PH3+TH3 | Skin-temperature limits and predictive skin throttle | 1.33 |
| 26 | XB6 | Killer S1 <-> Klangkerne Wi-Fi 7 direct audio + head pose | 1.27 |
| 27 | XB4 | Hexa RAW 6-channel path in IPU 8.2 (alpha0) | 1.17 |
| 28 | PW3+PW4 | Charge-aware AFFINITY + bypass charging | 1.12 |
| 29 | A9 | Camera privacy engine | 1.08 |
| 30 | P3 | HNPU partitions as HWTD-schedulable cores | 1.07 |
| 31 | TH4 | Ambient-masked fan control via GNA | 1.06 |
| 32 | C5=tile-tech Z3 | GEMV/decode op in the kept ZAM base-die logic, power-matched (~3.2x 70B decode, r18) | 1.05 |
| 33 | XB2 | Display-stream AV2 encoder for XCD-LED (link question open) | 1.00 |
| 34 | PW1 | Dual-EPR input aggregation | 1.00 |
| 35 | D1 | Content-adaptive refresh governor (2DKR velocity hint -> HWTD, beyond V1 ROD) | 1.00 |
| 36 | AUD2(+XB5) | Speaker-protection DSP (wH105 page credits Klangkerne with it) | 0.95 |
| 37 | CAM5 | Per-pixel night-video denoise (extends V1 IPU Per-Scene Denoising; LPNPU 11-28 %, r41) | 0.94 |
| 38 | PH1 | Phone-tier budget inside V1 Connected Standby | 0.93 |
| 39 | C10=tile-tech I2 | Event-sensor port + event binner feeding the LPNPU (Sony/Prophesee; 36 uW ULP, r18 re-scope) | 0.93 |
| 40 | CAM3-4 | S-Log3 preset, APV codec (genlock merged into tile-tech B3) | 0.90 |
| 41 | PH1-Z | Sleep refresh: 06E-M ZAM >=10x JEDEC retention + temp-compensated SR, contents kept (512 GB 322 -> 32 mW; PASR only as alt, r20) | 0.90 |
| 42 | ST3 | Guaranteed-hibernate battery reserve for TB-memory SKUs (r18 re-scope; image capped to SSD fast-write window, 0.1-1.3 Wh; full 2 TB ~10.8 Wh, r117) | 0.88 |
| 43 | P2 | Secure biometric mode on LPNPU | 0.85 |
| 44 | C3 | Photonic external I/O chiplet (Lightmatter L200/L200X class, 8-17x V1 UPI, r18; L20-class 6.4 Tbps dock link, r147) | 0.84 |
| 45 | DSP3 | Display-pipe scaler/colour engine | 0.80 |
| 46 | C4=tile-tech IO3 | CXL 3.2 / 4.0 dock memory (two-machine pooling remains, r41) | 0.75 |
| 47 | A5 | DLB inside the HWTD for every family | 0.70 |
| 48 | D4 | Luminance-only perceptual budgeting on NPU (opt-in, Puretone-safe) | 0.67 |
| 49 | B5 | Integrated SIM in the PSM | 0.64 |
| 50 | R1 | Tail-aware radio traffic batching via HWTD/LP Island (standby ~-3 mW of 18.9) | 0.60 |
| 51 | B6=AUD3 | Audio-haptic waveform engine | 0.54 |
| 52 | A1 | Home tile for Xeon accelerators (QAT/DSA/IAA complex on 06E; DLB already homed in TD tile r136) | 0.53 |
| 53 | H2 | LPDDR6-PIM command support in the MC (JEDEC standard nearing completion; Atom 8B 17-20 -> 34-82 tok/s, r140) | 0.47 |
| 54 | R2 | MLO link parking at low load (extends V1 Full MLO; Killer gaming band exempt) | 0.40 |
| 55 | P4 | UCIe partner-chiplet port on the photonic base (reuses approved 14A-E UCIe 1.1 48G, r18) | 0.35 |
| 56 | ST2 | Inline near-storage filter in the I/O-tile NVMe path (+ NVMe Computational Programs host support, optional; r141) | 0.30 |
| 57 | DSP1 | Phone panel link: 1-lane eDP 1.6 is already in V1; remaining gap = MIPI DSI-2 v2.2 TX on Atom, sharing CAM1 C-PHY (r143) | 0.23 |
| 58 | A8 | High-speed Ethernet / RDMA NIC + IEEE 1588 HW timestamps (extends V1 Intel 2.5GbE; Xeon only, laptops via TB6/C3 dock, r148) | 0.20 |
| 59 | D2 | Compressed 2DKR layer surfaces: decode already in floorplan 2DKR layer pipes; residual = one shared compressed-surface format across producers (r145) | 0.08 |

## Dropped as already decided in V2
- MF2+MF3: foveros-2/PROPOSED-TECHNOLOGIES.md #3 Known-good stack gate, #4 Optical loopback test (decided)

## Withdrawn in round 18 (speculation loop 2)
- C8: CGRA/eFPGA tile: only fits Xeon slack; no workload where it beats XMX5/HNPU/QAT-class blocks on perf/W (QuickLogic eFPGA on 18A exists if Francis wants it)
- X6: 6G front-end: Rel-21 ASN.1 freeze is Mar 2029 and the ~7 GHz band needs new RF hardware (Qualcomm); nothing to build yet
- XB7: Ruby-lifetime thermometer: +/-2.5 K at 300 K vs a 14 mK shell gradient; a thermistor behind the shell already reads skin

## Notes

- Cheap firmware items (TH2, MF4, AUD1, TH1) top the value view because their cost is near zero. The impact-led view brings the security and manufacturing items forward.
- The reach scores follow `09-PER-FAMILY-FIT.md` and the SKU facts gathered tonight. Elementalist is on 10 SKUs; Atom and Atom Ultra have no Kache or ZAM; Core i500 has no NPU.

## Round 14 addendum (now re-scored in rank_all.py, Dec 16)
- New: XB1 (Puretone + Skip-Scan feeder, CRT-VR names Eventide as scan silicon) would enter the value view near DSP3/A7; XB2 (display-stream AV2 for XCD-LED) mid-table, gated on Francis's link question; XB4 (Hexa RAW in IPU 8.2) and XB6 (Wi-Fi 7 direct audio + head pose) mid-low; XB7 low.
- Strengthened: AUD2 (wH105 page already credits Klangkerne with driver-aware excursion/thermal DSP); B4/F1 (wH105 SwiftTap NFC 2.0 pairing).

## V2 cross-check (Dec 16)
- Every row now carries a V2 status (N/E); MF2+MF3 dropped as already decided in FOveros 2.0. Details: 24-V2-CROSSCHECK.md.

## Round 18 (Dec 16)
- C1 re-scored against the kept XMX5 paged FP4 KV engine: 2.05× (impact 4.2 → 3.4, conf 0.6 → 0.7).
- Loop 2 on the 10 lowest-confidence new items: X6, XB7, C8 withdrawn (listed in the generated section above); C9, C3, C5, P4, C10, H2, ST3 upgraded or re-scoped. Detail: `round18/28-SPECULATION-LOOP-2.md`.
