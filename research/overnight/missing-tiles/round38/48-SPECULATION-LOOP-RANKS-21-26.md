# Round 38: speculation loop on ranks 21-26

Research only, not V2. Everything is **proposed**; Francis decides. Numbers: `loop_ranks21_26.py` / `.out` ((A) = assumption).
Ranks 21-25 are PH2, P2, ST3, R1 and B5. B5 was re-labelled in round 36, so this round takes rank 26 (PH3+TH3) instead.

## Overlap check (V1 repo grep, tile-tech, v1-hub-tiles inventory, v2-docs)
| Item | What already exists | Status |
|---|---|---|
| PH2 instant verified boot via UFS 5.0 inline hashing | V1 PSM: "Intel Boot Guard Verified UEFI boot", "Measured boot, Intel Boot Guard, anti-rollback counters NIST SP800-193 compliant" | N → **E** (extends V1 Boot Guard; PH2 makes it fast, ~262 → ~59 ms) |
| P2 secure biometric mode on LPNPU | V1 PSM: "Windows Hello Hardware Root: Biometric credentials are bound to Pluton hardware" | N → **E** (extends V1 Hello root to the match itself) |
| ST3 guaranteed-hibernate battery reserve | V1 CSME stays "active even during suspend, hibernate, or standby"; no reserve rule | Stays N |
| R1 tail-aware radio batching | tile-tech R15-1, an event-driven root director | Stays N; complements (R1's release windows can ride the director's event wakes) |
| PH3+TH3 skin limits + predictive skin throttle | tile-tech T4 Thermal Twin forecasts *die* hotspots; no V1 skin-temperature claim | Stays N; complements T4 (die vs skin) |

## Pushes
- **ST3 meets PH1-Z(a).** With ≥10× retention, 2 TB of ZAM holds in suspend at ~129 mW instead of 1.29 W.
  - Without PH1-Z(a), a 5 % reserve (3.5 Wh) lasts only 2.7 h.
  - With it, 5 % covers **27 h** of suspend before hibernate is needed, and 10 % covers **54 h**.
  - The hibernate write itself is still ~0.9 Wh / 83 s, so ST3's reserve stays small (about 1.3 % of the pack). It is now a last-resort rule rather than a daily cost.
  - The two proposals should be read together.
- **PH2:** after an update, re-hash only the changed blocks (a Merkle tree kept by the UFS 5.0 inline engine), so verified update-boot costs the same as cold boot. No new number.
- **P2:** the sealed camera chain from round 33 (I3 sensor gate → A9 IPU gate → P2 PSM-keyed match) now ends at V1's own Hello root, so the whole path is V1-anchored.
- **R1:** release deferred traffic on the root director's next event wake (tile-tech R15-1), not on a timer. This adds no wakes of its own.
- **PH3+TH3:** skin temperature lags the die by seconds to minutes. T4 forecasts the die 1-10 ms ahead, and TH3 handles the slow skin limit through the A2 sensors. Two time scales, one HWTD policy.

## Net effect
- Two re-labels, N → E (PH2, P2).
- Three complements recorded (R1 with R15-1, PH3+TH3 with T4, ST3 with PH1-Z).
- No merges, no withdrawals.
