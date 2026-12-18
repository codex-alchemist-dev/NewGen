# Killer S1 V2, round 6: real 5.48 ms PPDUs and client-only levers (ns-3)

> **REJECTED (Francis, Dec 18 2026): every proposal, default and conclusion in this file is rejected for now. Decisions Francis made himself still stand: name Killer S1, Wi-Fi 8 (S1), 6G-ready front end (S5), Doherty + DPD (T1), array-gain uplink (T2), and his Dec 18 dual-tile direction. Material only. See [V1-AUDIT.md](V1-AUDIT.md).**


Status: PROPOSED results for the per-tile V2 thread, Dec 18 2026. Challenge from the coordinator: with the Killer alone, round 5 reached p99 2.0 ms against a 1.0 ms target, with neighbours held to 64 KB A-MPDUs. Find client-only levers and rerun with real ~5.5 ms PPDUs.

## Setup
- ns-3.44 (`pip install ns3==3.44.post0`), 802.11be, EHT-MCS 9, 2 spatial streams, 80 MHz links. Links in order: 5 GHz ch 42, 6 GHz ch 39, 5 GHz ch 155, 2.4 GHz ch 1 (20 MHz). One AP MLD; laptop and 8 neighbours on a 5 m circle; log-distance path loss.
- Traffic: game uplink 128 B at 128 Hz marked VO; AP → laptop bulk download offered 1.2 Gb/s (BE); 8 neighbours each offering 400 Mb/s BE uplink.
- **Real PPDU lengths:** neighbours and AP may aggregate up to the EHT A-MPDU limit with a 1,024-MPDU Block Ack window. Measured neighbour PPDUs: p90 and max **5.48 ms**, the Wi-Fi 7 PPDU limit (SIM).
- RTS/CTS above 4,692 bytes on every device, so the long A-MPDUs are protected as real devices protect them. A first batch without RTS/CTS lost ~11% of game packets after 7 failed attempts each; it is kept in project files (`killer-s1-v2/sim/out-v1-firstonly/`) but not used.
- 3 seeds × 10 s per row (1,268 game packets per seed after a 0.1 s warm-up cut).
- Script: `../round6_ns3_longppdu.py` (key=value arguments: `links`, `dup`, `dlcap`, `cw`, `big`, `run`, `T`). Merge: `sim/summarise.py`. Per-seed outputs: `sim/out/`.

Two figures per packet:
- **Hop delay:** game tick (packet created) to the first copy at the AP.
- **Input age (Freshest-Slot, K1):** the game hands over an input snapshot every 0.5 ms; each transmission attempt carries the newest snapshot at the moment the attempt starts. Input age = arrival − that snapshot. Computed from the same packets, using every attempt's start time from the laptop's PHY trace.

## Results (SIM, 8 neighbours, real PPDUs)

| Row | Configuration | Who acts | Seeds | Hop p50 / p95 / p99 / p99.9 (ms) | Hop p99 | Input age p50 / p95 / p99 / p99.9 (ms) | Input age p99 | Game packets lost |
|---|---|---|---|---|---|---|---|---|
| A | Plain VO, 2 links | Killer alone | 3 | 2.77 / 9.12 / 13.55 / 22.65 | **13.55** | 0.31 / 0.55 / 0.57 / 0.57 | **0.57** | 0 of 3804 |
| B | Duplication, 2 links | Killer alone | 3 | 2.68 / 9.59 / 13.62 / 21.70 | **13.62** | 0.31 / 0.54 / 0.57 / 0.57 | **0.57** | 0 of 3804 |
| C | Duplication, 3 links | Killer alone | 3 | 1.82 / 6.13 / 9.35 / 13.15 | **9.35** | 0.31 / 0.55 / 0.57 / 0.57 | **0.57** | 0 of 3804 |
| D | Duplication, 4 links | Killer alone | 3 | 1.43 / 5.08 / 7.68 / 10.27 | **7.68** | 0.31 / 0.54 / 0.57 / 0.57 | **0.57** | 0 of 3804 |
| G | Duplication, 4 links + laptop advertises 16 KB A-MPDU | Killer alone | 3 | 1.23 / 4.48 / 6.03 / 9.37 | **6.03** | 0.30 / 0.54 / 0.57 / 0.58 | **0.57** | 44 of 3804 |
| H | AP: short VO backoff + duplication, 2 links | Needs the AP | 3 | 1.66 / 4.79 / 5.38 / 5.64 | **5.38** | 0.31 / 0.54 / 0.57 / 0.57 | **0.57** | 0 of 3804 |
| J | AP: short VO backoff + duplication, 4 links | Needs the AP | 3 | 0.86 / 2.88 / 4.11 / 5.10 | **4.11** | 0.28 / 0.54 / 0.56 / 0.57 | **0.56** | 0 of 3804 |
| I | Reference: neighbours capped at 64 KB A-MPDU (round 5 setup) | Reference | 3 | 0.54 / 1.86 / 3.10 / 5.34 | **3.10** | 0.28 / 0.53 / 0.56 / 0.57 | **0.56** | 0 of 3804 |

Percentiles are over all game packets of the 3 seeds merged (3,804 packets per row). Input age includes the 0.5 ms snapshot cadence.

## What the results say
1. **The long-PPDU wall is real.** With full-length neighbour PPDUs, the plain two-link hop p99 is 13.6 ms, against 3.1 ms with 64 KB A-MPDUs (row I, round 5 setup). The section 1 calculation in V2-REPORT.md predicts this: a game packet waits out the rest of a 5.48 ms PPDU on every link it can use.
2. **Client-only levers move the hop tail but cannot reach 1 ms.** Duplication on 2 links gives nothing (row B = row A, 13.6 ms): the same neighbours fill both links with full-length PPDUs. A third and fourth link help (rows C, D: 9.4 and 7.7 ms), and a small advertised A-MPDU helps further (row G: 6.0 ms) at the cost of the laptop's own download and 1.2% lost game packets. None reaches 1 ms.
3. **Even the AP's short VO backoff stops at the wall.** Rows H and J take the AP-advertised CWmin 0/1 set that met 0.81 ms in round 5; with real PPDUs the hop p99 is 5.4 ms on 2 links (one PPDU length) and 4.1 ms on 4. Only something that shortens or interrupts the PPDU in flight (Wi-Fi 8 preemption, restricted TWT, NPCA against other networks) crosses it.
4. **Freshest-Slot holds input age at the AP to p99 ≈0.57 ms in every row, client only.** The 0.5 ms snapshot cadence is nearly all of it; the air time of the attempt that succeeds is the rest. Tying the latch to Lane Sense's predicted access time (K2) instead of a fixed 0.5 ms grid removes the cadence term: CALC ≈0.1 ms.
5. **No game packet was lost** in any row except G (small A-MPDU): 44 of 3,804 (1.2%).

## Not modelled
Wi-Fi 8 (802.11bn) features, restricted TWT, multi-AP coordination, neighbouring networks on other BSSs (NPCA and spatial reuse need those), the laptop's download throughput in round 6 (round 5 measured it roughly halving at a 16 KB cap), and real game servers' handling of superseded snapshots.
