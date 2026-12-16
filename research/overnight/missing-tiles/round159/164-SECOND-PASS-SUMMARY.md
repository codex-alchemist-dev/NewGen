# Round 159: second-pass summary, value top 10 (r150-r158)

Research only; everything here is proposed. Each top-10 item already had a first assumption audit. This second pass took the single weakest number per item and checked it with fresh evidence (web, 2025-2026) or a physics bound. TH1=T4 is merged (M), so it was not passed again.

## Results
| Rank | Item | Conf before → after | Weakest number checked | Fresh evidence / method | Correction or new rule |
|---|---|---|---|---|---|
| 1 | B1 | 0.9 → 0.9 | ChkTag tag geometry (A, unpublished) | Sensitivity table (MTE-like 4 b/16 B) | Only wider tags reach the costed fallbacks |
| 2 | TH2 | 0.85 → 0.85 | Own 1-D ping calculation | Re-derived | **r96 ZAM ping 0.8 K → ~0.02 K** (undetectable). Small tiles 0.37 K at 20 W; CPU block ~0.5 K |
| 3 | MF4 | 0.9 → 0.9 | Magnetic immunity near the dock | arXiv 2409.05584 (STT-MRAM safe to tens of mT); NdFeB 25 mT @10 mm, 4.6 mT @20 mm | **Rule: dock latch magnets ≥20 mm from PSM** |
| 4 | AUD1 | 0.9 → 0.9 | 2 pJ/MAC DSP/GNA (A) | Break-even calc: X9 57, 594H 86, phone 225 pJ/MAC | ≥28× margin |
| 6 | ST4+ST5 | 0.9 → 0.9 | Purge status + engine throughput | NIST SP 800-88 Rev. 2; Rambus ICE-IP-338 (50 Gbps-2 Tbps) | Crypto-erase = Purge only with encrypt-from-first-write, all keys (incl. escrow) zeroized, FIPS 140 for federal |
| 7 | DBG1 | 0.9 → 0.9 | Cross-tile timestamp sync | Qualcomm US 11,625,064 (~52 ns) | **Basis is tile-tech F3 Comb Clock = PROPOSED, not kept** (status string fixed in r156) |
| 8 | XB6 | 0.85 → 0.85 | Wi-Fi earbud latency | vivo TWS 5 Pro: 4.6 Mb/s 96/24, ~42 ms | Shipping ~20× the sub-2 ms canon; battery 11 h BT vs 5 h Wi-Fi (caution for the wH105 page owner) |
| 9 | A3+MF1 | 0.9 → 0.9 | In-field scan cadence | SemiEngineering Sep 2026 (SDE ~1/1000 servers, 80 % time-0, >70 % caught by one test) | **MF1 = front-loaded 2-4 week campaign, then ~1 scan/core/day; seed rotation mandatory** |
| 10 | PW5+PH5 | 0.9 → 0.9 | −20 °C R multiplier ×3.5 | Secondary 3-5× band; Honor 2025 markets 10 % / −20 °C | A higher multiplier strengthens PH5 |

## Rank-status check
- Only DBG1's string was stale. It was fixed in r156 with a reason. A3+MF1's "approved" matches Francis's Dec 16 02:31 PH approval of the 06E proposals. The other items are N (new), so there are no strings to fix this round.

## Outcome
- **No confidence changes and no re-rank. The top 10 and the brief's top 5 are unchanged**, so MORNING-BRIEF and HANDOFF are untouched.
- Three items gained design rules from this pass: MF4 (magnet spacing), A3+MF1 (scan cadence) and ST4+ST5 (Rev. 2 Purge conditions).
- Two items had corrections: TH2 (ZAM ping) and DBG1 (basis label).
- Open for Francis (no new questions; these are covered by round 37 and round 149): Q14 on-battery gaming profile (PW5+PH5), XB6 latency target vs shipping reality.
