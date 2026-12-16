# Round 80: fresh gap scan

This is research only. The script is `gap_scan.sh` and its output is in `.out`. It greps V1 (Intel/Eventide), the kept v2-docs .md files (read-only `git grep`), every overnight folder and this folder. The verdicts were then read in context.

| Candidate | Where it is already covered | Verdict |
|---|---|---|
| PMIC | V1 TD: "PMIC pre-programmed from predicted load"; this folder's PW items | Covered |
| Haptics driver | This folder (15 files: phone/XR items) | Covered |
| Qi2 / wireless charging | This folder: "Charger-IC and coil work (AIRVOOC/Qi2 class). Only a power-path hook is needed" | Covered (board-level; hook only) |
| Under-display fingerprint | The sensor is a panel module. The SoC side is P2, a secure biometric mode on LPNPU extending V1's "Windows Hello Hardware Root … bound to Pluton" | Covered |
| Barometer | A2's sensor list (with lid/hinge angle, ambient light, proximity, fold state) | Covered |
| USB4 v2 / TB5 retimers | V1 I/O: "Thunderbolt 5 native", "USB4 v2 / DP 2.1 UHBR20 / PCIe Gen 5". Retimers are board parts | Covered (not a tile) |
| eSIM / iSIM | This folder's wireless items (iSIM) | Covered |
| Display TCON | V1 (8 pages) + v2-docs (1 doc) | Covered |
| Battery cell balancing | V1 (8 pages) + v2-docs (3 docs) + PW5 fuel gauge | Covered |
| Payment secure element | F1: NFC controller with the payment SE inside the PSM | Covered |
| Ultrasonic proximity | A2 has a proximity input. A speaker-and-mic "virtual proximity" mode would be firmware on AUD1 + GNA, not a block | Covered. Optional AUD1 firmware note only |
| Hall / lid sensors | A2 (lid/hinge angle, fold state) | Covered |

## Answer
**No new gaps.** All 12 candidates are already in V1, the kept V2 decisions, or this folder's live items. No new rows go into the ranking, which stays at 53 live items. That is a useful negative result: the overnight scope has saturated for these categories.
Note: V1's 4 "Qi2" hits are base64 image data, not text; the coverage is this folder's power-path verdict.
