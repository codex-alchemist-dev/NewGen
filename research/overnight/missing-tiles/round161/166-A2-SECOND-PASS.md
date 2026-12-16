# Round 161: A2 second pass (sensor I/O + batching front end feeding GNA)

> **Update (round 216):** Third pass: Intel still ships ISH on Panther Lake (HP firmware upstreamed May 2026; per-OEM blobs). A2 = ISH successor in the LP Island (lineage, G). Rule: one signed firmware + HID-sensor interface. Rank 12 unchanged (round216/236).

Research only; everything here is proposed. Francis decides. A2 is rank 12 (value 2.25, confidence 0.9, status E: it extends V1's LP Island and always-on inference). It is the hub item from r42 and unblocks G1, A7, PH3+TH3 and TH4. First audit: r102 (round102/107). Numbers re-checked across r1, r3, r7, r12, r42, r43 and r102.

## V1 check (first)
- Re-grepped Intel/Eventide/** (style/script stripped) for sensor hub, ISH, sensor fusion, IMU, accelerometer, batching: **0 hits**. V1 has GNA ("microwatt-class ... sensor streams"), LPE "ambient sensor processing" and the never-sleeping LPNPU (r102), but no block owns raw sensor I/O, FIFO batching or fusion. A2 stays an extension; not a re-proposal.

## A/S numbers still open
| # | Number | Label after r102 | Status |
|---|---|---|---|
| 1 | **Fusion ≤~2 mW, batching ~0.05-0.5 mW on 06E** | A (upper end grounded on Bosch BHI260AB 1.8 mW) | **Weakest: checked this round** |
| 2 | LPE wake alternative 9-18 mW | G (V1) + A | Kept |
| 3 | Standby +20-54 % on 5,000 mAh Atom phone | A | Kept (caveat stands) |
| 4 | FIFO 16-32 KB | A | Kept |
| 5 | Wake latency | A + tile-tech R15-1 | Kept |
| 6 | Area 0.1-0.3 mm² | A | Checked below (indirect) |

## Weakest number: integrated fusion power
- STMicroelectronics ISPU (in-IMU 32-bit RISC DSP, 8 kGE, 5/10 MHz, 70 µW/MHz CoreMark) published current per function, sensor power excluded:
  - **6-axis fusion 226 µA** (accel+gyro 104 Hz HP); 9-axis 370-380 µA.
  - Event detectors: wrist tilt 4 µA, fall detection 14 µA, pedometer 16 µA, activity recognition 27 µA.
- At ~1.8 V that is **~0.41 mW for full 6-axis fusion** and **~7-50 µW for event detectors**, on a MEMS-companion ASIC node far older than 06E.
- **Result:** #1 becomes **G-bounded**. Proposed quote: **A2 ~10-50 µW for event batching/detectors, ≤~0.4 mW for continuous 6-axis fusion** (shipping-silicon upper bound; 06E should beat it). r102's "≤~2 mW" (discrete Bosch hub incl. MCU overhead) is now the pessimistic bound.
- **Area (#6):** the ISPU core is 8 kGE. Even with 32 KB FIFO SRAM and I/O muxing, 0.1-0.3 mm² on 06E is comfortably generous. Kept as A, now low-risk.
- **Trade-off up front:** ST's route puts the processing **inside the sensor** (no SoC block needed at all). That is a real alternative to A2. A2's case is that it aggregates many sensors (IMU, hinge, skin-temp, G1 fixes, free-fall) into one FIFO feeding GNA and wakes R15-1, which per-sensor ISPUs don't do. Proposed: A2 should accept pre-processed events from smart sensors as well as raw streams, so either route works.

## Verdict
- Confidence stays 0.9 (cap used for top items), value 2.25, rank 12. Power quote tightened (≤~0.4 mW fusion, grounded). Smart-sensor passthrough added as a proposed design rule.
- Standby gain (#3) improves slightly with the lower fusion figure, still within r3's range; not re-computed.
- No top-10 change; MORNING-BRIEF and HANDOFF untouched.

## Sources
- ST, "Intelligent Sensor Processing Unit" presentation: https://www.st.com/content/dam/st-developer-zone/st-edge-ai-suite/edge-ai-explained/pdf/presentation-intelligent-sensor-processing-unit.pdf (fetched; 226 µA 6-axis fusion, event µA list, 8 kGE, 70 µW/MHz).
- Mouser, LSM6DSO16IS: https://www.mouser.in/new/stmicroelectronics/stm-lsm6dso16is-inemo-inertial-module/ (fetched; 0.59 mA HP / 0.46 mA LP combo, ISPU excluded).
- Bosch BHI260AB (via r102).
