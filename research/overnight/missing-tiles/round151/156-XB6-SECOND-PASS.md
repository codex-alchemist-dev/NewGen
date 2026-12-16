# Round 151: second pass on XB6 (Killer S1 <-> Klangkerne Wi-Fi 7 direct audio + head pose)

> **Update (round 212):** Third pass: 802.11bn (Wi-Fi 8) adds P2P TXSPG/Co-CR, LLI, NPCA; goal is -25 % p95 latency, certification Dec 2027. Helps the dedicated link; sub-2 ms stays S. Rank 8 unchanged (round212/229).

Research only. Proposed; Francis decides. Not V2.

## Why XB6
XB6 is the next-weakest non-merged item in the value top 10: confidence 0.85, rank 8. Its first audit was r107 (round107/112). Its numbers were re-checked across r14, r19, r22, r27, r32 and r107.

## A/S numbers XB6 depends on
1. Sub-2 ms latency at 96/24. **NewGen canon** (wH105 page), so it is not questioned.
2. A ≤~1 ms R-TWT service period on a dedicated P2P link (S/A, r107, from arXiv 2402.15900's <3 ms at 4 ms).
3. A hardware queue from Klangkerne to Killer S1 that bypasses the OS (S, design).
4. Phone saving ~0.5 Wh/day, -2.7 % (S, r19). It comes from keeping the LP cores gated while the audio path runs. It is not a radio saving, and it is zero with Bluetooth headphones.

## Fresh evidence (web, this round)
- **A second vendor ships the link.** vivo TWS 5 Pro (SoundGuys, 1 Jul 2026) uses a proprietary Wi-Fi Direct-style link at **4.6 Mb/s for 96 kHz/24-bit lossless**. That is exactly r107's arithmetic (96,000 x 24 x 2 = 4.608 Mb/s). It works with vivo X-series phones, in China only. (G)
- Qualcomm XPAN (Android Authority, 7 May 2026): no new shipping product since the Xiaomi Buds 5 Pro Wi-Fi Edition. Qualcomm claims lossless 24/96 over Wi-Fi uses "about the same power as lossy 96kHz audio over Bluetooth". It publishes no latency figure. (G for the claim, A for the number)
- **Latency in shipping Wi-Fi audio is far from 2 ms.** vivo's low-latency mode targets **42 ms**. No shipping product publishes anything near sub-2 ms. Sub-2 ms stays S (the canon target). The path is still r107's: a dedicated P2P link with ≤1 ms service periods plus XB6's OS bypass. Shipping earbuds use neither.
- **Sink-side power caution:** vivo's buds drop from 11 h (Bluetooth AAC) to 5 h on Wi-Fi. The wH105 page gives 62/48/38 h, and does not split by link. That number belongs to the wH105 page, not to Eventide. It is noted for whoever owns that page and not questioned here (canon). Qualcomm's parity claim is the opposing data point.

## Verdict
- The link format is now grounded by two vendors (XPAN, vivo). Latency remains the speculative part, as r107 said. The Eventide-side saving (#4) does not depend on the earbud's radio power.
- **Confidence kept at 0.85.** The extra grounding of the link is offset by the fact that shipping latency is ~20x the canon target. Value 2.55, rank 8. The top 10 is unchanged.
- No change to MORNING-BRIEF.md or HANDOFF.md.
