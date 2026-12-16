# Round 114: PH1-Z assumption audit (sleep refresh with 06E-M ZAM)

Research only; everything here is proposed. Sources: round7 (PH1), round20/31 (PH1-Z a/b). Status **E**: extends tile-tech C18/C29/C65 and the kept elementalist/targets.md 06E-M ZAM cells ("long retention, low refresh power"). The kept decision is not re-proposed; PH1-Z only sets a retention *requirement* on it. Script: `ph1z_check.py` / `.out`.

## In short
- **The numbers are consistent across threads.** The round-14 floorplan ZAM self-refresh figure (0.161 W per 256 GB stack) is 0.629 mW/GB. That gives 322 mW for 512 GB and 1.29 W for 2 TB, exactly round 20's figures.
- **The 10× requirement is less speculative than round 20 said.** It splits into two known mechanisms:
  1. **Temperature-compensated self-refresh.** LPDDR-class devices report temperature in MR4 and scale the refresh interval, with a 4× longer interval in the low-temperature band (A: from memory of the LPDDR4 MR4 table; the Micron datasheet's "Table 32: MR4 Op-Code Bit Definitions" was found but its body didn't load). A laptop asleep in a bag sits ≤45 °C.
  2. **Retention-aware refresh.** RAIDR (ISCA 2012) refreshes "rows containing leaky cells … as frequently as normal, while most rows are refreshed less frequently", for "a 74.6% refresh reduction" (≈3.9×) (G).
  - Together that is ~15× (A, assuming they multiply at low temperature). So **10× is reachable without a better cell**, and 06E-M's longer retention becomes margin.
- **One new requirement, from the IGZO lesson (r86).** Refresh restores whatever the cell holds, flipped bits included. Long intervals expose variable-retention-time (VRT) cells, which is the known weak point of retention-aware refresh. So PH1-Z needs an ECC scrub pass on entry and exit of long sleeps, and weak-row re-profiling in the field. This is the same fix as the Kache IGZO tiers (refresh plus correcting scrub).
- **Re-rank:** confidence goes from 0.6 to 0.7. The 10× now rests on a spec mechanism plus a published technique rather than only an assumed cell property; VRT keeps it below 0.8. Value goes from 1.80 to 2.10 (rank_all.out).

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | 512 GB SR = 322 mW (0.63 mW/GB) | **A, consistent** | Matches floorplan r14's 0.161 W/stack. LPDDR-class figure. |
| 2 | 15 h night costs 4.8 Wh at 1×; 0.48 Wh at 10× | **G (arithmetic)** | ph1z_check.out. |
| 3 | Low-temperature refresh relaxation exists in the spec | **G mechanism / A factor** | LPDDR MR4 temperature-based refresh rate (table found, entries not read). 4× is from memory. |
| 4 | Retention-aware refresh cuts refreshes ~4× | **G** | RAIDR abstract: 74.6 % fewer refreshes, 16.1 % DRAM power reduction (active system). |
| 5 | 06E-M cells retain ≥10× JEDEC | **S → margin** | Now not required on its own; any gain stacks on 3+4. |
| 6 | Refresh keeps data correct at long intervals | **A, new requirement** | VRT cells flip; refresh preserves flips (r86 lesson). Needs ECC scrub on sleep entry/exit plus weak-row re-profiling. |
| 7 | PASR (b) as alternative only | **Unchanged** | Francis's call (never-gate rule). |

## Changes (proposed)
- Round 20 "Must come true: 06E-M retention ≥10× JEDEC (S)" becomes "10× = low-temperature refresh scaling (spec) × retention-aware binning (RAIDR-class); 06E-M retention is margin; requires an ECC scrub on sleep entry/exit".

## Sources
- RAIDR, Liu et al., ISCA 2012 (CMU PDL abstract).
- Micron MT53E1G32D2FW LPDDR4 datasheet (MR4 table titles only).
- Floorplan memory (round 14 ZAM SR 0.161 W/stack), round 86 (IGZO refresh + scrub).

> **Update (round 166):** #3 is grounded. The Micron MR4 table lists 4x/2x refresh at low temperature, and note 1 says "longer (2x, 4x) refresh interval at lower temperatures". There is also a NEW correction. LPDDR4X IDD6 at 25 °C is identical for full and 1/8 array, so sleep SR is floor-dominated, and 10× fewer refreshes gives 1.4-5.3× unless the floor is also cut (06E base-die periphery gating, proposed). Confidence 0.7 → 0.6. See round166/171.
