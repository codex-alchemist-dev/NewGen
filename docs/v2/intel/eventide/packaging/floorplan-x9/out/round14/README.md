# X9 round 14: B6c table and numbers aligned with the rulings (Dec 15 2026)
Layout unchanged (B6c, LOCKED, 58.4 x 71.3 mm). Only the tile/node table and the power inputs change.

| Ruling | State in fp.py |
|---|---|
| IPU on 06E | already 06E since round 10 (8.7 mm²) |
| Thread Director on 06E | already 06E since round 10; 8 director cores since round 12 (6.8 mm²) |
| 14A-E logic 14.0x | already applied in round 11a |
| ZAM 2 TB, 256 GB per stack | **applied now**: tile renamed; idle 0.80 W and self-refresh 0.161 W per stack (x2.0 vs the 128 GB basis; was x1.258 for 161 GB). Dynamic power stays bandwidth-based (1.2 pJ/bit). |
| PSM EGP only, no Pluton | applied in round 14, then **REVERTED after audit 06**: tile is "PSM (CSME 2.0, Pluton 2.1 + EGP, vPro)", the V1 dual root of trust. Area and watts unchanged. |

**14A-E area.** The model's 14A-E total is **384 mm²**, not ~359: MC 143.2, I/O 56.3, Killer S1 2 x 37.2, display 32.1, MFX 21.5,
PSM 19.5, Klangkerne 18.0, 2DKR 10.8, GNA 8.7 (see `areas.md`). The ~25 mm² gap is about the size of 2DKR's growth (V1 ~4 -> 10.8 proposed, awaiting Francis;
not a Francis number) plus rounding. IPU is not in it.

| Case | Peak | E1080 | CPU | ZAM | MC | ZAM stacks W | MC W |
|---|---|---|---|---|---|---|---|
| 176 W game | 84.0 C | 82.1 | 82.8 | 79.5 | 76.5 | 20.8 | 8.0 |
| 176 W CPU render | 89.7 C | 84.5 | 89.7 | 82.5 | 77.8 | 16.0 | 5.6 |
| 2 kW, VC-fin dock (ZAM 20 TB/s) | 94.7 C | 92.5 | 94.7 | 83.3 | 66.4 | 198.4 | 96.8 |
| 2 kW + ZAM at 42 TB/s peak | 98.9 C | 96.9 | 98.9 | 90.1 | 78.2 | 409.6 | 202.4 |
Compared with round 13 (83.5 / 89.1 / 94.6 C), the 2 TB idle power adds ~3 W, so there is no change that matters. Everything stays under Tj 105 C,
including ZAM at its 42 TB/s peak.
