# Killer SignalBoost S1: V2 report (per-tile thread)

> **REJECTED (Francis, Dec 18 2026): every proposal, default and conclusion in this file is rejected for now. Decisions Francis made himself still stand: name Killer S1, Wi-Fi 8 (S1), 6G-ready front end (S5), Doherty + DPD (T1), array-gain uplink (T2), and his Dec 18 dual-tile direction. Material only. See [V1-AUDIT.md](V1-AUDIT.md).**


Status: every item is PROPOSED. Francis decides. Dec 18 2026, thread "Design Killer S1 V2".
Scope: the Killer S1 wireless tile only (Intel 14A-E, locked). No page plans, no SKU pages, no headline or tagline proposals.
Inputs: the V1 reading in [V1-FRAMING.md](V1-FRAMING.md); decided V2 items (Wi-Fi 8 on the S1, Doherty + DPD transmit, 8-chain array-gain uplink: `docs/v2/intel/nodes/14A-E/tech-roster.md` S1, T1, T2); the rejected combined-thread rounds 3–5 (`../NOTES.md`, `../ROUND-3.md` to `../ROUND-5.md`), used here as material only.
Simulation: [ROUND-6.md](ROUND-6.md) (ns-3.44, real 5.48 ms PPDUs, 8 busy neighbours, client-only levers) and [ROUND-7.md](ROUND-7.md) (Lane Sense simulated; Killer paired with Wi-Fi 8 preemption, restricted TWT and NPCA routers). Report deck: https://claude.ai/artifact/DvuRKBuYhF1FuGzWNLfvWk (source in `deck/`).
Figure key: SIM = ns-3 result, reproducible from `../round6_ns3_longppdu.py` or `sim7/round7_full_system.py`. CALC = derived here, inputs stated. EST = engineering estimate. Sources are linked where they were read.

Family pages win over the generated SKU pages wherever they disagree (Francis, Dec 18).
Name: **Killer S1**, settled by Francis on Dec 18. The tile is OPPO × Intel, as BionzXR is Sony × Intel: the newest chip in OPPO's signal-chip line with Intel Killer features, quad-band MLO, the latest Bluetooth and 5G or newer cellular.

---

## 0. OPPO S1 × Intel Killer: lineage and audit (added Dec 18)

### OPPO's side of the tile
The S1 continues OPPO's own connectivity silicon (details and sources in [V1-FRAMING.md](V1-FRAMING.md#oppo-s1-lineage-real-oppo-chips-researched-dec-18-2026)): **SignalBoost X1** (Reno13 and Find X8, Nov 2024: one-bar gaming, +25% Wi-Fi transmit power, 115 m, AI LinkBoost), the **Shanhai communication enhancement chip** (Find X9, Oct 2025: six antenna sensing units, antenna-level signal sensing, −58% attenuation, weak-signal Wi-Fi gaming latency −35%), and **MariSilicon Y** (Dec 2022: Bluetooth audio SoC, N6RF, 12 Mb/s URLC, 24-bit/192 kHz). Intel's side is Killer: Prioritization Engine, Intelligence Engine, DoubleShot Pro. No OPPO product published as "S1" was found; the S1 is the next chip of OPPO's line, built with Intel.

