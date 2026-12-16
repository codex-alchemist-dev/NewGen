# Round 107: XB6 assumption audit (Killer S1 ↔ Klangkerne Wi-Fi 7 direct audio + head pose)

Research only; everything here is proposed. Source: round14/24, with day-budget use in rounds 19, 22 and 27. Script: `xb6_budget.py` / `.out`. Selection rule: highest-ranked item without an audit. TH1 was skipped because it is merged into tile-tech T4, which owns it.

## In short
- **The link pattern now has a shipping precedent.** Qualcomm XPAN (Snapdragon S7 Pro) streams "up to 24-bit 96kHz lossless" over micro-power Wi-Fi, both "peer-to-peer and … via home or office Wi-Fi". That is the same format the B&O wH105 page promises to Eventide devices.
- **What is still speculative is the sub-2 ms figure.** The wH105 page states it as canon, so it is not questioned here. An R-TWT study gives <3 ms average delay at a 4 ms period. Reaching 2 ms needs a ≤~1 ms service period on a dedicated peer-to-peer link, and audio that skips the OS path. That bypass is exactly what XB6's hardware queue adds.
- **Air time is trivial.** It is ~4-31 µs per 2 ms block.
- **The head-pose back-channel costs ~13-19 kb/s.** It is grounded in shipping head-tracked spatial audio and in the wH105's own IMU, which is "used for head tracking in spatial audio". V1 Sonoral still names no listener-pose input (re-grepped: 0 hits on Intel pages).
- **Verdict:** holds. Confidence goes from 0.8 to 0.85 because XPAN grounds the link itself. Value goes from 2.40 to 2.55, and the order is unchanged (still #8).

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | wH105 offers lossless 96/24 at sub-2 ms over Wi-Fi 7 (6 GHz) to Eventide | **NewGen canon** | Re-read BangOlufsen/wH105: "Lossless audio to Eventide devices over Wi-Fi 7 (6 GHz) — 96 kHz / 24-bit at sub-2 ms latency, bypassing Bluetooth. 802.11be · Wi-Fi 7 · 6 GHz · LLAC". |
| 2 | Wi-Fi lossless audio to a headset is real | **G** | Qualcomm XPAN white paper: 24-bit/96 kHz lossless, 2.4/5/6 GHz, P2P or via AP, "micro-power Wi-Fi". No latency or power figures published. |
| 3 | Payload 4.6 Mb/s; 2 ms = 192 samples/ch | **G (arithmetic)** | 96,000 × 24 × 2 = 4.608 Mb/s; 9.2 kbit per 2 ms block. |
| 4 | Sub-2 ms is reachable | **S / A** | arXiv 2402.15900: a 4 ms R-TWT period gives <3 ms average delay with dedicated SPs. 2 ms needs a ≤~1 ms period and no OS buffering. Air time is 4-31 µs at 0.3-2.4 Gb/s PHY, plus ~50-100 µs overhead (A). |
| 5 | Hardware queue Klangkerne → Killer S1 bypasses the OS | **S (design)** | Same idea as V1's "audio never waits" pipeline. Area tiny. |
| 6 | Head-pose back-channel | **G-pattern** | wH105 IMU: "Used for head tracking in spatial audio". Head-tracked spatial audio ships widely. 12.8-19.2 kb/s raw. |
| 7 | Phone saves ~0.5 Wh/day (r19) | **S** | Only with NewGen Wi-Fi headphones; zero with Bluetooth. Unchanged. |
| 8 | Extends B4 (short-range radios) | **E** | wH105 SwiftTap NFC 2.0 is supporting evidence. Unchanged. |

## Re-rank
XB6 confidence goes from 0.8 to 0.85 (reason: XPAN shows the 96/24 lossless Wi-Fi headset link ships; sub-2 ms stays S). Value 2.40 → 2.55. Rank order unchanged.

## Sources
- B&O wH105 page (NewGen site, read from repo).
- Qualcomm, "Beyond Bluetooth: new era of lossless audio (XPAN)" white paper.
- arXiv 2402.15900, R-TWT delay analysis for Wi-Fi 7.
