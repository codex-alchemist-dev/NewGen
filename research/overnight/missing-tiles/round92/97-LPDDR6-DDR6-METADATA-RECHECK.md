# Round 92: LPDDR6 metadata and DDR6 ECC recheck (Q17e)

Proposed research, not decided. Francis decides.

## Found
- **LPDDR6 (G, JEDEC slides, S. Moon, Mar 2025):** "DQ12 x BL24 = 288bits = 256bits (Data) + 16bits (Meta Data) + 16 bits (DBI or Link ECC/EDC)". The DM pin is gone, so data and metadata travel as one packet on DQ. The DRAM can "store & manage auxiliary data (Inline ECC parity, Poison bit)" in a meta region inside each bank, with meta read/write. That settles the split that round 72 and SOURCES (Power Systems Design) listed as not public. How the 16 metadata bits are used is left to the host: the slides name inline ECC parity and poison as examples and do not split them further.
- **DDR6 (servethehome preview):** "multiple ECC implementations", and 96 bits as "4×24-bit?". Nothing more on side-band versus on-die ECC. Still not public.

## What it changes
- **Atom (P9-599HF):** B1's ChkTag/MTE-style tags are 4 bits per 16 B granule, 8 bits per 32 B, which fits in 8 of the 16 standard metadata bits. The other 8 carry a host-side detection code (CRC-8-class) plus the poison bit. LPDDR6's on-die ECC still corrects the array. 8 bits are too few for full SECDED over 256 bits, which needs 10; that is a trade-off to note, not a blocker. Result: **the free route works on standard parts, and no NewGen spec change is needed**, assuming V1's LPDDR6X keeps the LPDDR6 packet (A). The 3.1 % carve-out + 16 KB tag cache (round 73) becomes the fallback.
- **Phone day:** the default route costs ~0 % instead of ~0.83-0.96 %. ASYNC checking stays the default.
- **i500 (DDR6):** unchanged. Reserve bits in the NewGen spec, or use the carve-out.

## Edits
- Q17e and its recommendation, HANDOFF line e, and update notes on rounds 72, 73 and 75. SOURCES entry.
- **Ranking:** B1's confidence was cut 0.9 → 0.85 in round 78, partly because of the LPDDR6/DDR6 uncertainty. Half of that is now resolved. Proposed for the next re-rank: 0.85 → 0.875. Not applied here.
