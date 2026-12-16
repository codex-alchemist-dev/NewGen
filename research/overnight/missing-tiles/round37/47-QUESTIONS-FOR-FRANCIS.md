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
| **17** | **Chipkill-class ZAM ECC?** Possible *with* B1 tags in the ECC bits (AmpereOne SymbolECC precedent, round 40) at ~25 % redundancy: ~10 % less usable ZAM (2,048 → ~1,843 GB) or ~11 % more raw bits. Otherwise SEC-DED-class at 12.5 % with no chipkill.  Sub-point (rounds 61-62): Kache also holds the tags. One proposal is a line-wide TEC-QED repack on the SRAM tier at zero area; round 63's retention model then showed TEC-QED is also the stronger code on the IGZO tiers (with 8-way interleave and row sparing), so the proposal is all tiers at zero area. tREF is sized per die from the measured tail (~0.2 s default; 1-4 s on good bins); refresh for the 12 GB is 5-53 mW, and in Supersaver only empty or clean IGZO banks are gated. Banks holding tile-tech K4 bulk retention or the R18-3 Druid snapshot keep refreshing, at ~2.2 mW per live GB. Your call: how much IGZO stays live in Supersaver. Atom sub-point (round 72): Atom has no ZAM, so B1's tags need either ≥8 host-usable bits of LPDDR6's 32 metadata bits per 32 B access (the split is not public) or a 3.1 % LPDDR6X carve-out with a 16 KB tag cache, costing ~0.8 % of the phone pack per day (round 73). Core i500 has the same question on DDR6, whose ECC layout is not public either (round 75). Xeon sub-point (round 76): TDX's cryptographic integrity (a 28-bit MAC plus a TD-owner bit) doesn't fit beside chipkill and tags in 25 %. Recommended: the MAC in a cached table and the owner bit folded into the ECC encoding; the alternative is ~31 % redundancy at −14 % usable ZAM. Open: the real tail width (if σ is 0.7 decades with a 100 s median, tREF is ~15 ms and refresh 75-750 mW). | `round33/`, `round40/`, `round62/`, `round63/`, `round72/`, `round75/`, `round76/` | chipkill + tags, keeping 2 TB usable with more raw bits (Francis's call on cost) |
| **22** | **Embedded non-volatile memory on 14A-E?** C7 (flop retention) and MF4 (RMA black box, 256 KB) need it in the PSM and other 14A-E tiles. The kept 14A-E roster lists only OTP/eFuse, as proposal space. Routes: eMRAM in the BEOL (Intel 22FFL precedent), or HZO ferroelectric reusing the kept 06E Vault Ferro stack. | `round44/`, `round46/` | eMRAM (production-proven); HZO if Francis prefers in-house ferroelectrics |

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