### Audit of K1–K11 against the OPPO side
| Item | Killer side | OPPO side | Flag |
|---|---|---|---|
| K1 Freshest-Slot | Gaming packet content | V1 "Cloud Game Signal Algorithm", "1-bar gameplay" | **Ignored OPPO's weak-signal case.** Rounds 6–7 ran every device at 5 m and EHT-MCS 9; one-bar coverage was never simulated. |
| K2 Lane Sense | Medium clock for HWTD | V1 "AI LinkBoost" predicts congestion 200 ms ahead | **Built without crediting or extending AI LinkBoost.** Lane Sense is the µs-scale layer under it. |
| K3 Quad-link duplication | Killer MLO | V1 "Dynamic Signal Source Changer" (antenna and band choice) | **Antenna choice ignored.** Duplication picks links, never antennas. |
| K4 Router asks | Killer | none | Killer only; fine. |
| K5 Twin Path | Killer steering | OPPO cellular signal work (X1, Shanhai chip) | **Cellular link treated as a generic 5G modem.** No OPPO weak-signal or antenna work on the cellular side; no 5G-Advanced or 6G path. |
| K6 L4S lane | Killer queues | Extends "Cloud Game Signal Algorithm" | Credited; fine. |
| K7 SONAR | Intel SONAR | Shanhai chip's antenna-level sensing | **Missed**: per-antenna sensing units could feed SONAR and antenna choice. |
| K8 Proximity Key | Bluetooth Channel Sounding | none | Fine, but on Core 6.3 now. |
| K9 2 kHz controller link | Killer gaming | MariSilicon Y low-latency Bluetooth | **MariSilicon Y ignored**: OPPO's own Bluetooth silicon is the obvious base for the S1's Bluetooth side. |
| K10 Idle | Eventide HWTD | none | Fine. |
| K11 Link cores | Eventide cores | none | Fine. |
| (decided) T1 Doherty + DPD | — | V1 "+25% TX Power Boost", "115 meters" | **Not credited**: T1 is the V2 form of OPPO's transmit-power line, and the report never said so. |

### New OPPO-side items (PROPOSED)
- **K12. Signal Source Changer 2, antenna-level.** Every Wi-Fi chain (8 on a two-chip part) and every cellular antenna gets a sensing unit (coupler and power detector), the laptop form of the Find X9's six antenna sensing units. The S1 sees a hand on the palm rest, a lap, a metal desk or the lid angle detuning an antenna, and re-picks the antenna subset per PPDU from the Block Ack and sounding feedback it already receives. Feeds K7 SONAR as extra sensing channels. Figures still to model (EST only so far).
- **K13. One-bar gaming.** The OPPO X1 promise ("just one bar") on the laptop: Freshest-Slot and Lane Sense at the cell edge, with T1's Doherty + DPD transmit power and K12's antenna pick. Next ns-3 round: rerun rounds 6–7 with the laptop at the coverage edge (low MCS, long PPDUs from neighbours) to measure input age and loss there.
- **K14. Cellular: 5G-Advanced now, 6G-ready front end.** V1 already promises firmware updates "for new 5G standards (e.g., 5G Advanced)". V2 adds an RF front end that also covers the new spectrum "around 7 GHz" that 6G is being specified for; 3GPP's first 6G release targets functional freezes in late 2028 and its final ASN.1 freeze in March 2029, with device bandwidth up to 400 MHz downlink and 200 MHz uplink ([Qualcomm, Jun 2026](https://www.qualcomm.com/news/onq/2026/06/6g-standardization-release-21-milestones)). The S1's Wi-Fi front end already spans 5.15–7.125 GHz, next to that range. Shanhai-style antenna sensing applies to the cellular antennas too.
- **K15. OPPO Bluetooth audio on the S1.** The S1's Bluetooth side builds on MariSilicon Y: a 12 Mb/s-class OPPO link for lossless 24-bit/192 kHz gaming-headset audio beside the K9 2 kHz controller link, on Bluetooth Core 6.3 (6 May 2026), the latest release.

---

## 1. The finding that shapes the gaming work: the long-PPDU wall

Wi-Fi 7 lets any device on the channel send one PPDU of up to 5.484 ms. In ns-3 with the A-MPDU cap lifted, the 8 neighbours do exactly that (SIM: contender PPDU p90 = max = 5.48 ms).

