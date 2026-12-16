# Round 26: radio energy from the SoC side (Killer S1 RF untouched)

Research only, not V2. Everything here is **proposed**; Francis decides. Model: `radio_model.py` / `.out`.
Labels: (G) grounded/published, (A) my assumption, (S) speculative.

## V1 grep first
- **Killer SignalBoost S1** (Intel × OPPO, 14A-E):
  - Wi-Fi 7 quad-band per chip with "Full MLO".
  - Bluetooth Core 6.2.
  - "5G Sub-6 / mmWave, 4G LTE, VoLTE", Release 16+, firmware-upgradable.
  - "AI LinkBoost" and the "Killer Prioritization Engine".
  - 360° LinkBoost antennae; idle "<50 mW".
- **SONAR:** "WiFi Doppler radar · ~3m range · LPNPU-driven", "<10 mW continuous". Wake on Wi-Fi (SONAR) on every SKU.
- **Supersaver:** "media and radio blocks power-gated".
- V1 runtimes "do not model display or radio power".
- **Already proposed by this research (features, not energy):** W1 Wi-Fi 8, N1/W2 NTN, G1 GNSS, U1 UWB (rounds 9/14 and tile-tech 17-18). None is re-proposed here.

V1 gives the S1 its link intelligence (LinkBoost, prioritisation). It says nothing about **when the SoC asks the radio to work**. That is the SoC-side gap.

## Items

| ID | Item | Status | What it does |
|---|---|---|---|
| R1 | Tail-aware traffic batching | **N** (A/G basis) | HWTD and the LP Island hold deferrable background transfers (sync, telemetry, prefetch) and release them together while the radio is already awake. This avoids extra cellular RRC tails (seconds at ~0.5-1 W each). It complements AI LinkBoost, which picks the link, not the timing. |
| R2 | MLO link parking | **E** (extends V1 "Full MLO") | At low offered load the S1 keeps one link up (Wi-Fi 7 EMLSR-style) and wakes the others on demand. The Killer low-latency gaming band always keeps full MLO. Policy driven from the SoC's knowledge of what is running. |
| R3 | Uplink-aware call encoding | **Mostly covered** (V1 encoders exist) | On calls, BionzXR/MFX picks the most efficient codec the far end accepts and trims the bitrate to the link. Policy only. |

## Results (Wh saved per day; radio watts are the rounds 19-21 assumptions)

| Day | Radio Wh | R1 | R2 | R3 | All 3 | % of day |
|---|---|---|---|---|---|---|
| Phone typical | 1.82 | 0.23 | 0.25 | 0 | **0.47** | 3.7 % |
| Phone heavy | 2.80 | 0.28 | 0.26 | 0 | **0.54** | 1.9 % |
| 594H work day | 2.80 | 0.13 | 0.51 | 0.11 | **0.75** | 1.2 % |
| 594H heavy day | 3.40 | 0.15 | 0.58 | 0.15 | **0.88** | 1.0 % |
| X9 battery day | 2.10 | 0.10 | 0.39 | 0.08 | **0.57** | 0.6 % |

**Standby, shown separately and not counted:**
- Assume 12 cellular background wakes per hour, each with a ~2 s tail at ~0.6 W (A). That averages ~4 mW, about **21 % of the round 7 phone standby floor** (18.9 mW).
- R1 batching to 3 wakes per hour saves ~3 mW. That is small in Wh (0.05 Wh/day) but a large share of standby: on 18.5 Wh it moves pure standby from ~810 h (18.9 + 4 mW) to ~930 h (18.9 + 1 mW).
- Recommendation: include R1 in the PH1 standby story.

## What it says
1. **Radios are small next to display and memory.** All three items save 0.6-3.7 % of the day, against ~3-7 % for display (round 24) and up to 25 % for memory (rounds 20-21).
2. **The phone gains most** because cellular tails are expensive and the phone is on cellular more. On laptops R2 (link parking) carries it.
3. **R1 matters most in standby, not in the day total.** Its value is standby hours (~+15 %), a headline V1 already leads with (Supersaver ~370 h at 0.05 W).

## Trade-offs, up front
- **R1** delays background data by up to the batching window (seconds to minutes). Messages and calls must bypass it (push-priority classes). It needs an app/OS contract for "deferrable".
- **R2** adds link wake latency (sub-millisecond to a few ms for EMLSR-style switching). The Killer gaming path stays exempt, so V1's "<30ms gaming latency" claim is untouched.
- **R3** is policy on existing encoders. It is only worth a line, not a tile.
- No item needs new silicon beyond small HWTD/LP Island queue logic.

Basis: RRC tail-energy studies (TailEnder-class, G), Wi-Fi 7 EMLSR (IEEE 802.11be, G); all savings fractions are (A).

> **Update (round 118):** Android Doze already batches network access, syncs and jobs into maintenance windows, so R1's ~3 mW (measured against unbatched wakes) is an upper bound. R1 is reframed as a Killer S1 → HWTD "radio already awake" hint that piggybacks deferred work on existing tails. Confidence 0.7 -> 0.6. See round118/123.
