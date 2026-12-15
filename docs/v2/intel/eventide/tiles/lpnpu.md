# LPNPU (Intel 06E): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "88 TOPS. Under One and a Half Watts."
- "The LPNPU is Eventide's intelligence layer that never sleeps."
- Badges: "Intel 06E", "88 TOPS", "Always-On", "Wake-on-Voice", "SONAR"
- Stats: "88 TOPS Peak", "<1.4W Peak Power", "344 TOPS Combined", "<0.3W Idle"
- Roles: "Always-On Inference", "Hardware Thread Director Co-Pilot", "System Intelligence Layer"
- "WiFi SONAR: Presence Sensing" / "Doppler-Shift Presence Detection"

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| L1 | 88 TOPS peak, <1.4 W | KEEP (S) | 88/1.4 = ~63 TOPS/W. That is high. See surpass item 2 |
| L2 | "344 TOPS Combined" | KEEP | 256 + 88 = 344, arithmetic correct |
| L3 | Idle <0.3 W | KEEP | |
| L4 | "Darkmont" LPE ~8 W; "5.7× more power" | KEEP | 8/1.4 = 5.7, correct |
| L5 | DP cores ~22 W, "15.7×" | KEEP | 22/1.4 = 15.7, correct. Label DP is UHP/Sunset Cove, check name |
| L6 | "sub-100ns arbitration advantage over OS scheduler latency" | PROPOSED (awaiting Francis) | No measurement. Mark S, give the test |
| L7 | GMM phoneme analysis on the NPU | PROPOSED (awaiting Francis) | GMM is a CPU/GNA-style workload. Say GNA-style or NPU fixed-function. Coordinate with GNA page |
| L8 | SONAR on "WiFi 6 / 6E" band | PROPOSED (awaiting Francis) | Killer S1 page says SONAR uses 5/6 GHz and "<10 mW" on LPNPU. LPNPU page says "<1.4 W" for the whole tile. Both can be true, but the tile power must be split |
| L9 | "Runs on the same LP Island as the LPE cores and 2DKR tile" | KEEP | Matches the doc tree (LP Island) |

## Kept decisions that touch LPNPU
- 06E. Sits on LP Island beside Darkmont and 2DKR. Touch point with Kache (Francis, round 6) and LPNPU beside HNPU (round 7).

## Surpass list
1. Always-on at under 1.4 W with 88 TOPS: 63 TOPS/W is about 2-6x shipping NPU efficiency figures (S). Give the test that would prove it.
2. SONAR as a presence radar with no camera (G-style: WiFi sensing research exists; S for the product). Lineage: OPPO (SONAR is an Intel and OPPO co-feature in Killer S1 page).
3. Thread-director co-pilot: predictive dispatch from a small model (S). Precedent: Intel Thread Director (G, shipped on Alder Lake and later).
4. Lineage: Sony's always-on sensing in camera AF (BIONZ-family) is a loose precedent for scene pre-classification, used by IPU (G).
