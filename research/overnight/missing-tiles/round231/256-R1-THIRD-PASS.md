# Round 231: R1 third pass (tail-aware radio batching)

Item: R1, rank 29, value 1.20, conf 0.6. Second pass: round179/185.

## Movable assumption
Whether the radio tail still exists on standalone 5G with RRC_INACTIVE. If SA networks had removed the tail, R1's batching hint would be worth little.

## Fresh source (G)
Ericsson + Telia trial on Telia's commercial 5G SA network (Ericsson SA nodes, Snapdragon X60), reported by telecoms.com, 15 Jul 2021. Moving to RRC_INACTIVE cut access latency up to 3x. Because resume is faster, operators can set a SHORTER inactivity timer, worth "up to 30%" modem battery saving. No whole-phone figure. Not a late-2026 source: the search returned no newer public SA tail-power measurement.

## What it changes
- The tail does not vanish on SA. RRC_INACTIVE makes it shorter and cheaper, and its length is an operator timer setting.
- That supports the r179 rule as written: the batching window follows the modem-reported release/inactivity time, not a fixed LTE timer. On SA networks with short timers R1 relaxes.
- Impact on SA is lower than the NSA case; on NSA/LTE fallback it is higher. Net unchanged.
- No re-rank: impact 1.5, conf 0.6 stay.

## Still open
A measured mW tail figure for a 2026 SA network (the Huang 2012 LTE numbers remain the weakest input).
