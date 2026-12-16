# Round 72: "Start here" set on the 599HF phone (P9-599HF)

This is research only, and everything here is proposed. The script is `p9_599hf.py` and its output is in `.out`.

**V1 inputs (SKU page P9-599HF, Atom):**
- 9 physical cores.
- 28 GB of LPDDR6X-9800 on package. No ZAM and no Kache ("no Kache Kore on this line"). ~8 MB SRAM.
- 18.5 Wh pack. On battery, fanless: Supersaver 0.05 W and Efficiency 0.3 W.

## B1 on LPDDR6X: a caveat on round 49
Round 49's family table said B1's "tags ride ECC on LPDDR6X/DDR6 too". **That is not yet verified for LPDDR6X.**

JEDEC LPDDR6 (JESD209-6, per Power Systems Design) moves 288 bits per BL24 access: 256 data bits plus 32 overhead bits for "masking, ECC, and EDC". Dedicated DMI pins are gone, and the metadata travels in the burst. How many of those 32 bits the host may use for its own purposes is not public. B1 needs 8 tag bits per 32 B access.

So there are two routes:
- **Tags in LPDDR6 metadata**, if JEDEC leaves ≥8 host-usable bits per 32 B access. Zero capacity cost.
- **A tag carve-out**: 0.88 GB of the 28 GB (3.1 %), plus a small on-die tag cache. This is how ARM MTE handles memory with no spare ECC bits.

This is added as a sub-point of Q17, because the Atom side of Q17 is not about chipkill: Atom has no ZAM.

## Other items
| Item | On P9-599HF | Verdict |
|---|---|---|
| Kache IGZO refresh / B1 in Kache | No Kache | Not applicable |
| Q17 chipkill | No ZAM | Not applicable (only the B1 metadata question above) |
| MF1 | 1.8 core-s a day, 9 scans, 1.8 J = 0.003 % of the pack (A: 1 W per core under IFS stress) | Fine. Proposed: run only while charging, never in Supersaver |
| A2 | 0.05 mW in standby = 0.1 % of the 0.05 W Supersaver budget (round 43) | Fine. It is the phone's main enabler (G1, A7, PH3+TH3, TH4) |
| A3 | Agents sleep with their tiles. The whole Start-here set adds +0.05 mW in standby (rounds 45 and 60) | Fine, if the round 60 rules hold |
| TH2 | Skin and TIM monitor only. No dock pad, and never a ping in standby (round 60) | Fine |
| DBG1 | Off unless armed. When armed, a 256 MB LPDDR6X carve-out (0.9 %) at ≤1 GB/s, ~1 % of ~105 GB/s net (117.6 GB/s raw × 256/288 data share; A: 4 × 24-bit channels) | Fine |

## Answer
- **Nothing is harmful at 0.05 W**, provided round 60's three standby rules hold. Breaking any of them (agents awake, MF1 in Supersaver, TH2 pings) is exactly what would hurt the phone.
- **Pointless on the phone:** the Kache, IGZO and chipkill parts of the set. They don't exist here.
- **New open point:** whether B1's tags fit in LPDDR6 metadata or need a 3.1 % carve-out. It goes under Q17.

## Sources
- Power Systems Design, "LPDDR6 bandwidth math": https://www.powersystemsdesign.com/articles/lpddr6-bandwidth-math-what-you-gain-what-you-pay-what-you-measure/22/23664 ("256 bits of actual user data … remaining 32 bits handle the overhead (including masking, ECC, and EDC)"). The page's 288-bit figure fits one 12-bit sub-channel over BL24.

> **Update (round 92):** JEDEC LPDDR6 slides give the 288-bit packet as 256 data + 16 metadata + 16 DBI/link ECC/EDC. B1 tags can use 8 of the 16 metadata bits on Atom (assumes LPDDR6X keeps the packet), so the carve-out route becomes a fallback. See round92/97-LPDDR6-DDR6-METADATA-RECHECK.md.
