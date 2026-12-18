# Killer S1 V2, round 7: the Killer with router-side features, measured (ns-3)

> **REJECTED (Francis, Dec 18 2026): every proposal, default and conclusion in this file is rejected for now. Decisions Francis made himself still stand: name Killer S1, Wi-Fi 8 (S1), 6G-ready front end (S5), Doherty + DPD (T1), array-gain uplink (T2), and his Dec 18 dual-tile direction. Material only. See [V1-AUDIT.md](V1-AUDIT.md).**


Status: PROPOSED results for the per-tile V2 thread, Dec 18 2026. Ask from the coordinator after round 6: simulate Lane Sense instead of calculating it, and simulate the router-side features (Wi-Fi 8 preemption, restricted TWT, NPCA) paired with a Killer client, so the report shows measured p99 for the full system.

## Setup
Same world as round 6: ns-3.44 (`pip install ns3==3.44.post0`), 802.11be, EHT-MCS 9, 2 spatial streams, 80 MHz links (5 GHz ch 42, 6 GHz ch 39; rows D add 5 GHz ch 155 and 2.4 GHz ch 1), RTS/CTS above 4,692 bytes, 8 neighbours at 400 Mb/s BE uplink each, the router sending a 1.2 Gb/s BE download to the laptop, game uplink 128 B at 128 Hz marked VO, **neighbours and router free to send full 5.48 ms PPDUs**. The game frame is duplicated on every link (round 6 row B/D behaviour). 3 seeds × 10 s per row, 0.1 s warm-up cut.

Script: `sim7/round7_full_system.py` (key=value arguments). Merge: `sim7/summarise7.py`. Per-seed outputs: `sim7/out/`.

### Lane Sense, simulated (K2)
Every 10 µs while a game frame waits, the Killer asks each link's channel-access engine when it will win the medium (ns-3 `ChannelAccessManager::GetBackoffEndFor`: the end of the PPDU it is decoding, the NAV set by RTS/CTS, then its own AIFS and backoff count). When the earliest predicted access on any link is ≤30 µs away, it latches the newest input into the frame. If another station takes the medium first, the next poll latches again. Under NPCA, the Killer also latches when it completes a channel switch it scheduled itself. Input age at the router = arrival − latest latch before the attempt that got through. Inputs are read directly at the latch (the IO-tile input path); a polled 8 kHz device would add up to 0.125 ms.

### Router-side features, emulated
ns-3.44 has none of the three built in, so each is built from stock MAC controls. These are emulations of the published mechanisms, not the standard's frame exchanges.

