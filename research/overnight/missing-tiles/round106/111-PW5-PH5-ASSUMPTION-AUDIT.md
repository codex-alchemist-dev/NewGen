# Round 106: PW5 + PH5 assumption audit (impedance fuel gauge + brownout current limit)

This is research only; everything here is proposed. The items come from round 7 (PH5) and round 11 (PW5), with follow-ups in round 54 (owners, V1 check) and round 55 (profile sweep). The script is `pmax_sweep.py` and its output is in `.out`.

## In short
- **The pairing is grounded.** Apple's iPhone performance management is exactly this pairing in shipping form:
  - impedance, temperature and charge state go in;
  - performance peaks are managed "to prevent the device from unexpectedly shutting down".
- **Intel also has a reactive brownout limit.** Its Core Series 3 datasheet has a section titled "Vsys_crit based Reactive PL4 with PL4 Boost". PH5 extends that into the µs-class HWTD.
- **One round-11 number was too high.** The laptop limit of "~400 W at 10 % and 0 °C" assumed 15 mΩ per cell including pack parts. With realistic cell resistance plus 10-30 mΩ of pack parts and a ~10 A pack protection cap, it is **~55-120 W**. No verdict changes: V1 runs the X9 on battery only at Supersaver 0.5 W and Efficiency 5.7 W, while 55 W and 176 W are ADAPTER profiles and V8 is off on battery.
- **The phone case is wider than round 54 said.** A higher-resistance pack (Battery University: phone pack "ca. 130 mΩ") at 0 °C gives ~7.2 W. That is already at round 54's 7.3 W radio + flash peak with a new battery, not only an aged one at −20 °C.
- **Verdict:** this strengthens PH5 on phones. Impact 3.0 and confidence 0.9 are kept. No re-rank, because the value still turns on question 14 (on-battery gaming profile) and on the pack Francis picks.

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | Impedance-tracking fuel gauge is standard | **G** | TI Impedance Track gauge family (bq27/bq34/bq40). Apple measures impedance in iOS. |
| 2 | Gauge R drives a peak-power limit | **G** | Apple support HT208387: "A battery with a high impedance might not be able to provide sufficient power"; "iOS dynamically manages performance peaks to prevent the device from unexpectedly shutting down"; impedance "will temporarily increase at a low state of charge and in a cold temperature environment". |
| 3 | A fast hardware current-limit loop | **G-pattern / S for µs in the HWTD** | Intel Core Series 3 datasheet section "Vsys_crit based Reactive PL4 with PL4 Boost" (title only; the body did not load). Putting it in the µs-class HWTD is the NewGen extension. |
| 4 | I_max = (V_ocv − V_min)/R; P = V_min·I_max | **G (circuit)** | Thevenin limit at the cutoff voltage. It ignores the RC transient, which helps on ms bursts, so it is conservative. |
| 5 | Phone R = 0.08 Ω at 10 %, 0 °C | **A, low end** | Battery University: phone cell 50 mΩ, pack "ca. 130 mΩ" (older cells). Sweep: 0.08-0.21 Ω, giving 18.8-7.2 W. |
| 6 | Laptop R = 0.06 Ω at 10 %, 0 °C | **A, too low (fixed)** | batterydesign: non-cell parts add "10mΩ to 30mΩ". 4S of 25-40 mΩ cells ×1.6-2.5 cold gives 0.18-0.43 Ω, so 56-133 W, ≤120 W with a ~10 A pack cap (A). |
| 7 | Ageing ×1.6, −20 °C ×3.5 (r54) | **A** | Apple and Battery University confirm the direction, but no magnitudes were found. Kept. |
| 8 | Learned SoH model on GNA, mW | **A** | Same class as V1 LP Island always-on inference. Small. |
| 9 | Adaptive 80 % charge hold | **G** | Shipping in phones and laptops (optimised charging). |
| 10 | PH5 never touches V8 or caps below the 0.5/0.05 W floors | **V1 rule** | Re-read SKU/X9-599HKX: V8 "auto-disabled the instant the system goes on battery"; Supersaver 0.5 W and Efficiency 5.7 W are the only BATTERY profiles. |

## Changes (proposed)
- Round 11 laptop figure: "~400 W" becomes "~55-120 W (pack-limited)". This has no effect under V1's battery profiles.
- Round 54 phone table: add a note that a ~0.2 Ω pack at 0 °C reaches the 7.3 W peak even when new.
- PW5+PH5 stays an extension of the shipping patterns (Apple performance management, Intel reactive PL4) into the HWTD and the PSM/LP Island.

## Sources
- Apple support, "iPhone battery and performance" (HT208387).
- Battery University, "Rising internal resistance".
- batterydesign.net, "Pack Internal Resistance".
- Intel Core Processor (Series 3) datasheet vol. 1, "Vsys_crit based Reactive PL4 with PL4 Boost" (edc.intel.com; title only).
- TI Impedance Track gauges (search results; product family only).
