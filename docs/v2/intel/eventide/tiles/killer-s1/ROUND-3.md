# Killer SignalBoost S1 V2: round 3 (latency and jitter budgets)

Status: round 3, every item PROPOSED. Nothing here is decided; Francis decides. V1 points are kept: 8 bands on two chips, 5.8 / 11.5 Gbps, <30 ms gaming latency, Bluetooth controller <8 ms and audio <20 ms, SONAR ~3 m at <10 mW, 5G Sub-6 + mmWave.
Figure key: GIVEN = V1 or a decided V2 doc. CALC = derived here (inputs stated). EST = engineering estimate, not simulated or measured. Sources are linked where read this round; "not re-read here" marks standard facts used without opening the source.

Inputs from decided docs (`docs/v2/intel/nodes/14A-E/tech-roster.md`):
- S1 standard: Wi-Fi 8 (IEEE 802.11bn) on the Killer S1 (decided, Francis card Dec 16).
- T1: Doherty + DPD power amplifier (decided).
- T2: array-gain uplink across both chips "using all 8 chains" (decided).

---

## 1. Corrections and readings

1. **Per-stream rate (my round 1 arithmetic).** Round 1 used 10 bits per subcarrier. 4096-QAM carries 12. CALC: 3,920 data subcarriers × 12 bits × 5/6 coding / 13.6 µs symbol (12.8 µs + 0.8 µs guard) = **2.88 Gbps per spatial stream** at 320 MHz. So 2 streams = 5.76 Gbps (V1 "5.8"), 4 streams = 11.53 Gbps (V1 "11.5"), 8 streams = 23.06 Gbps. Round 1's conclusion holds: V1's figures are 2 streams per chip.
2. **A reading that keeps every V1 number (for Francis's list, conflict 6).** Decided T2 gives the dual-chip system 8 RF chains. "Full 8×8 MIMO" can read as 8 transmit and 8 receive chains, with peak throughput on 4 spatial streams and the other chains spent on beamforming and diversity gain (V1's "+6 dB diversity gain"). That keeps 8×8, 5.8 Gbps and 11.5 Gbps as written. Proposed only; the conflict stays on Francis's list.

---

## 2. Wi-Fi hop: latency and jitter budget (PROPOSED)

