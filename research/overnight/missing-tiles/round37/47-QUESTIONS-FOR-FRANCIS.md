# Round 37: every open question for Francis, consolidated

Research only, not V2. Nothing here is decided.
This file gathers every open question from rounds 1-36 in one place. For each one it gives the context file and the default this research would assume if Francis doesn't rule. The default is a **proposal, not a decision**.
Questions 1-16 match the morning brief. Questions 17-21 are new since round 24.

## Memory and ZAM
| # | Question | Context | Default assumed |
|---|---|---|---|
| 1 | C1: logic in the Kache tier stack? | `deep/`, `round18/` | yes, as KV eviction/placement on the kept XMX5 paged KV engine |
| 5 | Spare ZAM die per stack? | `round15/` | no; RAS bundle sparing instead |
| 15 | Require 06E-M ZAM ≥10× JEDEC retention (+ TCSR)? If not: skip refreshing empty arrays (PASR)? | `round20/`, `round21/`, tile-tech R4-4 | yes (route a, keeps the never-gate rule) |
| 16 | X9 ZAM idle (6.4 W) exceeds V1's 5.7 W Efficiency: low-power active idle, or does 5.7 W exclude memory? | `round21/` | being sized by tile-tech |
| **17** | **Memory ECC organisation and where B1's tags live, per family.** One question, six sub-choices.<br>*In short:* you are choosing how each memory protects data and where B1's tags sit. Costs run from zero (Kache, reserved LPDDR6X/DDR6 bits) to ~10 % of ZAM capacity (chipkill), plus ~0.5 % of an Efficiency budget for IGZO refresh at idle temperatures (up to ~10 % with weak cells). Recommended set: chipkill + tags on ZAM, TEC-QED on Kache, per-die temperature-binned refresh with a correcting scrub, gate only empty banks in Supersaver, reserved metadata bits on phones/i500, a MAC table for Xeon TDX.<br>**17a. ZAM (X9, X7, Core 500, Core Ultra):** chipkill-class ECC with B1 tags in the ECC bits at 25 % redundancy (AmpereOne SymbolECC precedent, r40: 112 check + 16 tag bits = exact fit). Cost: ~10 % less usable ZAM (2,048 → ~1,843 GB), or ~11 % more raw bits. The alternative is SEC-DED-class at 12.5 % with tags and no chipkill.<br>**17b. Kache (all Kache families):** a line-wide TEC-QED code (31 check bits) + 16 tag bits inside the existing 64 ECC bits, on the SRAM and IGZO tiers alike. Zero area, +1 cycle; needs 8-way column interleave and row sparing (r62-63). The alternative is per-word SECDED plus a 2.8 % widening.<br>**17c. IGZO refresh:** sized per die from the measured retention tail (RAIDR-style profiling). A plain in-array refresh rewrites what it reads, so flips build up; the line code only helps if a correcting scrub clears them. Proposed: cheap in-array refresh plus a correcting scrub. At ~60 °C (100 s median, σ 0.5) that is every ~0.13 s and ~3 s: 12 GB ≈ 50 mW (21-184 mW; 0.02-0.2 pJ/bit in-array, +~0.15 per scrubbed bit) (r63, r82, r86). Correcting on every refresh instead costs ~2× more. The scrubber runs on its own in the Kache controller's always-on slice and is power-gated between bursts; it wakes no other tile (r87). Both periods are temperature-binned from per-tier sensors: ~0.5 s / ~12 s at idle (≤45 °C, 12 GB ≈ 13 mW, ~0.5 % of 594H Efficiency) down to ~20 ms / ~0.5 s above 90 °C (~0.3 W at 2 kW). That needs imec-2021-class cells: ≥~1,000 s at 25 °C, Ea ≤~0.55 eV. A 100 s cell would cost 2-12 W when hot (r88). Open: the real tail and Ea. With σ 0.7 decades the ~60 °C case is 32-240 mW (r86).<br>**17d. IGZO in Supersaver:** gate only empty or clean banks; banks holding tile-tech K4 bulk retention or the R18-3 Druid snapshot keep refreshing, at ~1.1 mW per live GB at idle temperatures (r88; ~4 mW at 60 °C). 12 GB fully live is ~13 mW, ~2.6 % of the 0.5 W floor (up to ~37 % with weak cells), which is why only empty or clean banks gate. Your call: how much stays live.<br>**17e. No-ZAM memories (Atom LPDDR6X; Core i500 DDR6):** JEDEC's LPDDR6 packet is 256 data + **16 metadata** + 16 DBI/link-ECC bits per 32 B, with the metadata kept in a meta region inside each bank (JEDEC LPDDR6 slides, r92). B1's tags need 8 of those 16 bits; the other 8 keep host-side error detection and the poison bit, while LPDDR6's on-die ECC still corrects the array. So on Atom, use the standard metadata bits (free; assumes LPDDR6X keeps the LPDDR6 packet). DDR6's ECC layout is still not public, so for i500: reserve ≥8 host bits per 32 B in the NewGen memory spec, or use a 3.1 % carve-out with a 16 KB tag cache (~0.8 % of a phone day; Pixel 8 MTE precedent). Phones default to ASYNC checking (r72-73, r75).<br>**17f. Xeon TDX integrity:** the 28-29-bit MAC + owner bit doesn't fit beside 17a. Intel's own Cryptographic Integrity keeps the MAC in the ECC bits and accepts "reduced space for ECC codes" and lower reliability; the owner bit sits in ECC metadata, or in a separate table where there is none (Intel SoC Memory Protection doc, r94). Options: put the MAC in a cached table and fold the owner bit into the ECC encoding with Intel's XOR-pattern method, which keeps full correction (US 12,066,888, r94). Only CI guests pay ~1-6 % traffic, and chipkill stays. Or Intel's way: the MAC replaces chipkill-class check bits while CI is on. Or ~31 % redundancy (−14 % usable). Or Logical Integrity only (r76). | `round33/`, `round40/`, `round62/`, `round63/`, `round71/`-`round76/` | 17a chipkill + tags; 17b TEC-QED on all tiers; 17c per-die, temperature-binned refresh + correcting scrub (~0.5 s / ~12 s idle); 17d gate empty/clean banks only; 17e Atom: 8 of LPDDR6's 16 metadata bits; i500: reserve bits (carve-out fallback); 17f MAC table + owner bit in ECC |
| **22** | **Embedded non-volatile memory on 14A-E?** C7 (flop retention) and MF4 (RMA black box, 256 KB) need it in the PSM and other 14A-E tiles. The kept 14A-E roster lists only OTP/eFuse, as proposal space. Routes: eMRAM in the BEOL (Intel 22FFL precedent), or HZO ferroelectric reusing the kept 06E Vault Ferro stack. | `round44/`, `round46/` | eMRAM (production-proven) for MF4's log alone; if one NVM serves both, HZO ferroelectric reusing the kept 06E NV-flop stack, because C7 power-cuts need high endurance (retention-grade MRAM 10^6 ≈ 274 cuts/day over 10 years; r103). 06E tiles already have the kept ferroelectric NV flops; this question covers 14A-E and 04A tiles only |

