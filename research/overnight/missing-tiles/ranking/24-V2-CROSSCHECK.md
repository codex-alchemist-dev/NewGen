# Cross-check of every proposal against kept V2 decisions (Dec 16)

This is research only. v2-docs was read, not changed: I grepped all 79 markdown files on it for each proposal's keywords and read every hit by hand. False hits were discarded, for example "Thread" matching Thread Director, and "fan" or "ECC" in unrelated contexts. **N** = new. **E** = extends a kept or approved V2 decision. **D** = already decided in V2, so it is dropped from the ranking. File paths are relative to `docs/v2/intel/`. Two shortenings: `elementalist/…` means `eventide/gpu/architecture/elementalist/…`, and `round12/areas.md` means `eventide/packaging/floorplan-x9/out/round12/areas.md` (round 81).

| ID | Proposal | Status | v2-docs reference |
|---|---|---|---|
| A4+PW2 | On-package 48 V power delivery with Intel DrGaN stages | Extends a kept V2 decision | foveros-2/PROPOSED-TECHNOLOGIES.md #5 Deep-stack power spine |
| B1 | Memory tagging in ECC bits | New | (no kept decision found) |
| C1(+H4) | KV placement in Kache gain-cell tiers on top of the kept paged-KV engine | Extends a kept V2 decision | elementalist/xmx5.md kept paged KV cache + weight-stream engine |
| H1 | ZAM row-grain activation | New | (no kept decision found) |
| C2 | PQC engine in the PSM | New | (no kept decision found) |
| A3+MF1 | Silicon lifecycle agents + HWTD-scheduled in-field scan / NPU known-answer tests | Extends a kept V2 decision | nodes/06E/TECH-PROPOSALS.md #2 Edge Verify, #3 Island Sense Mesh (approved) |
| MF2+MF3 | Photonic stack test access (IEEE 1838 analogue) + KGD stage | Already decided (dropped) | foveros-2/PROPOSED-TECHNOLOGIES.md #3 Known-good stack gate, #4 Optical loopback test (decided) |
| C6=G1+N1 | Dual-frequency GNSS + NR-NTN satellite messaging | New | (no kept decision found) |
| B4=U1+T1+F1 | UWB 802.15.4ab (extends SONAR) + Thread + NFC | New | (no kept decision found) |
| CAM1 | In-chassis multi-sensor camera ports | New | (no kept decision found) |
| A2 | Sensor I/O + batching front-end feeding GNA (incl. skin, hinge, free-fall inputs) | New | (no kept decision found) |
| PH1 | Phone-tier budget inside V1 Connected Standby | New | (no kept decision found) |
| PW5+PH5 | Impedance fuel gauge + brownout current limit | New | (no kept decision found) |
| TH2 | Online thermal-path resistance (TIM/VC/dock contact) | New | (no kept decision found) |
| ST1 | Storage-DMA front-end feeding the approved Elementalist engine + decoder IP for 97 Druid-only SKUs | Extends a kept V2 decision | elementalist/game-compression.md (kept engine) |
| ST4+ST5(+B3) | Inline storage crypto keyed from PSM + one-command crypto-erase | New | (no kept decision found) |
| R1-R7 | RAS bundle (poison, patrol scrub, chipkill ZAM, lockstep HWTD root, FOveros retry/sparing, Kache ECC) | Extends a kept V2 decision | foveros-2/PROPOSED-TECHNOLOGIES.md #7 Lane spare map covers R5 sparing |
| DBG1 | Cross-tile trace hub with global FOveros timestamp | New | (no kept decision found) |
| P1 | PSM memory integrity + anti-replay | Extends a kept V2 decision | elementalist/final-sweep.md kept GPU confidential computing |
| TH4 | Ambient-masked fan control via GNA | New | (no kept decision found) |
| PW1 | Dual-EPR input aggregation | New | (no kept decision found) |
| PW3+PW4 | Charge-aware AFFINITY + bypass charging | New | (no kept decision found) |
| PH3+TH3 | Skin-temperature limits and predictive skin throttle | New | (no kept decision found) |
| AUD1 | Named capture path (beamform -> GNA -> ambisonic) | New | (no kept decision found) |
| MF4 | Signed RMA black box in MRAM over CSME out-of-band | New | (no kept decision found) |
| TH1 | Virtual hotspot sensors (+ per-tier sensors if stacked) | Extends a kept V2 decision | nodes/06E/TECH-PROPOSALS.md #3 Island Sense Mesh |
| PH2 | Instant verified cold/update boot via UFS 5.0 inline hashing | New | (no kept decision found) |
| C4 | CXL 3.2 / 4.0 | New | (no kept decision found) |
| A7 | Vision & XR pose unit (kHz IMU/VIO); warp itself already kept | Extends a kept V2 decision | elementalist/api-feature-audit.md kept late-warp + beam-raced slice warp |
| ST3 | Battery-backed persistence domain | New | (no kept decision found) |
| C9=W1 | Wi-Fi 8 UHR | New | (no kept decision found) |
| A9 | Camera privacy engine | New | (no kept decision found) |
| C5 | ZAM logic-layer PIM | New | (named only as research in elementalist/whole-chip.md) |
| C7 | MRAM state retention for non-06E tiles | Extends a kept V2 decision | nodes/06E/TECH-PROPOSALS.md #1 Vault Ferro (NV flops) |
| P3 | HNPU partitions as HWTD-schedulable cores | Extends a kept V2 decision | elementalist/final-sweep.md kept MIG-style partitioning |
| CAM5 | Per-pixel night-video denoise | New | (no kept decision found) |
| A5 | DLB inside the HWTD for every family | New | (no kept decision found) |
| CAM2-4 | Genlock, S-Log3 preset, APV codec | New | (no kept decision found) |
| AUD2(+XB5) | Speaker-protection DSP (wH105 page credits Klangkerne with it) | New | (no kept decision found) |
| B5 | Integrated SIM in the PSM | New | (no kept decision found) |
| B6=AUD3 | Audio-haptic waveform engine | New | (no kept decision found) |
| P2 | Secure biometric mode on LPNPU | New | (no kept decision found) |
| ST2 | NVMe Computational Programs + near-storage filter | New | (no kept decision found) |
| C10 | Neuromorphic event-vision core | New | (no kept decision found) |
| DSP3 | Display-pipe scaler/colour engine | New | (partly covered: floorplan round12/areas.md 2DKR overlay pipes with scaler + HDR) |
| A1 | Home tile for Xeon accelerators | New | (no kept decision found) |
| DSP1 | One-lane iDP Lite (low priority) | New | (no kept decision found) |
| H2 | LPDDR6X/DDR6 per-bank PIM | New | (no kept decision found) |
| P4 | UCIe partner-chiplet port over FOveros | New | (no kept decision found) |
| A8 | High-speed Ethernet / RDMA NIC | New | (no kept decision found) |
| C8 | CGRA / eFPGA fabric tile | New | (no kept decision found) |
| C3 | Photonic external I/O chiplet | New | (no kept decision found) |
| X6 | 6G-ready front-end headroom | New | (no kept decision found) |
| XB1 | Puretone + Skip-Scan feeder in the Display Engine (CRT-VR scan silicon) | Extends a kept V2 decision | elementalist/api-feature-audit.md kept beam-raced slice warp on the display tile |
| XB2 | Display-stream AV2 encoder for XCD-LED (link question open) | New | (no kept decision found) |
| XB4 | Hexa RAW 6-channel path in IPU 8.2 (alpha0) | New | (no kept decision found) |
| XB6 | Killer S1 <-> Klangkerne Wi-Fi 7 direct audio + head pose | New | (no kept decision found) |
| XB7 | Ruby-lifetime chassis thermometer | New | (no kept decision found) |

