# Reconciled list: missing-tiles items vs kept decisions (started r257)

Research only. Not V2. One row per item, in rank order. "Kept" = Francis decisions in origin/v2-docs (read-only).

| Rank | Item | Kept decision touched | Remaining new part | Score change |
|---|---|---|---|---|
| 1 | B1 | Kept ECC + scrub on memories (soft errors) | Tags in the ECC budget, MC check for every engine; state ECC-strength trade | none |
| 2 | TH2 | Island Sense Mesh + HWTD Tj ≤ 105 °C | Online R_th measurement + dock ramp gate | none |
| 3 | MF4 | 06E NV flops; Q22 (HZO lean) | NV black box over CSME OOB; medium per Q22, not MRAM | none |
| 4 | AUD1 | V1 ambisonic encode (V1, not kept V2) | Named capture path + Klangkerne AEC reference tap | none |
| 5 | TH1=T4 | Island Sense Mesh + HWTD thermal control | Virtual hotspot model, OS-exposed | none |
| 6 | ST4+ST5(+B3) | V1 Key Locker; kept security rule (area -> Francis) | Inline AES-XTS in NVMe path + crypto-erase (Francis Q: area) | none |
| 7 | DBG1 | Elementalist GPU latency stamps (approved) | Chip-wide epoch over FOveros (no fabric change), Jank Ledger trigger | none |
| 8 | XB6 | Kept floorplan (2 S1 + Klangkerne) | Direct S1->Klangkerne audio + head pose path | none |
| 9 | A3+MF1 | Kept ageing monitors + idle self-healing (30-yr rule) | Agent policy + idle-only in-field scan/KAT | none |
| 10 | PW5+PH5 | Kept per-island regulators (current-limit actuator) | Impedance fuel gauge + brownout policy | none |
| 11 | G1 | None | Whole item | none |
| 12 | A2 | Island Sense Mesh (die only); GNA (V1) | Platform sensor front-end + batching into GNA | none |
| 13 | A9 | Kept display tile + overlay planes (Elementalist §7b) | Privacy engine; indicator plane blended last | none |
| 14 | D1 | Kept display-tile XeLL scheduler, frame pacing | Power-side refresh governor per region/plane | none |
| 15 | TH4 | Kept twin-fan laptop + VC-fin dock fans | Ambient-masked fan policy, dock fans first | none |
| 16 | P1 | Zero-cost security rule; kept GPU confidential computing | Whole item; needs area -> Francis question | none |
| 17 | AUD2(+XB5) | None | Whole item (extends V1 Klangkerne) | none |
| 18 | C10=tile-tech I2 | None (Island Sense Mesh is on-die only) | Whole item | none |
| 19 | CAM3-4 | None | Whole item | none |
| 20 | PH1-Z | Kept 06E-M ZAM long-retention (>=10x JEDEC) + active power-down | Temp-compensated SR + periphery-floor gating; note for ZAM V2 topic | impact 3.0->2.0, rank 20->29 |
| 21 | ST3 | Idle <1 W; ZAM 06E-M retention + power-down | Whole item (energy reserve for image write-out) | none |
| 22 | P2 | Zero-cost security rule; V1 Windows Hello root | Whole item; needs area -> Francis question | none |
| 23 | PH2 | V1 Boot Guard/Secure Boot; approved 14A-E TPM 2.0 v1.85 PQC | Inline storage hashing feeding the kept chain | none |
| 24 | PH3+TH3 | Island Sense Mesh (die); HWTD Tj 105 C | Chassis skin sensors + skin model in HWTD | none |
| 25 | ST1b | Kept Elementalist game-compression engine | Same engine IP on Druid-only SKUs | none |
| 26 | D4 | Puretone; kept display tile | Whole item (luma-only, opt-in) | none |
| 27 | B5 | Kept PSM Pluton 2.1 + EGP | Whole item; PSM area -> Francis question | none |
| 28 | C9=W1 | Merged into tile-tech W1; **r296: already kept** (approved 14A-E roster S1, Wi-Fi 8 on Killer S1) | Nothing left | dropped |
| 29 | R1 | V1 Killer S1, LP Island, HWTD telemetry | Radio-awake hint | none |
| 30 | C1(+H4) | Kept XMX5 paged FP4 KV; kept Kache SRAM + IGZO tiers | Eviction + placement policy on both | none |
| 31 | XB4 | Kept IPU 8.2 on 06E beside BionzXR | Whole item (wording: 06E IPU) | none |
| 32 | XB1 | Merged into tile-tech DS1/DS2 | n/a | n/a |
| 33 | PW3+PW4 | Kept per-island regulators + edge tiles (downstream) | Whole item; grouped with A4+PW2 upstream | none |
| 34 | B6=AUD3 | None | Whole item (extends Klangkerne) | none |
| 35 | P3 | Kept HWTD director cores; "scalability through cores" | Whole item | none |
| 36 | H1 | Kept ZAM 1.2 pJ/bit | Whole item (offered to ZAM V2 topic) | none |
| 37 | R1-R7 | Kept ECC+scrub, HWTD spare cores, DICE, FOveros lane spares | Poison containment + chipkill-class ZAM ECC | impact 3.5->2.0, rank 37->47 |
| 38 | PW1 | None | Whole item; platform-power group | none |
| 39 | B4 | None | Whole item | none |
| 40 | PH1 | Kept idle <1 W | Whole item (tens of mW inside the 1 W ceiling) | none |
| 41 | R2 | V1 Full MLO; approved Wi-Fi 8 (14A-E S1) | Whole item (power policy) | none |
| 42 | DSP3 | Kept display tile/overlay planes; floorplan 2DKR scaler sizing | Puretone-safe colour engine | none |
| 43 | CAM1 | Approved 14A-E PHY roster (no camera PHY) | Whole item; 14A-E PHY addition -> Francis | none |
| 44 | C5 | Merged into tile-tech Z3 | n/a | n/a |
| 45 | A5 | V1 Xeon DLB; kept HWTD director cores | Whole item | none |
| 46 | A7 | Kept late-warp engine (display tile) | Pose/VIO feeding the kept warp | none |
| 47 | CAM5 | V1 per-scene denoise; IPU on 06E | Per-pixel raw video denoise | none |
| 48 | C7 | Kept 06E NV flops; 04A says not used on 04A | HZO NV flops on 04A/14A-E; node-lock -> Francis | none |
| 49 | C4 | Merged into tile-tech IO3 | n/a | n/a |
| 50 | H2 | Kept MC tile on 14A-E | PIM commands in the kept DDR ctrl | none |
| 51 | A4+PW2 | Kept regulators (<=2.4 V rail) | 48 V input stage (r250); heads platform-power group | none |
| 52 | XB2 | None (V1 MFX note is playback) | Whole item | none |
| 53 | P4 | Approved 14A-E UCIe 1.1 48G | Partner-chiplet use of the approved PHY | none |
| 54 | DSP1 | V1 eDP 1.6; 14A-E PHY roster (no MIPI) | DSI-2 TX; shares CAM1 PHY question | none |
| 55 | ST2 | None | Whole item | none |
| 56 | A1 | V1 Xeon accelerators; kept node rule | Whole item; home = Francis question (b) | none |
| 57 | C3 | Locked FOveros 2.0 parts | Off-package photonic I/O chiplet | none |
| 58 | D2 | Floorplan 2DKR decompression | Shared compressed-surface format | none |
| 59 | A8 | V1 2.5GbE | Xeon NIC + 1588; laptops via dock | none |
| - | MF2+MF3 | Approved FOveros #3 KGS gate, #4 optical loopback | Already dropped as decided | n/a |

**Reconciliation complete (r257-r268): 2 re-scores (PH1-Z, R1-R7), top 10 unchanged. Summary and Francis questions: round268/301-RECONCILE-final.md.**
