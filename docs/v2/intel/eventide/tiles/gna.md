# GNA 5.0 (Intel 14A-E): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "The Engine That Never Sleeps"
- "GNA 5.0 is the ultra-low-power Gaussian and neural inference co-processor dedicated to continuous audio and speech workloads."
- Badges: "Sub-mW Idle Power", "GMM + DNN Dual Pipeline", "HW Offload Zero CPU Cost", "14A-E Process Node"
- Timeline: "Ice Lake (2019) GNA 1.0", "Meteor Lake (2023) GNA 3.5", "Eventide (2026) GNA 5.0 revived as dedicated audio co-processor"
- Spec: "Max Power (Active) 45 mW (sustained audio processing)", "Idle Power <1 mW"

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| G1 | "GNA 3.5 through Arrow Lake" in the body text | PROPOSED (awaiting Francis) | The same page puts GNA 3.5 on Meteor Lake in the timeline. Pick one. Public record: Meteor Lake shipped GNA 3.0; verify before publishing |
| G2 | "Sub-mW idle" vs "<1 mW" | KEEP | Same claim, two phrasings |
| G3 | 45 mW active | KEEP (S) | |
| G4 | "OpenVINO 5.0 GNA Plugin" | PROPOSED (awaiting Francis) | OpenVINO version naming follows V1 across the tile set. Confirm once |
| G5 | "Vision inference for audio-visual context" in GNA 5.0 | KEEP (S) | Scope creep for a GMM/DNN block; note it |
| G6 | 14A-E for minimum leakage | KEEP | |

## Surpass list
1. Always-on speech at sub-mW idle (S). Precedent: GNA 1.0 to 3.5 are G, always-on audio blocks are common.
2. GNA + LPNPU split: GNA owns continuous audio, LPNPU owns wake-on-voice intent (G-style split; keep the boundary clear in both pages).
3. Lineage: Intel's own GNA line (G).

## V1 verbatim additions (audit item 4)
- "BF16 & INT8 support for wider model compatibility"
## Record
- V1 history line "Meteor Lake (2023) GNA 3.5" stands as the record. The proposed change awaits Francis (OPEN-QUESTIONS Q10).