## Summary
- **1 dropped (D):** MF2+MF3. FOveros 2.0 V2 already decided the "Known-good stack gate" (#3) and the "Optical loopback test" (#4). My round-13 yield maths (~62 % → ~99.5 % good X9 packages) is supporting evidence for that decision.
- **11 extend kept decisions (E).** Each one is now framed as an addition to the named decision:
  - A7 keeps only the kHz pose source. Late-warp and beam-raced slice warp are already kept on the display tile.
  - C1 keeps only KV placement in Kache gain-cell tiers. Paged KV and weight streaming are already kept in XMX5.
  - R5 sparing is covered by FOveros #7.
  - C7 MRAM is only for tiles outside 06E, which already has Vault Ferro NV flops.
  - A3 and TH1 sit on 06E Island Sense Mesh and Edge Verify.
  - P1 adds CPU and ZAM integrity and anti-replay beside the kept GPU confidential computing.
  - P3 extends kept MIG-style partitioning to the HNPU.
  - A4 builds on FOveros #5 Deep-stack power spine.
  - XB1 feeds the kept beam-raced slice warp.
- **Round 17 (OX2, OX4, OX5)** was already re-scoped this way: the Elementalist quantum-inspired blocks, the per-domain TRNG split, and the 04A Recovered-Energy Clock Mesh.
- **Everything else is new (N).** No kept V2 decision covers it. Phone, power, thermal-sensing, storage, wireless and debug items are mostly untouched by V2 so far, which fits V2 having focused on nodes, FOveros, Elementalist and the X9 floorplan.