## Power and thermal
| # | Question | Context | Default assumed |
|---|---|---|---|
| **18** | **Package power: one chain or pick one?** 48 V into the package (A4) + tile-tech's on-package IVR (R4-5) = 94.6 %, ~44 A in, 98.6 °C at 2 kW. R4-5 alone = 94.1 %, ~129 A, 96.8 °C. | `round35/` addendum | one chain |
| 6 | Phone chassis ≤3.3 K/W (Ceraluminesium back)? | `round11/` | yes |
| 9 | Battery reserve so TB-memory SKUs always finish hibernating (X9 2 TB: 83 s, ~0.9 Wh)? | `round18/` (ST3) | yes |
| 14 | On-battery gaming power for 599HF/594H (V1 lists charger only)? If yes, PW5+PH5 become required: an aged phone at 10 %/0 °C browns out at ~12 W (round 54). | `round28/` (heavy phone day fits ~42-67 min) | a stated on-battery gaming profile with a session length |
| **19** | **Panel power per SKU?** V1 gives none. It decides whether the 594H work day and the X9 battery day fit (X9 fits at ≤ ~4 W only). | `round25/`, `round27/` | 1.3 W phone, 3 W 594H, 4 W X9 |
| **20** | **How does the phone D390 sit on the Druid ladder?** The 599HF page says "max ~3W active"; the Druid page says "Min active 3W (single EU)". An observation, not a correction. | `round28/` | the phone D390 runs at the bottom of the Druid ladder |

## Packaging and families
| # | Question | Context | Default assumed |
|---|---|---|---|
| 12 | Atom package as a 3-level stack? | `round15/` | yes |
| 13 | U9 HX: one taller ZAM stack + 4-tier Kache, or a bigger package than 35 × 30 mm? | `round15/` | taller ZAM stack + 4-tier Kache |
| 3 | Xeon-only new tiles (C3, A1) in the product? | `round5/`, `round16/` | yes, Xeon only |
| 2 | DLB in the HWTD for every family, or Xeon only? | `round5/`, tile-tech C1 (task rings) | every family, paired with task rings |
| 4 | A UCIe partner-chiplet port on the photonic base (P4)? | `round18/` | yes, on the approved 14A-E UCIe 1.1 48G |
| 10 | Decoder IP for the 97 Druid-only SKUs (ST1b)? | `round10/`, `round35/` | yes |

## Display, camera, wireless
| # | Question | Context | Default assumed |
|---|---|---|---|
| 11 | XCD-LED link: AV2 over iDP 1.0, or add eDP 2.5 (XB2)? | `round14/` | AV2 over iDP 1.0 |
| **21** | **XCD-LED stream codec: AV2 encoder (XB2) or tile-tech's Puretone-native VDC-6P?** | `round35/` | VDC-6P for pure-tone fidelity; AV2 as a fallback |
| 7 | Night denoise on IPU or LPNPU (CAM5)? | `round8/`, tile-tech I4 | IPU for video (I4 covers stills on HNPU) |
| 8 | Claim "Wi-Fi 8 ready"? (Now tile-tech W1; merged r35.) | `round9/`, tile-tech W1 | yes |

## Note on owners
Questions 8, 10 and 21 now touch tile-tech items. Wherever Francis rules, both research folders should follow the same answer.
