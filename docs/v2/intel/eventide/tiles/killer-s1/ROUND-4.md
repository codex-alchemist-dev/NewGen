# Killer S1 tile V2: round 4 (simulated Wi-Fi hop latency, idle power push)

Status: round 4, every item PROPOSED. Nothing here is decided; Francis decides. V1 points are kept: two chips, 8 Wi-Fi bands, Bluetooth Core 6.2 dual mode, 5G Sub-6 + mmWave, "Always-On SONAR Presence" up to ~3 m, Bluetooth LLL mode "<8ms", "consistent <30ms gaming latency even under network load", HWTD gates and power-cuts everything.
Figure key: GIVEN = V1 or a decided V2 doc. SIM = ns-3 result (setup in §1, reproducible). CALC = derived here (inputs stated). EST = engineering estimate.

---

## 1. Wi-Fi hop latency in ns-3 (SIM)

Round 3 proposed hop targets of p50 ≤0.25 / p95 ≤0.6 / p99 ≤1.0 / p99.9 ≤2.0 ms from a calculated table. This round checks them in a public simulator so anyone can rerun the numbers.

### 1.1 Setup (everything needed to reproduce)
- **Simulator:** ns-3.44, Python bindings from PyPI (`pip install ns3==3.44.post0`). Script: `round4_ns3_hop.py` in this folder. Usage: `python round4_ns3_hop.py <contenders> <vo|be> <links 1|2> <seconds> <run>`; RNG seed 7, run number 1–3.
- **PHY/MAC:** 802.11be (Wi-Fi 7, the newest standard ns-3 models), constant rate EHT-MCS 9, control frames at OFDM 24 Mb/s, 2 antennas and 2 spatial streams per station, 80 MHz channels, A-MPDU aggregation on (ns-3 defaults).
- **MLO links:** 1 link = 5 GHz channel 42 (80 MHz). 2 links = 5 GHz channel 42 + 6 GHz channel 39 (80 MHz each), multi-link STR. Multi-model spectrum channel, log-distance path loss.
- **Topology:** one AP; the laptop (STA 0) and the contending stations sit on a 5 m circle around it.
- **Traffic mix:**
  - Game uplink, laptop → AP: 128 B UDP payloads at 128 Hz (a fast-tick game client). Access category **VO** (TOS 0xc0, what Killer Prioritization marks game traffic as) or **BE** (TOS 0x00, no marking) for comparison.
  - Bulk download, AP → laptop: 1,472 B UDP at an offered 1.2 Gb/s, BE (the "download running while you play" case).
  - Contenders: 0, 4 or 8 other stations, each sending 400 Mb/s BE uplink (a busy home or office cell).
- **Measured:** one-way IP-to-IP delay of every game packet (FlowMonitor, 10 µs histogram bins), 20 s per run, 3 runs per configuration, bins merged across runs before taking percentiles.
- **Not modelled (important):** ns-3 has no Wi-Fi 8 (802.11bn) features. Missing: TXOP preemption (a VO frame cuts into an ongoing BE transmission), coordinated restricted TWT (Co-RTWT), multi-AP coordination, and Killer's own scheduler. ns-3 also lacks EMLSR fast switching tricks used in products. So these results are **Wi-Fi 7 without preemption**, a floor the Killer S1 must beat, not its expected figure.

### 1.2 Results
Game uplink one-way delay, ms (SIM). 3 runs × 20 s × 128 Hz = 6,912 game packets per row. "Download" is the bulk flow the laptop received at the same time.

