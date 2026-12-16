# Round 133: R2 assumption audit (MLO link parking at low load; radio R2, not RAS R2)

> **Update (round 242):** Third pass: 802.11be EML fields bound EMLSR padding and transition delays at <=256 µs each (Linux ieee80211.h decode), so sub-ms switching is now G. R2 parks to EMLSR first and removes links only on long idle. No re-rank. See round242/271-R2-MLO-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: R2 (round26/38 line 25), rank 41: at low offered load the Killer S1 keeps one Wi-Fi 7 link up (EMLSR-style) and wakes the others on demand; the Killer gaming band always keeps full MLO; policy driven from the SoC's knowledge of what is running. Extends V1 "Full MLO".
Labels: G grounded (source checked), A assumption, S speculative. R1 (radio batching) was audited and downgraded in round 118.

## 1. V1 check (done first)
- Tile/KillerS1: "Multi-Link Operation · Full MLO · simultaneous band aggregation"; "2x 5 GHz, 1x 2.4 GHz, 1x 6 GHz ... Dual chips = 8 total bands available to MLO scheduler"; "WiFi 7 Multi-Link Operation for intelligent traffic segregation"; "sub-30ms gaming latency". G (verbatim).
- **V1 already has the same pattern for Bluetooth:** "Power-Saving Default: When no game is active, Bluetooth reverts to standard LE power-saving mode (−35% RX power vs. LLL sustained mode)." G (verbatim).
- No EMLSR, TWT or Wi-Fi power-save mode named in V1. G.
- Consequence: R2 applies V1's own Bluetooth "power-saving default" rule to Wi-Fi MLO. That is the cleanest framing: an extension, consistent with V1, not a fix. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| Wi-Fi 7 client MLO modes: MLMR-STR (multiple radios, max throughput) and EMLSR (listen on one chain per band, switch all chains on a TXOP); **most client vendors implement both** | G | Cisco Meraki Wi-Fi 7 technical guide |
| EMLSR/MLSR's main advantages are "less power consumption" and "less cost", at lower throughput than STR | G | same |
| ns-3 study: STR gives higher throughput and lower latency; **EMLSR is more energy-efficient** and still responsive, suited to power-sensitive use | G | arXiv 2501.04149 (abstract) |
| EMLMR not adopted in Wi-Fi 7; MLMR-nSTR not certified | G | Meraki |

**Consequence:** the mechanism (drop to EMLSR at low load) is standard and shipping. R2's only new part is the **policy source**: the SoC (HWTD/AFFINITY) tells the S1 what is running, so it switches STR <-> EMLSR before load changes rather than after.

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| Link wake latency sub-ms to a few ms | A | EMLSR switches chains per TXOP (sub-ms, A); re-adding a parked STR link takes longer (link reconfiguration, ms, A) |
| Laptop radio energy saving (round 26 model) | A | Unchanged; depends on idle share of radio energy |
| Gaming exemption keeps "sub-30ms gaming latency" | G (V1 claim untouched) | R2 never parks the Killer gaming path |

## 4. Trade-offs (up front)
- A wrong "low load" guess costs a link re-add of a few ms on the next burst (A); the HWTD's load prediction reduces but doesn't remove it.
- On a dual-chip, 8-band S1, parking whole chips saves more than parking links; that's a bigger change than R2 and is not proposed here. S.
- AP must support MLO/EMLSR; on Wi-Fi 6 APs R2 does nothing. G.

## 5. Ranking
Kept at **0.80** (rank 41). Precedent grounds the mechanism and V1's own Bluetooth rule grounds the framing; novelty is only the SoC-driven policy, which the low impact (1.0) already assumed. No change to rank_all.py.
