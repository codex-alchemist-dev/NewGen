# Round 179: R1 second pass (tail-aware radio traffic batching)

> **Update (round 231):** Third pass: the Ericsson/Telia SA trial (2021) shows RRC_INACTIVE shortens the tail (3x faster access, shorter timer, up to 30% modem battery), so the tail is operator-set, not gone. The adaptive-window rule stands; no re-rank. See round231/256-R1-THIRD-PASS.md.

Item: R1, tail-aware radio batching via HWTD/LP Island (standby about -3 mW of 18.9). Rank 29, value 1.20, conf 0.6 (cut from 0.7 in r118).

## V1 re-check
Grepped Intel/Eventide/**/*.html (style and script stripped) for RRC, DRX, tail energy, radio tail and modem sleep. Zero hits. r118 stands: the Thread Director's "Network Channel Flow Analysis" classifies and routes flows. It does not time-batch them, so R1 is an extension of that, not a re-proposal.

## New evidence (G)
- Xu et al., "Understanding Operational 5G: A First Measurement Study on Its Coverage, Performance and Energy Consumption" (SIGCOMM 2020; Princeton COS563 copy). On 5G NSA the radio takes about 20 s to drop back to RRC_IDLE vs about 10 s on 4G, because the NR leg releases through the LTE state machine. Short burst web loads cost about 1.67x the energy of 4G.
- The paper's power-in-mW table did not survive pdftotext. Absolute tail mW is still taken from r118's Huang MobiSys 2012 LTE numbers (not re-fetched). That remains the weakest assumption.

## What it changes
- A longer tail makes each un-batched wake costlier, so R1's batching hint is worth more on 5G NSA than the LTE-based r26 estimate assumed. Direction: upward for impact.
- But the 2020 numbers are early NSA networks. Standalone 5G and later carrier inactivity timers (RRC_INACTIVE) shorten the tail. The size of the effect on a 2027+ network is unknown (A).
- Net: no re-rank. Impact stays 1.5 and conf stays 0.6. The new source confirms the mechanism but doesn't pin a mW figure for current networks.

## Rule (proposed)
The HWTD batching window adapts to the measured RRC release time (modem reports it), not a fixed LTE timer. On a long-tail network it holds background sends for one wake. On SA/RRC_INACTIVE it relaxes.

## Open
Fetch a current 5G SA / RRC_INACTIVE tail-power measurement to replace the Huang 2012 LTE figure.
