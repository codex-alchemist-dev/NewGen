# Round 212: XB6 third pass (Killer S1 <-> Klangkerne Wi-Fi direct audio + head pose)

Rank 8. Research only, proposed; Francis decides.

## The assumption that could move
r151 #2: a ≤~1 ms service period on a dedicated P2P link (S/A). It is what carries the sub-2 ms canon target; shipping Wi-Fi audio (vivo) targets 42 ms.

## New evidence
- Samsung Research on IEEE 802.11bn (Wi-Fi 8, "Ultra High Reliability"): latency features are P-EDCA (fewer long waits for high-priority flows), Low-Latency Indication, NPCA (use another 20 MHz channel when the primary is busy), DSO, and P2P features TXSPG and Co-CR for "more stable P2P latency". The PAR goal is 25 % lower 95th-percentile latency. Timeline: draft 1.0 Jul 2025, WFA certification Dec 2027, publication Mar 2028.
- So the standard is moving toward bounded P2P latency, but its stated goal is a tail cut, not ms-class guarantees. Nothing in 802.11bn by itself gives sub-2 ms.

## Verdict
- #2 stays S. The sub-2 ms path remains r107's: a dedicated P2P link with short service periods plus XB6's OS bypass. Wi-Fi 8 P2P features (TXSPG/Co-CR, NPCA) make the "dedicated link" part more realistic in Killer S1's timeframe; the canon target is still the speculative part.
- Confidence kept at 0.85. Rank 8 holds; top 10 unchanged.
