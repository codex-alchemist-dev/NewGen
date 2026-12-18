# Killer S1 tile V2: round 5 (making Wi-Fi 7 itself hit p99 ≤1.0 ms with 8 contenders)

Status: round 5, every item PROPOSED. Nothing here is decided; Francis decides. V1 points are kept: Killer Prioritization, Wi-Fi Multi-Link Operation "for intelligent traffic segregation", "consistent <30ms gaming latency even under network load", HWTD gates and power-cuts everything.
Figure key: SIM = ns-3 result (setup below, reproducible). CALC = derived here (inputs stated). EST = engineering estimate.

Goal from the coordinator: reach the round 3 hop target (p99 ≤1.0 ms) on Wi-Fi 7, without waiting for Wi-Fi 8 preemption, with 8 busy neighbours. Round 4 showed plain Wi-Fi 7 (VO marking, 2 MLO links) at p99 3.10 ms in that case.

---

## 1. Setup (same as round 4 unless stated)

- ns-3.44 (`pip install ns3==3.44.post0`), 802.11be, EHT-MCS 9, 2 spatial streams, 80 MHz links: 5 GHz ch 42 and 6 GHz ch 39 (MLO, STR). For the 3-link case, a 2.4 GHz 20 MHz link (ch 1) is added. One AP, laptop and 8 contenders on a 5 m circle.
- Traffic: game uplink 128 B at 128 Hz marked VO; AP → laptop bulk download offered 1.2 Gb/s (BE); 8 contenders at 400 Mb/s BE uplink each.
- **New in round 5:** every game packet carries a sequence number and send time (ns-3 `SeqTsHeader`), and a small C++ recorder logs the one-way delay of every packet. With duplication the delay of a packet is the first copy to arrive. The first 0.1 s of game packets (13 packets per run) are left out: they pay one-time ARP resolution and Block Ack setup (up to ~28 ms), which is a connection-setup event, not hop latency. Lost packets (no copy arrived) are counted separately.
- 3 runs × 20 s per configuration = 7,680 game packets per row (7,641 after the warm-up cut).
- Script: `round5_ns3_tricks.py` in this folder. Usage: `python round5_ns3_tricks.py <contenders> <links> <seconds> <run> <dup 0|1> <cw std|agg> <dl_ampdu_bytes> <all_ampdu_bytes>`.

How each trick is modelled:
| Trick | In ns-3 |
|---|---|
| **Duplication across MLO links** | The laptop sends each game packet twice, once as TID 6 and once as TID 7 (both are VO). A TID-to-link mapping (802.11be, `EhtConfiguration/TidToLinkMappingUl`) pins TID 6 to the 5 GHz link and TID 7 to the 6 GHz link. The receiver keeps the first copy. |
| **Per-packet link pick on the measured queue** | Plain MLO in ns-3 already sends a frame on whichever link wins channel access first, which is the best a queue-based pick can do at the moment of sending. Duplication is the upper bound of any per-packet pick (it takes the better of both links after the fact). The 3-link case maps TID 7 to two links (6 GHz and 2.4 GHz), so that copy takes whichever link frees up first: duplication plus a per-packet pick. |
| **Short VO backoff (EDCA)** | The AP advertises VO with CWmin 0, CWmax 1, AIFSN 2 instead of the default CWmin 3, CWmax 7, AIFSN 2. Stations take EDCA values from the AP's beacon. Only the laptop sends VO here. |
| **Short downlink A-MPDU** | The AP's BE A-MPDU is capped at 16,383 bytes for the download to the laptop. That is what the laptop gets by advertising a small Maximum A-MPDU Length in its capabilities (or a small Block Ack buffer). |
| **Short A-MPDU everywhere (reference only)** | All contenders are capped at 16,383 bytes too. The Killer cannot set this on other people's devices; it shows the ceiling. |

## 2. Results (SIM, 8 contenders, game traffic VO)

Game uplink one-way delay in ms, merged over 3 runs (7,641 packets per row after the 0.1 s warm-up cut; the short-downlink-A-MPDU row predates the cut, so its p99.9 and max include setup packets).

| Configuration | Killer alone? | p50 | p95 | p99 | p99.9 | max | Lost | Laptop download (Mb/s) |
|---|---|---|---|---|---|---|---|---|
| Baseline: VO, 2 links (round 4 setup) | — | 0.47 | 1.75 | 2.81 | 5.18 | 6.6 | 53 (0.69%) | 145 |
| Duplication, 2 links | Yes | 0.43 | 1.41 | 2.00 | 2.88 | 3.6 | 8 (0.10%) | 140 |
| Duplication, 3 links (5 GHz pinned; second copy picks 6 GHz or 2.4 GHz) | Yes | 0.38 | 1.27 | 1.90 | 2.92 | 4.8 | 13 (0.17%) | 157 |
| Short VO backoff | Needs the AP | 0.27 | 0.73 | **0.87** | 1.66 | 2.0 | 12 (0.16%) | 147 |
| **Duplication + short VO backoff** | Needs the AP | **0.26** | **0.69** | **0.81** | **0.88** | **1.0** | 9 (0.12%) | 143 |
| Short downlink A-MPDU (16 KB) | Yes | 0.41 | 1.67 | 2.96 | 4.77* | 16.4* | 54 (0.70%) | 67 |
| Duplication + short backoff + short downlink A-MPDU | Needs the AP | 0.24 | 0.69 | 0.81 | 0.99 | 1.7 | 0 | 67 |
| Reference: above + 16 KB A-MPDU on every contender | No (AP-enforced for all) | 0.15 | 0.32 | 0.38 | 0.52 | 1.0 | 0 | 95 |

