# Round 166: PH1-Z second pass (sleep refresh with 06E-M ZAM)

> **Update (round 223):** Third pass: LPDDR6 splits and lowers VDD2 (plus DVFSL, partial self refresh), i.e. JEDEC attacks the SR floor too. Proposed: separate ZAM periphery sleep rail on the 06E base die, stacks never gated. F still A. Rank 20 unchanged (round223/245).

Research only; everything here is proposed. Francis decides. PH1-Z was rank 16 (value 2.10, confidence 0.7, status E). It extends tile-tech C18/C29/C65 and the kept 06E-M ZAM cells. It was first audited in r114 (round114/119), which split the 10× into two parts: low-temperature refresh scaling and RAIDR-class binning. I re-checked its numbers across r7, r14 (floorplan 0.161 W/stack), r20, r31, r86 and r114.

## V1 and kept-decision check (first)
- I re-grepped Intel/Eventide/** with style and script stripped, for self-refresh, retention, refresh interval and Deep Sleep. The only hits were Darkmont CPU "deep sleep". **V1 states no memory sleep power or retention mechanism.** It is not a re-proposal.
- Kept elementalist/targets.md (read-only `git show origin/v2-docs`):
  - ZAM cells are on **Intel 06E-M** ("DRAM derivative of low-leakage 06E: long retention, low refresh power").
  - **Periphery and controller sit on an Intel 06E base die** bonded under the arrays.
  - **"Stacks are never gated (Francis): DVFS keeps the full capacity."** PASR stays an option only, and it is Francis's call.

## A/S numbers still open
| # | Number | Label after r114 | Status |
|---|---|---|---|
| 1 | SR 0.63 mW/GB → 322 mW / 512 GB | A, consistent | Kept as the 1× baseline |
| 3 | **Low-temperature refresh relaxation "4×" (from memory)** | G mechanism / A factor | **Weakest: checked this round** |
| 4 | RAIDR ~3.9× fewer refreshes | G | Kept |
| 6 | VRT → ECC scrub on sleep entry/exit | A (requirement) | Kept |
| new | **SR power ∝ refresh rate** (implicit in 322 → 32 mW) | A, never stated | **Found and checked this round** |

## Check 1: the 4× low-temperature factor is now grounded
- Micron LPDDR4/4X datasheet (200b automotive, Rev. F 12/2020), Table 32, MR4 OP[2:0]:
  - "001b: 4x refresh, 010b: 2x, 011b: 1x refresh (default), 100b: 0.5x, 101b/110b: 0.25x".
  - Note 1: "011b corresponds to a device temperature of 85 °C. Other values require either a longer (2x, 4x) refresh interval at lower temperatures or a shorter (0.5x, 0.25x) refresh interval at higher temperatures."
- **#3 becomes G.** The spec allows a 4× longer interval at low temperature. The temperature bands are vendor-defined (note 3), so the exact band edge stays A.

## Check 2: does SR power fall 10× when refreshes fall 10×? No, not by itself
- The same datasheet's LPDDR4X IDD6 table (Table 10) reports self-refresh current by array fraction:

| Condition | Full array | 1/8 array |
|---|---|---|
| 25 °C (typical) | VDD1 0.40 mA, VDD2 0.90 mA | Identical |
| 95 °C (max) | VDD2 28 mA | VDD2 10 mA |

- At room temperature, **refreshing 1/8 of the array costs the same as the full array**. Self-refresh at sleep temperatures is dominated by a **non-refresh floor**: periphery, bias, oscillator and leakage. Refresh is ~67 % of SR power only when hot.
- Micron's 25 °C typical is ~1.7 mW per 4 GB, or **0.43 mW/GB**. r14's 0.63 mW/GB baseline is in the same range, so most of it is probably floor too (A).
- **Sensitivity (round166 calc).** With a floor fraction F, cutting refreshes 10× scales SR power by F + (1−F)/10:

| Floor F | Power after 10× fewer refreshes | Saving |
|---|---|---|
| 10 % | 61 mW | 5.3× |
| 30 % | 119 mW | 2.7× |
| 50 % | 177 mW | 1.8× |
| 70 % | 235 mW | 1.4× |

- **The headline "322 → 32 mW" needs F ≲ 1 %.** That is a correction: the 10× claim holds for *refresh energy*, not for total SR power.

## What would have to come true (proposed)
- **Cut the floor as well as the refreshes.** The kept design already points there: periphery on the **low-leakage 06E base die**. PH1-Z therefore adds a second requirement:
  - the ZAM sleep floor must be ≤~5 % of today's SR figure (≤~0.03 mW/GB);
  - the levers are power-gating every non-refresh periphery block during sleep and a slow, low-bias refresh oscillator;
  - this is an extension of LPDDR5-class deep-sleep self-refresh ideas (A: from memory, not checked this round).
- With F ≈ 5 %, the 10× refresh cut gives ~6.9× (322 → ~47 mW). Reaching 32 mW also needs 06E-M's longer retention (r114 margin) to stretch the interval further.
- Trade-off up front: periphery gating lengthens sleep exit (wake-up) time. Connected Standby resume targets (PH1) must allow the floor-gated state's exit latency, which is not yet sized (A).

## Re-rank (documented)
- **Confidence 0.7 → 0.6.** The headline power figure was implicitly built on SR ∝ refresh rate. Grounded LPDDR4X data show a floor-dominated SR at room temperature. The 10× now also needs a floor cut that no shipping part demonstrates at that depth.
- Impact is kept at 3.0, because the target is still worth it.
- Value 2.10 → **1.80**. This is outside the top 10, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- Micron 200b automotive LPDDR4/LPDDR4X datasheet, Rev. F 12/2020 (MT53E1G32D2FW listing): https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7180/MT53E1G32D2FW.pdf (downloaded, pdftotext; Table 32 MR4 OP[2:0] + note 1; Table 10 LPDDR4X IDD6 by array fraction and temperature).
- RAIDR (via r114). Kept elementalist/targets.md (read-only).