| Contenders | Game AC | MLO links | p50 | p95 | p99 | p99.9 | max | Game packets lost | Download (Mb/s) |
|---|---|---|---|---|---|---|---|---|---|
| 0 | VO | 1 | 0.50 | 1.21 | 1.60 | 2.01 | 5.9 | 0 | 542 |
| 0 | VO | 2 | **0.30** | **0.82** | **1.23** | **1.64** | 6.5 | 0 | 1,102 |
| 0 | BE | 1 | 0.89 | 2.73 | 4.04 | 9.76 | 17.5 | 0 | 542 |
| 0 | BE | 2 | 0.53 | 1.72 | 2.55 | 5.05 | 8.3 | 0 | 1,103 |
| 4 | VO | 1 | 0.64 | 2.27 | 3.29 | 4.67 | 15.6 | 14 (0.20%) | 120 |
| 4 | VO | 2 | 0.42 | 1.53 | 2.48 | 4.54 | 11.5 | 10 (0.14%) | 265 |
| 4 | BE | 1 | 3.80 | 57.3 | 131 | 264 | 303 | 0 | 120 |
| 4 | BE | 2 | 2.22 | 45.2 | 146 | 288 | 335 | 0 | 264 |
| 8 | VO | 1 | 0.73 | 2.65 | 3.99 | 5.79 | 12.9 | 13 (0.19%) | 86 |
| 8 | VO | 2 | 0.47 | 1.79 | 3.10 | 4.88 | 8.6 | 18 (0.26%) | 193 |
| 8 | BE | 1 | 7.59 | 119 | 234 | 405 | 452 | 0 | 84 |
| 8 | BE | 2 | 6.06 | 220 | 358 | 474 | 501 | 3 (0.04%) | 185 |

Percentiles come from the merged 10 µs histogram of all three runs (bin centre). Lost packets are game packets that never arrived (queue drops under contention).

### 1.3 What the results say
1. **Marking game traffic as VO is the biggest single win.** With 8 contenders, VO keeps p99.9 at 4.9–5.8 ms while unmarked BE game traffic reaches 405–474 ms. Killer Prioritization marking game traffic is what makes V1's "consistent <30ms gaming latency even under network load" hold: every VO row is far inside 30 ms, even at the maximum.
2. **A second MLO link cuts the tail by 15–40%** (VO p99: 1.60 → 1.23 ms uncontended, 3.29 → 2.48 ms with 4 contenders) and doubles the download.
3. **Round 3's hop targets are not met by Wi-Fi 7 without preemption.** Uncontended with 2 links, p50 0.30 ms is near the ≤0.25 ms target, but p99 is 1.23 ms (target ≤1.0) and p99.9 1.64 ms (target ≤2.0, met). With contention the tail is 2–3× the targets. The likely cause (inferred from the setup, not from packet traces): the game frame waits behind the AP's own long BE download transmissions and behind the contenders' TXOPs. That waiting is exactly what Wi-Fi 8 TXOP preemption and Co-RTWT remove, and ns-3 does not model them.
4. **So the round 3 targets stay as Wi-Fi 8 targets, not simulated ones.** What would have to hold (CALC): with preemption, a VO frame waits at most until the next preemption point in the ongoing PPDU instead of the whole PPDU. If preemption points sit every ≤250 µs (EST), most of the 1.7–2.8 ms gap between contended and uncontended p99 should go away (EST), bringing the tail back near the uncontended figures. With Co-RTWT, the AP reserves a service period for the game flow every tick, so contenders are off the air when it sends. Until a simulator models 802.11bn, the targets should be written as "with Wi-Fi 8 preemption and restricted TWT", and the SIM table above is the floor without them.
5. **Duplicate on both links (CALC, not simulated):** sending each game packet on both MLO links and keeping the first copy makes the delay the minimum of two independent waits. If each link alone has a 1% chance of exceeding 3.3 ms (4 contenders, 1 link), both exceed it together about 0.01% of the time when the links are independent, so p99 would fall to the 1-link p90, which is 1.66 ms in the 4-contender run (SIM p90, CALC for the duplicate). The cost is double airtime for a 128 B flow at 128 Hz, about 0.13 Mb/s extra, which is negligible.

## 2. Idle power push: radios and SONAR toward ≤2 mW per chip (PROPOSED)

The hub idle ledger (PR 561) carries the Killer radios at ~8 mW per chip and SONAR at ~4 mW per chip. V1 gives SONAR "<10 mW continuous". The push keeps V1's always-on behaviour (stays connected, wake on Wi-Fi, Bluetooth devices stay paired and wake the system, Always-On SONAR presence and anti-theft) and moves the cost from "always listening" to "listening exactly when needed", with HWTD presence data deciding the schedule.