\* includes one-time setup packets.

"Lost" counts game packets for which no copy arrived. Duplication cuts loss about 7× (0.69% → 0.10%).

## 3. Which tricks are grounded, and what they cost

| Trick | Grounded? | Latency effect (SIM, 8 contenders) | Power and other cost |
|---|---|---|---|
| **Duplication across MLO links** | **Yes, Killer alone.** TID-to-link mapping is part of 802.11be; sending two copies is a host/driver choice; the receiver drops the duplicate by sequence number (in the game's own transport, or by a Killer-side filter on the AP side when the AP is a Killer router). | p99 2.81 → 2.00 ms, p99.9 5.18 → 2.88 ms, loss 0.69% → 0.10%. Helps but does not reach 1.0 ms alone: both links see the same 8 contenders. | Extra copy: one ~66 µs EHT PPDU + Ack per tick. At ~0.5 W transmit (EST, 2 chains) that is ~37 µJ per copy, **≈4.7 mW at 128 Hz** (CALC). Airtime 128 × ~126 µs ≈ **1.6% of the second link** (CALC). |
| **Per-packet link pick on the measured queue** | **Yes, Killer alone** (MLO link choice is the sender's). | Plain MLO already sends on the first link to win access, which is what a queue-based pick does at send time. Duplication bounds any pick from above. The 3-link variant (one copy pinned to 5 GHz, the other free to take 6 GHz or 2.4 GHz, whichever frees first): p99 1.90 ms. A third link adds little because the 2.4 GHz link is narrow (20 MHz) and the same contenders use it. | Pick itself: no extra transmit energy. It needs each link's radio listening; while gaming with a download running, both links are already busy. If a link would otherwise sleep, keeping it awake costs ~40–80 mW of receive listening (EST). |
| **Short VO backoff (CWmin 0 / CWmax 1)** | **Only with AP cooperation.** A station must use the EDCA values its AP advertises, so the Killer cannot lower its own backoff alone and stay within the standard. It works when the AP advertises them: a Killer or gaming router, or an AP admin setting. The standard allows CWmin 0 in the advertised set; AIFSN 2 is the minimum for stations. | p99 2.81 → 0.87 ms alone (meets the p99 target; p99.9 1.66 ms). | **0 mW.** Cost is on fairness: every VO user on that AP gets the same short backoff, so two VO users ready at once collide more often. With several VO users, CWmin 1 is safer (EST). |
| **Duplication + short VO backoff** | Yes, with the AP cooperation above. | **p99 0.81 ms, p99.9 0.88 ms, max 1.0 ms. Target met.** Download unchanged (143 vs 145 Mb/s). | ≈4.7 mW for the copy (CALC); backoff free. |
| **Short downlink A-MPDU (16 KB)** | Yes, Killer alone: a station advertises its maximum A-MPDU length and Block Ack buffer size. | **No gain:** p99 2.96 ms. The waiting is behind the contenders' uplink, not the AP's download. | The download falls from 145 to 67 Mb/s, so the radio is on about **2× longer per byte** (CALC from throughput). **Not proposed.** |
| **Short A-MPDU on every device (reference)** | Only an AP can enforce it for others (the AP is the receiver of all uplink and advertises its own A-MPDU and Block Ack limits). | Best tail: **p99 0.38 ms, p99.9 0.52 ms** with duplication + short backoff. | Every user's throughput drops (laptop download 95 Mb/s, contenders lose about half). Only as an opt-in "gaming mode" on a router the user owns. |

**What would have to hold for the 0.81 ms result in a real home:**
- The AP advertises VO with a short backoff (or offers a gaming mode that does). Without that, the Killer alone reaches about 2.00 ms p99 with duplication.
- ns-3 caps BE A-MPDUs at 65,535 bytes (≈0.44 ms at this rate). Real Wi-Fi 7 devices send PPDUs up to 5.484 ms. Each contender transmission the game frame waits behind would be longer in practice, so real tails are worse than this simulation until an AP limits A-MPDU length (the reference row).
- Restricted TWT (defined in 802.11be, the Wi-Fi 7 amendment; see [IEEE 802.11be Wi-Fi 7: Feature Summary and Performance Evaluation](https://arxiv.org/pdf/2309.15951), search result, not re-read in full) lets the AP reserve service periods for latency-sensitive flows and keep other stations quiet during them. ns-3 3.44 does not model it. With an AP that supports it, it attacks the same waiting the backoff trick does, so it is the standard route to the same figure.

**Proposal (PROPOSED):** Killer S1 "Tick Lock": while HWTD sees a game flow, the Killer duplicates the game's VO packets across two MLO links (≈4.7 mW), asks the AP for restricted TWT when it supports it, and uses the AP's short-VO-backoff gaming profile when it offers one. Target: p99 ≤1.0 ms hop with 8 busy neighbours on Wi-Fi 7, as simulated above, without waiting for Wi-Fi 8.
