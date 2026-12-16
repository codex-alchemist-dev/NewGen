# Round 58: AUD1's echo cancellation in the day budgets

Research only, not V2. Everything is **proposed**; Francis decides. Script: `aec_day.py` / `.out` ((A) = assumption).

## The baseline matters
Calls need echo cancellation either way, so the fair baseline is V1 running AEC in software on the CPU (A). Round 57's hardware AEC is therefore a **saving against the CPU, not a pure added cost**:
- Hardware AEC at ~2 pJ/MAC costs 2.4 mW on the 594H.
- CPU AEC at an effective ~25-50 pJ/MAC (A) costs ~30-60 mW.

## Result
| Day | Call hours | Hardware AEC | CPU AEC | Net saving | Share of the day |
|---|---|---|---|---|---|
| Phone typical (round 19) | 0 | 0.4 mW | 5-9 mW | 0 (no call hours) | 0 % |
| 594H work day (round 20) | 1.5 | 2.4 mW | 30-60 mW | 0.04-0.09 Wh | 0.07-0.14 % |
| X9 battery day (round 21) | 1.0 | 3.6 mW | 45-90 mW | 0.04-0.09 Wh | 0.04-0.09 % |

## Reading it
- **AEC moves no day total by more than ~0.14 %.** Its case is call quality, plus keeping the call-audio path off the CPU. It isn't battery.
- **AUD1's earlier savings stand.** The 594H's −0.105 Wh from beamforming on GNA (round 20) gains another 0.04-0.09 Wh, so AUD1 totals ~−0.15 to −0.19 Wh on the work day. The phone's −0.028 Wh (round 19) is unchanged, because the typical day has no calls.
- **The morning-set active power** (round 45, ~1.45 W at 176 W) gains 2.4-3.6 mW during calls only, about +0.2 %, which is inside the rounding.

## Net effect
No status changes and no change to the brief. AUD1's value case adds call-quality AEC at negligible energy.