### 2.1 Chip 2 power-cut in idle
With nobody gaming or bulk-downloading, HWTD power-cuts chip 2 completely (it is the second Wi-Fi radio in V1's dual-chip layout). Chip 1 keeps the association, Bluetooth and SONAR. Chip 2 back to carrying traffic: **10–50 ms** (EST: power-up, calibration from cached tables, link re-setup on an already-associated MLD). Chip 2 idle power: **~0 mW**.

### 2.2 Chip 1 Wi-Fi: deeper TWT and listen interval
| Item | Figure |
|---|---|
| Radio sleep floor (crystal + retention + wake timer) | ~0.3 mW (EST) |
| Energy per beacon or TWT wake (Rx at ~40 mW for ~1.5 ms incl. warm-up) | ~60 µJ (CALC from EST) |
| **User present** (SONAR says someone is there): TWT service period every 102.4 ms | 60 µJ / 0.1024 s ≈ **0.59 mW** (CALC); wake latency for incoming traffic ≤102 ms |
| **User absent:** TWT every 500 ms (listen interval 5 beacons) | ≈ **0.12 mW** (CALC); wake latency ≤0.5 s |
| Wake-on-Wi-Fi / wake-on-LAN pattern match | In the MAC filter during each service period, no host wake unless matched. A match wakes the PSM's CSME in ≤200 µs (PSM round 4). |
| **Chip 1 Wi-Fi total** | **≈0.4–0.9 mW** (CALC) |

The AP buffers traffic between service periods, so the connection never drops. When the user touches a key, the Echo Lane and resume path wake the system; the radio goes back to "active" in one service period at most.

### 2.3 Bluetooth on chip 1
| State | Setting | Power (EST) | Wake / response latency |
|---|---|---|---|
| Absent, devices paired | LE connection interval 100 ms with peripheral latency, BR/EDR sniff 500 ms | ~0.05–0.1 mW | ≤100 ms for an LE device, ≤0.5 s for BR/EDR |
| Present, idle | LE interval 30 ms | ~0.2 mW | ≤30 ms |
| Typing / gaming | Bluetooth 6.2 Shorter Connection Intervals, down to 0.5 ms (round 3: 2 kHz controller) | Not idle; billed to the active ledger | ≤0.8 ms button to host (round 3) |

HWTD moves Bluetooth between these states from SONAR presence and input activity. The first key on a Bluetooth keyboard after an absent period waits at most one 100 ms interval; after that the link drops to 0.5 ms intervals.

### 2.4 SONAR: duty cycle tied to HWTD presence
SONAR uses short Wi-Fi soundings and a Doppler check (V1: LPNPU-driven, ~3 m range). Round 3 sized one sounding burst at 100 Hz with 0.8% airtime.
| HWTD state | Sounding rate | Power (EST) | Detection latency |
|---|---|---|---|
| Keys or touchpad in use | **Off** (input already proves presence) | 0 | Not needed |
| Present, no input (reading, watching, in a call) | 10 Hz, ~23 µJ per sounding incl. capture and a small DSP pre-filter | **≈0.23 mW** (CALC) | "Stepped away" within ≤1 s (auto-dim, auto-mute on an empty room) |
| Absent | 2 Hz, then a 20 Hz confirm burst when the pre-filter sees motion | **≈0.05 mW** base + bursts (CALC) | Approach detected within ≤0.75 s. A person walking in from 3 m takes ~2.5 s, so the display is awake before they arrive. Anti-theft: a moved laptop changes the whole channel, seen on the next 2 Hz sounding. |
| Gaming | Paused (V1: "SONAR auto-pauses on idle" in the gaming profile) | 0 | — |

The LPNPU only wakes when the DSP pre-filter sees Doppler energy above threshold, so the neural check costs nothing while the room is still. **SONAR total ≤0.3 mW** in every idle state (CALC from EST), against V1's "<10 mW" ceiling and the ledger's ~4 mW.

### 2.5 Killer S1 idle total
| Chip | Ledger (PR 561) | Proposed | Notes |
|---|---|---|---|
| Chip 1 (Wi-Fi + Bluetooth + SONAR) | ~8 + ~4 mW | **≈0.7–1.5 mW** (CALC from EST) | Present ≈1.3 mW, absent ≈0.5 mW |
| Chip 2 | ~8 + ~4 mW | **~0 mW** | Power-cut by HWTD; 10–50 ms to bring back |

Both are under the ≤2 mW per-chip target. What would have to hold: an AP that honours individual TWT agreements (standard in Wi-Fi 6 and later APs, EST), and a sleep floor near 0.3 mW on 14A-E (EST).