| Feature | Standard | How it is emulated |
|---|---|---|
| TXOP preemption | Wi-Fi 8 (802.11bn) proposal: preemption opportunities after each PPDU inside a TXOP; higher access classes contend first ([IEEE 802.11-25/0988r1](https://mentor.ieee.org/802.11/dcn/25/11-25-0988-01-00bn-dynamic-channel-access-mechanism-for-txop-preemption.pdf)) | Neighbours and router end every BE PPDU at a preemption point (A-MPDU capped to 0.5 or 1 ms of air time). The Killer's VO frame takes the first sub-window: AIFSN 1, CW 0–1 |
| Restricted TWT | Wi-Fi 7 (802.11be): stations that are not members of an R-TWT service period end their TXOPs before it starts | One 0.3 ms service period at every game tick (128 Hz). Every 20 µs the neighbours and router size their next PPDU to end ≥0.3 ms before the next period, and hold BE traffic inside it. The game tick is aligned to the period start. A checker counts any neighbour PPDU over 0.1 ms that overlaps a period: **0 in every seed** |
| NPCA | Wi-Fi 8 (802.11bn): while an overlapping network holds the primary channel, switch to a pre-agreed non-primary channel for the rest of its PPDU; 50 µs switch delay in published 802.11bn simulations ([arXiv 2607.19931](https://arxiv.org/pdf/2607.19931)) | Neighbours become a separate network (own router, 1 m from ours) on our primary 80 MHz channels. Our network also owns the adjacent 80 MHz on each band (5 GHz ch 58, 6 GHz ch 55). When an overlapping PPDU ≥0.25 ms starts, the Killer may use the matching NPCA channel 90 µs later (40 µs preamble decode + 50 µs switch) until 60 µs before that PPDU ends. Our router's download stays on the primary channels |

## Results (SIM)

| Row | Setup | Who acts | Hop p50 / p99 / p99.9 (ms) | Hop p99 | Lane Sense input age p50 / p99 / p99.9 (ms) | Input age p99 | Freshest-Slot p99 | Neighbour Mb/s | Lost |
|---|---|---|---|---|---|---|---|---|---|
| B | Killer alone, 2 links | Killer | 2.68 / 13.62 / 21.70 | **13.62** | 0.08 / 0.21 / 0.35 | **0.21** | 0.57 | 1128 | 0 of 3804 |
| D | Killer alone, 4 links | Killer | 1.43 / 7.68 / 10.27 | **7.68** | 0.08 / 0.09 / 0.21 | **0.09** | 0.57 | 1859 | 0 of 3804 |
| P1 | + Wi-Fi 8 preemption point every 1 ms | Killer + Wi-Fi 8 AP and neighbours | 0.46 / 1.41 / 1.48 | **1.41** | 0.08 / 0.08 / 0.08 | **0.08** | 0.56 | 922 | 0 of 3804 |
| P05 | + Wi-Fi 8 preemption point every 0.5 ms | Killer + Wi-Fi 8 AP and neighbours | 0.31 / 0.86 / 0.90 | **0.86** | 0.08 / 0.08 / 0.08 | **0.08** | 0.56 | 774 | 0 of 3804 |
| R | + restricted TWT, 0.3 ms slot per game tick | Killer + Wi-Fi 7 AP and neighbours | 0.07 / 0.08 / 0.08 | **0.08** | 0.07 / 0.08 / 0.08 | **0.08** | 0.08 | 967 | 0 of 3804 |
| O | Neighbours on another network, no NPCA | Killer | 2.52 / 11.77 / 19.52 | **11.77** | 0.08 / 0.21 / 0.34 | **0.21** | 0.57 | 1150 | 0 of 3804 |
| N | Neighbours on another network + NPCA | Killer + Wi-Fi 8 AP | 0.08 / 5.29 / 9.02 | **5.29** | 0.07 / 0.08 / 0.21 | **0.08** | 0.55 | 1168 | 0 of 3804 |
| OP | Neighbours on another network + preemption 0.5 ms | Killer + Wi-Fi 8 AP and neighbours | 0.32 / 0.85 / 0.96 | **0.85** | 0.08 / 0.08 / 0.08 | **0.08** | 0.56 | 830 | 0 of 3804 |
| NP | Neighbours on another network + NPCA + preemption 0.5 ms | Killer + Wi-Fi 8 AP and neighbours | 0.08 / 0.74 / 0.89 | **0.74** | 0.07 / 0.08 / 0.08 | **0.08** | 0.54 | 814 | 0 of 3804 |

Percentiles are over all game packets of the 3 seeds merged. "Neighbour Mb/s" is the neighbours' delivered uplink, mean of the seeds.

## What the results say
1. **The new script reproduces round 6.** Rows B and D give the same hop p99 as round 6 rows B and D (13.62 and 7.68 ms, same seeds), so every difference below comes from the feature under test.
2. **Lane Sense, now simulated, beats the calculation on 4 links and misses it slightly on 2.** Client only, input age at the router p99 is **0.21 ms on 2 links** and **0.09 ms on 4 links** (rows B, D), against 0.57 ms for Freshest-Slot's 0.5 ms grid and the ≈0.1 ms calculated in round 6. The 2-link tail is the race Lane Sense cannot see: another station wins the medium after the latch, and the frame latches again one PPDU later (p99.9 0.35 ms). With any of the router features the race disappears and input age is **0.07–0.08 ms p99** in every row.
3. **Wi-Fi 8 preemption crosses the wall if preemption points are 0.5 ms apart.** Points every 1 ms give a hop p99 of 1.41 ms; every 0.5 ms gives **0.86 ms**. The cost is the neighbours' throughput: 1,128 → 922 Mb/s (−18%) at 1 ms and → 774 Mb/s (−31%) at 0.5 ms, because every long transmission is cut into short ones that each pay RTS/CTS, preamble and Block Ack.
4. **Restricted TWT is the strongest single lever: hop p99 0.08 ms** with zero service-period overruns, at −14% neighbour throughput (1,128 → 967 Mb/s). It depends on the service period sitting on the game's tick: the Killer requests the period at the tick phase it measures from the game's packets. A period at a random phase would add up to one tick (7.8 ms) of wait.
5. **NPCA alone fixes the median, not the tail.** Against a neighbouring network, NPCA moves the hop p50 from 2.52 to 0.08 ms and the p99 from 11.77 to **5.29 ms**. The tail left is our own router's 5.48 ms downlink to the laptop: NPCA only escapes other networks. Adding preemption on top gives **0.74 ms**, the best Wi-Fi 8 row (preemption alone: 0.85 ms). The Killer switched channel about 3,300 times per 10 s seed.
6. **No game packet was lost in any row** (0 of 3,804 in each).

## Not modelled
The 802.11bn frame exchanges themselves (preemption signalling, NPCA initial control frame, R-TWT setup), multi-AP coordination, neighbours that ignore the features (any non-Wi-Fi 8 neighbour still sends 5.48 ms PPDUs and brings back the round 6 wall), several gamers sharing one service period, and the laptop's own download throughput.