A game packet that arrives while a link is busy waits for the rest of that PPDU. With every PPDU at 5.48 ms and a link busy a fraction ρ of the time, the chance the wait on one link exceeds 1 ms is ρ × (5.48 − 1) / 5.48 = 0.82ρ (CALC, residual life of a fixed-length busy period). Sending on k independent links, all k exceed 1 ms with probability (0.82ρ)^k. For p99 ≤ 1.0 ms:

| Link busy ρ | Per-link chance of >1 ms | Links needed for p99 ≤ 1 ms |
|---|---|---|
| 0.9 | 0.74 | 15 (CALC) |
| 0.7 | 0.57 | 9 (CALC) |
| 0.5 | 0.41 | 6 (CALC) |

A Killer S1 pair has 8 bands, and a home access point offers 2 to 4 links. So **no client-side trick can hold the hop delay itself to p99 ≤ 1.0 ms once neighbours send full-length PPDUs.** Only the access point can cut the wait (short VO backoff it advertises, restricted TWT, Wi-Fi 8 preemption or NPCA). ns-3 agrees: the client-only rows in ROUND-6 stay at a hop p99 of 6.0 to 13.6 ms, and even the AP's short VO backoff stops at 4.1 ms. ROUND-7 measures the router side: with the Killer paired with a restricted-TWT router the hop p99 is **0.08 ms**, with Wi-Fi 8 preemption every 0.5 ms **0.86 ms**, and with NPCA plus preemption against a neighbouring network **0.74 ms** (SIM).

What the client *can* control is what the packet carries when it finally goes. That is K1.

---

## 2. Technologies (all PROPOSED)

