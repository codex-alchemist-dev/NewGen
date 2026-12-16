# Round 176: second-pass summary, r172-r175 (PH2, ST3, B5, PH3+TH3)

Research only; everything here is proposed. Francis decides.

## Results
| Rank now | Item | Conf / impact before → after | Weakest number checked | Fresh source | Correction / new rule |
|---|---|---|---|---|---|
| 21 | **ST3** guaranteed-hibernate reserve | impact **2.0 → 2.5**, conf 0.7 | ~40 W hibernate draw, plus the r114 "hibernate rare" claim | Samsung 9100 PRO datasheet (write 7.2-8.8 W); Micron IDD6 (via r166) | **Knock-on of r166.** 2 TB at 10× refresh is 0.19-0.94 W, not 0.13 W. So 1 Wh lasts ~1-5 h and overnight hibernation is routine on TB SKUs. Rule: hibernate after N h of standby or at the reserve, whichever comes first. 40 W is conservative |
| 22 | PH2 instant verified boot | 0.8 → 0.8 | UFS 5.0 inline-hashing semantics | JEDEC JESD220H / JESD223G (UFSHCI 5.0, Mar 2026); Embedded Computing Design (Jun 2026) | **Host-side, in the UFSHCI path**, so it is a hardware hash-on-read in the I/O tile: ~9 ms for 96 MB. Algorithm unpublished. The PSM root stays the trust anchor |
| 24 | PH3+TH3 skin limit | value 1.33 kept | IEC 62368-1 TS1 values | UL touch-temp brief (TS1 table) | 48 °C for > 1 min contact is G (any material). 43 °C long contact is still A. **Rule: Ceraluminesium uses metal-class limits** (51 °C, not 60 °C, for 10 s-1 min) |
| 27 | **B5** iSIM in the PSM | conf **0.9 → 0.85** | Consumer-phone deployment | 1GLOBAL (Jan 2026, vendor-biased) | **Adoption risk:** ~0.8 M iSIM devices in 2024, mostly IoT, and no named phone. Rule: the PSM TRE presents iSIM or eSIM profiles, with an optional eUICC footprint |

## Outcome
- Two re-ranks, both documented in rank_all.py: ST3 impact up (r173) and B5 confidence down (r174).
- **The top 10 and the brief's top 5 are unchanged**, so MORNING-BRIEF and HANDOFF are untouched.
- The r166 self-refresh floor finding now affects three items: PH1-Z, ST3, and the floorplan's ZAM self-refresh figure.
- The running list of Francis questions is in round176/182-OPEN-QUESTIONS-R150-R175.md.

## Sources
- No new sources; this collects r172-r175.
