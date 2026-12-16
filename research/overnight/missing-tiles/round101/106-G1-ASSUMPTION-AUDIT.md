# Round 101: G1 assumption audit (phone positioning radios)

Proposed research, not decided. Francis decides. G = grounded, A = assumption, S = speculative.

G1 (rounds 1, 9, 31): a dual-frequency GNSS receiver (L1+L5) on the Killer S1, batched via the A2 sensor front end. It is the prerequisite for tile-tech W2 (NTN, which took over N1's satellite half in round 31). UWB (U1) rides with it, ~3-4 mm² together.

**Re-proposal check:** round 9 found that V1's Killer S1 has no GNSS, UWB or satellite. Tile-tech W2 is the NTN link only and names G1 as its timing source. The ranking marks G1 as N. Not a re-proposal.

| # | Assumption | Label | Check | Changes the verdict? |
|---|---|---|---|---|
| 1 | Continuous L1+L5 tracking ~15 mW (r9) | A, **pessimistic** | Broadcom BCM4778 (7 nm, integrated L1/L5 LNAs, no interstage SAWs): **4 mW L1 only, 6 mW L1+L5** typical (GPS World) | Improves it. Continuous tracking is 6 mW, not 15. Batched at ~10 % it is ~0.6 mW (r9 said ~1.5), and the PH1 standby share falls from ~15 % to ~6 % |
| 2 | Batching belongs in A2 | A (design) | Same role as IMU batching; A2 is #2 in the Start-here set | Dependency stays: G1's standby win needs A2 |
| 3 | UWB power and accuracy | G | Commercial UWB peaks: NXP SR040/SR150 ~236 mW TX / 207 mW RX, ±10-15 cm; Qorvo DW3220 63 / 158 mW, ±5 cm (arXiv 2311.14523, Table I) | No. Ranging bursts last milliseconds, so the average is small. Proposed: UWB only on demand (Find, car key, handoff), never always-on |
| 4 | ~3-4 mm² for GNSS + UWB on the S1 | A | No public die area. BCM4778 is "35 % smaller" than its predecessor with no mm² figure | Not a verdict change; it stays an estimate. Q-list item: none needed |
| 5 | GNSS timing for W2 | A, standard | NTN uplinks need GNSS-derived time and frequency (3GPP NTN practice) | No |

## Verdict
G1 holds, and its power is better than assumed: 6 mW continuous and ~0.6 mW batched, on grounded 7 nm silicon. UWB is on demand only. Area stays an estimate. **Confidence stays 0.9.** Impact is unchanged, because the standby saving is already inside the phone budget figures. No re-rank.

## Edits
- Update note on round9/18. SOURCES entry, appendix, README.

> **Update (round 160):** #4's area is now bounded. The BCM4778 package is 2.4 × 2.7 mm (~6.5 mm², 7 nm, including the regulator and LNAs), so GNSS is ~3-4 mm² on 14A-E and G1+U1 is ~4.5-5.5 mm² (A). No re-rank. There is also an L6 option, after Qualcomm X105's 2026 quad-frequency GNSS. See round160/165.