### K1. Freshest-Slot: the game packet always carries the newest input
- **What it is.** The game hands the Killer a new input snapshot every 0.5 ms (2 kHz) into a one-deep slot per game flow. The Killer builds each transmission attempt from the newest snapshot in the slot at the moment the radio wins the channel. If an attempt fails, the next attempt is a new frame with a newer snapshot, not a resend of old input. Superseded snapshots never take airtime. Each snapshot carries every command since the last one the server acknowledged, so nothing is lost when one is skipped.
- **What it measures.** The age of the player's input when it reaches the access point. The hop delay of a packet created at a fixed tick does not change; the input inside it is fresher by however long the packet waited.
- **Figures (SIM, 8 neighbours, real 5.48 ms PPDUs, client only):** input age at the AP p99 **0.57 ms** in every row, client only, against a hop p99 of 13.6 ms for the same packets on two links (ROUND-6 rows A–G). Snapshot cadence sets the floor: ≤0.5 ms at 2 kHz, ≤0.25 ms at 4 kHz (CALC).
- **Cost.** No extra airtime: one frame per attempt, as with normal retries (CALC). Game-side snapshots at 2 kHz: EST well under 1 mW on an LPE core under HWTD. Tile logic: a descriptor and one buffer per flow, EST <0.01 mm² of the 33.4 mm² tile.
- **Based on.** Age-of-Information research: for status updates through a queue, serving the newest update first and dropping stale ones minimises information age ([Kaul, Yates, Gruteser, "Status Updates Through Queues"](https://www.winlab.rutgers.edu/~gruteser/papers/Status%20Updates%20Through%20Queues.pdf)). Late latching of head pose in VR rendering applies the same idea to frames.
- **Must come true.** Games opt in through the Killer SDK and send cumulative input (many competitive titles already send redundant recent commands). A new frame per attempt uses a new sequence number, so the receiver's Block Ack window must advance past the abandoned one (standard behaviour when an originator discards an MPDU).

### K2. Lane Sense: a medium clock for every link
- **What it is.** Every PPDU header carries its own length, which every station already decodes for virtual carrier sense. The Killer keeps a per-link "medium free at" time from those headers on all 8 bands and hands it to HWTD and to K1. K1 then latches the snapshot just before the predicted access instead of on a fixed grid, and the link pick sends the first copy on the link that frees first.
- **Figures (SIM, ROUND-7).** The Killer polls its own predicted access every 10 µs (decoded PPDU length, NAV from RTS/CTS, its own AIFS and backoff count) and latches the input when access is ≤30 µs away. Input age at the router p99, client only: **0.21 ms on 2 links, 0.09 ms on 4 links**, against 0.57 ms for K1 on a 0.5 ms grid. The 2-link tail is another station winning the race after the latch. With restricted TWT, preemption or NPCA on the router: **0.07–0.08 ms** in every row. Prediction resolution is one OFDM symbol, 13.6 µs at Wi-Fi 7 timing (CALC).
- **Must come true.** Header decode on every band at once, which the dual-chip, 8-band layout already gives.

### K3. Quad-link duplication
- **What it is.** On two-chip parts, the game copy goes out on up to 4 links of one access point (5 GHz low, 5 GHz high, 6 GHz, 2.4 GHz). The first copy to arrive wins.
- **Figures (SIM).** Hop p99 13.6 ms on 2 links (duplication alone gives nothing there: the same neighbours fill both links), 9.4 ms on 3 links, 7.7 ms on 4 links (ROUND-6 rows B–D). It does not reach 1 ms (section 1). Cost per extra copy: one ~66 µs PPDU + Ack, ≈37 µJ (CALC, round 5 basis), so 3 extra copies at 128 Hz ≈ **14 mW** and ≈**1.6% airtime per extra link** (CALC).
- **Must come true.** An access point MLD with 3–4 links. Most tri-band Wi-Fi 7 routers offer 2.4/5/6 GHz; a 5 GHz high/low split needs a quad-radio router.

### K4. What crosses the wall: the Killer's asks of the access point
The Killer asks for these when the access point offers them, and never lowers its own EDCA values (stations must use the set their access point advertises; doing otherwise is a certification risk).
| Lever | Who acts | Effect |
|---|---|---|
| AP-advertised short VO backoff (CWmin 0, CWmax 1) | AP | SIM: with duplication, hop p99 5.4 ms on 2 links and 4.1 ms on 4 (ROUND-6 rows H, J), against 13.6 and 7.7 ms without it. Still above 1 ms: it shortens the race after a PPDU, not the PPDU. Collision-aware variant: with N VO gamers on one AP, CWmin of 2N − 1 rounded up to 2^k − 1 (EST), because CWmin 0/1 with 3 gamers gave ~43–53% retries per copy (round 6 smoke test, handoff). |
| Restricted TWT (Wi-Fi 7) | AP + neighbours honour it; Killer requests the service period at the game's tick phase | SIM (ROUND-7 row R, emulated): one 0.3 ms period per 128 Hz tick, neighbours end every PPDU before it: hop p99 **0.08 ms**, 0 overruns, neighbour throughput −14%. Without tick alignment the wait grows by up to one tick (7.8 ms). |
| NPCA (Wi-Fi 8) | AP + Killer | SIM (rows O, N, NP, emulated with a 50 µs switch): against a neighbouring network, hop p50 2.52 → 0.08 ms but p99 only 11.77 → **5.29 ms**, because our own router's 5.48 ms downlink stays on the primary channel. With preemption added: **0.74 ms**. A published model shows mean access delay 8.72 → 2.95 ms ([Modelling and Performance Analysis of Non-Primary Channel Access](https://arxiv.org/html/2504.15774v2)). |
| Wi-Fi 8 TXOP preemption (preemption opportunity after each PPDU, VO first; [IEEE 802.11-25/0988r1](https://mentor.ieee.org/802.11/dcn/25/11-25-0988-01-00bn-dynamic-channel-access-mechanism-for-txop-preemption.pdf)) | AP + neighbours segment long TXOPs; Killer takes the VO sub-window | SIM (rows P1, P05, emulated): points every 1 ms → hop p99 1.41 ms; every 0.5 ms → **0.86 ms**. Neighbour throughput −18% and −31%. |

### K5. Twin Path: Wi-Fi and 5G at once for ranked play
- **What it is.** During a ranked match, HWTD may send each game packet over Wi-Fi and over the S1's own 5G link, using the 3GPP multi-access "redundant" steering mode; the game server keeps the first copy. Off by default; HWTD turns it on only while a Killer-prioritised game runs on a plan that allows it.
- **Figures.** 5G air one-way with configured grants: 1–2 ms Sub-6, 0.3–0.6 ms mmWave (round 3 CALC, slot timing). Power: EST 0.3–0.6 W extra for the modem while active, inside V1's 800–1200 mW active envelope only if Wi-Fi drops to one chip.
- **Based on.** 3GPP TS 24.193 (Rel-18) lists steering modes "active-standby, smallest delay, load balancing, priority based or redundant" ([ETSI TS 124 193 v18.8.0](https://www.etsi.org/deliver/etsi_TS/124100_124199/124193/18.08.00_60/ts_124193v180800p.pdf)).
- **Must come true.** An operator that supports multi-access sessions with redundant steering. The two paths reach the server by different routes, so the gain is in tail loss and stalls, not in the median.

### K6. L4S lane for cloud games and uploads
- **What it is.** The S1 classifies L4S traffic (ECN-marked, scalable congestion control) into its own short queue on the uplink and keeps it out of the bulk queue, and the Killer Intelligence Center shows whether the access point and ISP honour L4S. Extends V1's "Cloud Game Signal Algorithm" and the creator-upload case.
- **Figures.** Comcast reported L4S cut "working latency" by 78% in trials, developed with Valve, NVIDIA and Apple ([Tom's Hardware, Jan 29 2025](https://www.tomshardware.com/uk/tech-industry/comcasts-l4s-low-latency-tech-promises-up-to-a-78-percent-latency-reduction-testing-begins-in-select-cities)). L4S is IETF RFC 9330–9332 (standard reference, not re-read here).
- **Must come true.** L4S support on the access point and ISP path; the client-side queue works on its own for the uplink.

### K7. SONAR, stitched and bistatic
- **Presence pre-filter on the S1.** A small Doppler-energy detector on the tile decides when to wake the LPNPU, so the neural check runs only on motion (round 4 basis: SONAR ≤0.3 mW in idle, CALC from EST). On families with no LPNPU (Core i500, family page: "No NPU — HNPU and LPNPU both disabled"), the pre-filter alone can carry simple approach and leave detection. Whether i500 gets SONAR is on Francis's list.
- **Bistatic on two-chip parts.** Chip 1 sounds from its 360° LinkBoost antenna and chip 2 listens on the other, so the receiver is not blinded by its own transmitter. IEEE 802.11bf (WLAN sensing) supports bistatic and multistatic sensing below 7 GHz and is published as IEEE 802.11bf-2025 ([ANSI webstore listing](https://webstore.ansi.org/standards/ieee/ieee80211bf2025); [NIST overview](https://www.nist.gov/node/1742991)).
- **Band-stitched range.** Sweeping soundings across 5150–7125 MHz gives an effective aperture of 1,975 MHz, so range resolution c / 2B = **7.6 cm** (CALC), against 0.47 m for one 320 MHz channel. Chronos showed decimeter-level localisation from a single Wi-Fi access point by stitching bands ([Vasisht et al., NSDI 2016](https://www.usenix.org/conference/nsdi16/technical-sessions/presentation/vasisht)). Uses: two-person detection (someone behind you: dim or blur the screen), and an exact seat-distance for auto-wake.
- **Cost.** On two-chip parts chip 2 sweeps while chip 1 carries traffic; a sweep of six 320 MHz blocks takes EST ~1 ms. On one-chip parts sweeps run only inside TWT sleep gaps.

### K8. Proximity Key over Bluetooth Channel Sounding
- **What it is.** The S1 ranges to the owner's phone or watch with Bluetooth Channel Sounding: lock on walk-away, unlock on approach when SONAR also sees a person. Complements V1's anti-theft.
- **Figures.** Phase-based ranging with a round-trip-time cross-check against relay attacks; early implementations reach ±20 cm; up to 150 m at maximum power ([Bluetooth SIG, Channel Sounding](https://www.bluetooth.com/learn-about-bluetooth/feature-enhancements/channel-sounding/)). Core 6.3 (6 May 2026) adds inline phase-correction transfer and per-PHY RTT accuracy ([RF Wireless World](https://www.rfwireless-world.com/terminology/bluetooth-6-3-new-features)).
- **Must come true.** A paired phone or watch with Channel Sounding (Bluetooth 6.0 or later).

### K9. 2 kHz controller link
- Bluetooth Core 6.2 Shorter Connection Intervals run from 375 µs ([Nordic](https://devzone.nordicsemi.com/nordic/nordic-blog/b/blog/posts/whats-new-in-bluetooth-core-6-2-an-overview)). At a 0.5 ms interval: **≤0.8 ms button to host, ≤2 ms round trip** (round 3 CALC on EST), against V1's "<8ms". ≤25 mW while a game runs (EST); V1's power-saving default otherwise.

### K10. Idle: one chip listening, the other off
- Chip 1 (Wi-Fi TWT + Bluetooth sniff + SONAR pre-filter): **≈0.5 mW away, ≈1.3 mW present** (round 4 CALC from EST). Chip 2 power-cut by HWTD, back in 10–50 ms (EST). V1 "<50 mW".
- Where the access point offers an IEEE 802.11ba wake-up radio, chip 1 parks its main receiver and listens on the wake-up receiver instead; 802.11ba wake-up frames run at 62.5 or 250 kb/s ([IEEE 802.11ba overview](https://ar5iv.labs.arxiv.org/html/1909.00594)). Listening power EST ≤0.1 mW. TWT stays the default because few routers send wake-up frames.

### K11. Link cores
- Each S1 chip is four link cores, one per band, each with its own MAC pipeline, Killer classifier, Lane Sense clock and Freshest-Slot slots. A one-chip part has 4 link cores and a two-chip part 8, and HWTD schedules flows across them like any other core class. K1–K3 are per-link-core functions, so they scale with the chip count.

---

## 3. Defaults taken so work can continue (PROPOSED)
1. "Full 8×8 MIMO" reads as 8 RF chains carrying 4 spatial streams, which keeps 8×8, 5.8 and 11.5 Gbps as V1 states them and fits decided T2.
2. The gaming latency figure is stated as input age at the access point (K1) when the game uses the Killer SDK, and as hop delay otherwise. Both are reported side by side.
3. Short VO backoff only when the access point advertises it; the Killer never lowers its own EDCA.
4. SONAR inference stays on the LPNPU where the family has one; the S1 pre-filter is always on.
5. Twin Path is off by default and turned on by HWTD only in ranked play.
6. Carrier aggregation within one operator.

## 4. For Francis (questions; work does not wait on them)
1. Accept the 8-chain, 4-stream reading of "8×8 MIMO"?
2. Gaming metric: report input age at the access point (K1) alongside hop delay?
3. Does Core i500 get SONAR, given its family page has no LPNPU?
4. Twin Path: worth the cellular data and the 0.3–0.6 W while ranked?
5. V1 dates and wording to correct in V2 copy: Bluetooth 6.2 "approved 2024" (released November 2025), LC3 and "Adaptive Channel Map" as new in 6.2, LPNPU page "WiFi 6 / 6E", "AT&T + T-Mobile" carrier aggregation.
6. Gaming hop figure: which router does it assume? Measured hop p99 (ROUND-7): restricted TWT 0.08 ms, Wi-Fi 8 preemption every 0.5 ms 0.86 ms, no router feature 13.6 ms. Default meanwhile: state all three with the router named.