Case: one 128-byte game packet uplink, gaming band on 5/6 GHz, Killer Prioritization active, heavy download on the other band (V1's load case).

### 2.1 Uncontended budget
| Step | Figure | Basis |
|---|---|---|
| Host queue (Killer Prioritization puts the packet at the head) | ≤10 µs | EST |
| SoC to S1 over FOveros 2.0 | ≤1 µs | EST |
| Channel access, AIFS for voice class | 34 µs | CALC: SIFS 16 µs + 2 × 9 µs slot (802.11 OFDM timing and default EDCA voice parameters, not re-read here) |
| Random backoff, 0–3 slots | 0–27 µs | CALC: CWmin 3 × 9 µs |
| PPDU: preamble + one data symbol | 60–80 µs | EST (one 13.6 µs symbol carries the packet; preamble dominates) |
| SIFS + Block Ack | ~60 µs | EST |
| **Total** | **~0.17–0.24 ms** | CALC sum |

### 2.2 Under load (proposed figures for the Wi-Fi hop only)
| Percentile | Figure |
|---|---|
| p50 | ≤0.25 ms |
| p95 | ≤0.6 ms |
| p99 | ≤1.0 ms |
| p99.9 | ≤2.0 ms |
| Jitter (p99 − p50) | ≤0.75 ms |

How the tail is held (Wi-Fi 8 features, decided standard; feature list from [Wi-Fi 8, Wikipedia](https://en.wikipedia.org/wiki/Wi-Fi_8)):
- **High Priority EDCA and TXOP Preemption.** Without preemption the gaming packet can wait behind another station's transmit opportunity of several milliseconds. With preemption the wait drops to EST ≤0.3 ms.
- **Coordinated restricted TWT (Co-RTWT).** A reserved service period every 1 ms for latency traffic caps the access wait at 1 ms even when nearby networks are busy (CALC: worst case = period).
- **Multi-link duplicates across both S1 chips.** The game packet goes out on two links in two bands. If each link misses a 2 ms deadline 1% of the time, both miss it 0.01% of the time (CALC, assumes independent links).
- Wi-Fi 8's stated aim is to "reduce latency by 25% for the 95th percentile" against Wi-Fi 7 (same source). The p95 figure above assumes that gain.

Relation to V1: V1's "~8ms latency" for the gaming band and "<30ms" gaming latency are end-to-end and include the internet path. The hop budget above sits inside them; no V1 figure changes.

Must come true: the access point supports Wi-Fi 8 Co-RTWT and TXOP Preemption. Against a Wi-Fi 7 router, Co-RTWT falls back to Wi-Fi 7 restricted TWT (EST p99 ≤2 ms).

---

## 3. Bluetooth: "Low-Latency LE 2.0" (PROPOSED; flags a V1 spec improvement)

Source for the new intervals: Bluetooth Core 6.2 Shorter Connection Intervals run "375 µs to 4.0 s" in 125 µs steps, report rates "exceeding 2 kHz" are possible over a secure connection, and LE gaming accessories have typically been limited to "roughly 125 Hz" ([Nordic, What's new in Bluetooth Core 6.2](https://devzone.nordicsemi.com/nordic/nordic-blog/b/blog/posts/whats-new-in-bluetooth-core-6-2-an-overview)).

- **Controller interval: 500 µs (2 kHz).** V1 reserves "1 ms of guaranteed timeslot access every 7.5 ms". V2 replaces that with a ~0.3 ms connection event every 0.5 ms. **V1 spec change: flagged for Francis.**
- Controller button-to-host: interval wait 0–500 µs + air event ~0.3 ms (EST: LE 2M PHY, ~30-byte packet ~120 µs + 150 µs inter-frame space + empty acknowledgement) + S1 to host ≤1 µs → **p50 ≤0.55 ms, max ≤0.8 ms** (CALC on EST). The device's own key scan sits outside, as in the IO-7 ruling.
- Controller round trip (input, host, haptic or LED response): **≤2 ms**, against V1's "<8ms" (CALC: two events plus host time).
- Jitter: ≤0.5 ms (one interval).
- Headset audio: isochronous LC3 path stays; V1's <20 ms render latency is kept.
- Coexistence: Wi-Fi 8 adds In-Device Coexistence with Bluetooth (same Wikipedia source). V1 Layer 3 already moves Wi-Fi off 2.4 GHz during gaming, so the 2 kHz controller sees an uncontended band.
- Power: EST ≤25 mW for the 2 kHz controller link, inside V1's "~120 mW (low-latency mode)". HWTD grants the 2 kHz mode only while a Killer-prioritised game runs (V1's game-mode trigger); otherwise V1's power-saving default applies.

---

## 4. 5G: air-interface latency (PROPOSED detail)

- Slot lengths from 5G NR numerology (3GPP, not re-read here): 30 kHz subcarrier spacing in Sub-6 gives a 0.5 ms slot; 120 kHz in mmWave gives a 0.125 ms slot.
- With configured uplink grants (no scheduling-request round trip): air one-way EST **1–2 ms** on Sub-6 and **0.3–0.6 ms** on mmWave.
- Jitter EST ≤1 ms on Sub-6, ≤0.25 ms on mmWave.
- V1's "up to ~300 Mbps in real-world conditions" on Sub-6 is unchanged. Carrier aggregation within one operator (round 1, S1-6).

---

## 5. SONAR timing (PROPOSED; supports V1's ~3 m, 0.5 m vs 2.5 m and <10 mW)

| Item | Figure | Basis |
|---|---|---|
| Wavelength at 5.5 / 6.5 GHz | 5.45 / 4.62 cm | CALC: c / f |
| Doppler from a 1 m/s walk | 36.7 Hz (5.5 GHz), 43.3 Hz (6.5 GHz) | CALC: 2v / λ |
| Range resolution at 320 MHz | 0.47 m | CALC: c / 2B. Supports V1's "0.5m away (close) or 2.5m away (far)" |
| Sounding rate | 100 Hz on the 5 GHz band | Unaliased Doppler to ±50 Hz, so walking up to 1.36 m/s (CALC); faster motion still shows as aliased motion energy |
| Sounding airtime | ~0.8% | CALC: 100 Hz × ~80 µs per sounding (EST) |
| Window | 200 ms | velocity resolution 0.14 m/s (CALC: λ / 2T) |
| Approach-to-wake | ≤250 ms | CALC: 200 ms window + ≤10 ms LPNPU inference (EST) + margin |
| Feature frame to the 06E LPNPU | ~1 kB per 100 ms | EST (round 1) |
| Power | <10 mW LPNPU (GIVEN) + ≤5 mW front end (EST) | |

Wi-Fi 8's Enhanced Long Range format is not used for SONAR; SONAR stays a close-range sensor as V1 frames it.

---

## 6. Power summary (EST unless GIVEN)

| State | Figure |
|---|---|
| Idle, both chips, beacons only | ≤20 mW (round 1) |
| SONAR on | +≤5 mW front end; LPNPU <10 mW (GIVEN) |
| Gaming: Co-RTWT link + 2 kHz controller | ~0.3–0.5 W |
| Full dual-chip Wi-Fi | ~800–1200 mW (GIVEN); 5 Gbps upload ~0.55 W with array gain + Doherty + DPD (decided T2 simulation) |

---

## 7. Questions for the coordinator (round 3)

1. Bluetooth 2 kHz controller mode changes V1's "1 ms every 7.5 ms" slot and beats "<8ms". Put it on Francis's list as an improvement to a V1 spec?
2. The 8-chain reading of "8×8 MIMO" (§1.2) keeps all V1 numbers. Offer it to Francis as the resolution for conflict 6?
3. The Wi-Fi hop percentiles are estimates. ns-3 has 802.11be models; should round 4 simulate them?
