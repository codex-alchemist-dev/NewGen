# Round 257: kept-decision reconciliation, ranks 1-5

Research only. Not V2. Proposed; Francis decides. Read-only grep of origin/v2-docs (FRANCIS-DECISIONS.md, nodes/*, foveros-2/*, eventide/*) for each item.

| Rank | Item | Kept decision it touches | Covered by kept (strip) | Remains new | Score |
|---|---|---|---|---|---|
| 1 | B1 memory tagging in ECC bits | Kept "ECC and scrub on IGZO, ZAM and SRAM; upset counters to HWTD" (Dec 16 20:36 PH, soft errors) | Nothing: kept ECC is for soft errors, no tags | Tag bits carved from the kept ECC budget, checked at the MC for every engine (ChkTag-compatible). Now must state the ECC-strength trade explicitly against the kept soft-error scheme. | unchanged |
| 2 | TH2 online thermal-path resistance + HWTD ping | Kept "Island Sense Mesh shared with HWTD telemetry; dense sensing everywhere" (Dec 16 11:08 UTC) and "Tj ≤ 105 °C enforced by HWTD thermal control" (Dec 16 12:43 UTC) | The sensors themselves (Island Sense Mesh) and the 105 °C enforcement | The online R_th measurement (heat ping + response fit for TIM/VC/dock path) and the dock ramp gate | unchanged (cost was already low; sensors were assumed shared) |
| 3 | MF4 signed RMA black box in MRAM | Kept "NV flops on 06E" (ferroelectric) and Q22 lean HZO (r248) | None directly; MRAM is not kept anywhere (grep: no MRAM in kept docs) | Black box itself. Storage medium should follow Q22 (HZO, one NVM NewGen-wide) instead of MRAM. Item text updated to "NV black box (HZO per Q22)". | unchanged |
| 4 | AUD1 named capture path + multichannel AEC | V1 inventory lists "Ambisonic / HOA Encode" (V1, not a V2 decision); 14A-E roster T2 is radio uplink beamforming, unrelated | Ambisonic encode exists in V1 (already known, r8) | The named path (beamform -> GNA -> ambisonic) and the Klangkerne reference tap for multichannel AEC | unchanged |
| 5 | TH1=T4 virtual hotspot sensors | Kept Island Sense Mesh (per-island sensors) + HWTD thermal control | Physical per-island sensors | The virtual hotspot model between sensors (and per-tier for stacks), exposed to the OS (r209 rule) | unchanged |

## Result
No scope shrank enough to re-score. TH1 and TH2 now read as the **thermal uses of the kept Island Sense Mesh**, which strengthens them (sensor cost was the only shared cost, and Francis already accepted it). MF4's medium moves from MRAM to the Q22 NVM. Top 10 unchanged.
