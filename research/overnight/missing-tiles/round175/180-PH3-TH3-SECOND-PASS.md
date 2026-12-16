# Round 175: PH3+TH3 second pass (skin-temperature limit + predictive skin throttle)

> **Update (round 227):** Third pass: 43 °C for ≥10 min contact is grounded in IEC 60601-1 Tables 23/24 (medical, all materials). Proposed: 43 °C design target, 48 °C IEC 62368-1 compliance limit. Rank 24 unchanged (round227/250).

Research only; everything here is proposed. Francis decides. PH3+TH3 is rank 24 (value 1.33, status E/N).

The first audit was r120 (round120/125). It found that Panther Lake STC and Intel DTT already do on-SoC skin control, and reframed PH3+TH3 as the HWTD forecast (seconds-to-limit) exported to AFFINITY and to the OS. It left the IEC 62368-1 TS1 values as A. Numbers were re-checked across r7, r12, r16, r21 and r120.

## V1 check (first)
- r120's grep stands. No V1 page sets a skin, surface or touch-temperature limit. V1 throttles by junction temperature (Tj max 105 °C; phone line "vapor chamber, throttles").
- The Ceraluminesium V1/V2 chassis is fully doped sapphire with Mohs 9 skin (project canon).
- Not a re-proposal.

## A/S numbers still open
| # | Number | Label after r120 | Status |
|---|---|---|---|
| 1 | Lumped phone RC (150 g, 4 K/W, τ 9 min) | A | Kept |
| 2 | **TS1 touch limits ~43 °C long contact / ~48 °C** | A (table not loaded) | **Weakest: checked this round** |
| 3 | Predictive ramp costs 2-4 % burst energy | A | Kept |

## Weakest number: the TS1 limits
- UL's IEC 62368-1 touch-temperature brief (2010, abridged from the first-edition table, Japanese/English, downloaded) gives these TS1 maxima:

| Contact time | Metal | Plastic/rubber |
|---|---|---|
| > 1 min | **48 °C** | **48 °C** |
| 10 s-1 min | 51 °C | 60 °C |
| 1-10 s | 60 °C | 77 °C |
| < 1 s | 70 °C | 94 °C |

- TS2 is TS1 + 10 K. The limits are based on ISO 13732-1.
- **#2 is half grounded:**
  - **48 °C for > 1 min is G.** It does not depend on material.
  - The stricter ~43 °C for very long contact (hours, e.g. a laptop on the lap or a phone held for a long session) is **still A**. It is not in the abridged first-edition table, and the later-edition table was not loaded.
- r120's sweep already covers both (45 °C base, 43 °C strict). No number changes.

## New point: which material column applies to Ceraluminesium?
- Doped sapphire conducts heat far better than plastic (~25-35 W/m·K vs ~0.2, A from handbook memory). On short contact it draws heat from skin like a metal.
- So **the metal column applies** for 10 s-1 min contact (51 °C, not plastic's 60 °C).
- **Proposed rule:** the PH3+TH3 forecast uses the metal-class limits for the Ceraluminesium shell. A plastic-skinned design could let short-contact surfaces such as keys and buttons run ~9-17 K hotter. Ceraluminesium cannot.
- **Trade-off up front:** this is the price of the all-sapphire skin. The same conductivity spreads heat better, which lowers peak spots, but grip-contact limits are stricter. Both effects belong in the OEM RC model.

## Verdict
- Value stays 1.33 and rank 24.
- The 48 °C > 1 min limit is now G. 43 °C long-contact stays A.
- New rule: metal-class limits for the Ceraluminesium shell.
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- UL tech brief, "IEC 62368-1 touch temperature" (2010): https://japan.ul.com/wp-content/uploads/sites/27/2014/06/1_techbrief_touchtemp.pdf (downloaded, pdftotext; TS1 table abridged from the 1st-edition table; TS2 = TS1 + 10 K; ISO 13732-1 basis).
- IEC 62368-1:2018 sample (iTeh): https://cdn.standards.iteh.ai/samples/23618/ab1334250adf48c1b76f0f2ab423a967/IEC-62368-1-2018.pdf (downloaded; table of contents only, no table values).
- Panther Lake STC and Android Thermal HAL (via r120).
