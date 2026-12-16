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
