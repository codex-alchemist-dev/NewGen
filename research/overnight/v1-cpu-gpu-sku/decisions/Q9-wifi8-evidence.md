# TOP-10 #9 · Wi-Fi 7 or Wi-Fi 8 in a 2028 product? Evidence brief

Research only (V1 analysis, not V2). No ruling. Sources: `Tile/KillerS1/`, the 99 SKU pages with a Killer tile, skus/connectivity-vs-real.md (CN-1..5, R39). Related: Q65, missing-tiles C9 (sibling research folder).

## 1. The short version

All 99 Killer-equipped SKUs launch in 2028 on **Wi-Fi 7 (802.11be) and Bluetooth Core 6.2**. In the real timeline, Wi-Fi 8 (802.11bn) certification is scheduled for Jan 2028 with client chips already announced, and Bluetooth 6.3 shipped in May 2026 (R39). Wi-Fi 8 is a **reliability and latency** generation, not a peak-speed one, and Killer S1's own feature list already aims at those goals.

## 2. What V1 says (Killer S1 tile page, verbatim)

- "combines quad-band WiFi 7 per chip with advanced Bluetooth Core 6.2"
- "WiFi 7 (802.11be) & Multi-Link Operation" · "Why MLO Matters for Gaming" · "320 MHz Channel Width: Up from WiFi 6E's 160 MHz max"
- "Dual chips = 8 total bands available to MLO scheduler"; DoubleShot Pro "combines both WiFi 7 chips' bandwidth for non-gaming downloads, then instantly segregates back to single-chip operation for gaming"
- "AI LinkBoost: Machine-learning-driven band and channel switching predicts interference and pre-emptively changes frequency allocation 200ms be[fore]…"
- "Cloud Game Signal Algorithm: Specialized latency prediction and bandwidth allocation for cloud gaming"
- SKU pages: "WiFi Specification: Intel® Killer™ Wi-Fi 7 (802.11be) — via Killer SignalBoost S1"; launch dates Q2 or Q4 2028.

## 3. Real timeline (from R39, plus a fresh check)

| Item | Status |
|---|---|
| Wi-Fi 8 (IEEE 802.11bn, "Ultra High Reliability") | Wi-Fi Alliance certification scheduled Jan 2028; client silicon announced (e.g. Qualcomm FastConnect 8800) for products from end 2026 |
| What Wi-Fi 8 adds | Multi-AP coordination (coordinated beamforming, spatial reuse, scheduling), seamless roaming, lower and more predictable latency; same 2.4/5/6 GHz bands and roughly Wi-Fi 7's peak rate |
| Bluetooth Core | 6.2 superseded by 6.3 (May 2026) |
| Cellular | 5G is right for 2028; first 6G release freezes Mar 2029 (CN-3, Backed) |

## 4. Readings V1 supports

1. **Killer S1 is already a Wi-Fi 8-style product** (Backed with a reading). AI LinkBoost (predictive band/channel switching), gaming latency control and dual-chip band segregation are the same goals Wi-Fi 8 standardises (reliability, predictable latency, interference handling). Moving S1 to 802.11bn turns those Killer features into standard-backed ones.
2. **Wi-Fi 7 as a deliberate choice** (Backed with a reading). Shipping certified Wi-Fi 7 in early 2028 avoids a brand-new standard; MLO and 320 MHz are V1's stated reasons. But real laptops and phones launching alongside it will carry Wi-Fi 8.
3. **Dual Killer chips map onto Wi-Fi 8 multi-link ideas** (Extend). V1's two-radio phone and Xeon parts ("8 bands", "phone appears as two devices") are a client-side version of the coordination Wi-Fi 8 brings to access points.

## 5. Points that need a call

- Wi-Fi 7 or Wi-Fi 8 on the Killer S1 line (99 SKUs).
- Bluetooth 6.2, 6.3, or "latest at launch".
- If Wi-Fi 8: does "quad-band per chip" stay (Wi-Fi 8 uses the same 2.4/5/6 GHz bands), and does the 320 MHz line stay as the headline or give way to reliability/latency wording?

## 6. Ways to settle it (options, not a ruling)

| Option | What it means |
|---|---|
| **A. Wi-Fi 8 + BT 6.3** | Killer S1 moves to 802.11bn; AI LinkBoost and gaming latency become "on top of Wi-Fi 8 UHR". Matches real 2028 parts. |
| **B. Wi-Fi 7, explained** | Keep 802.11be; say why (certified, mature, MLO). One generation behind real 2028 flagships. |
| **C. Split by tier** | Wi-Fi 8 on Xeon / Core Ultra / Atom Ultra DX; Wi-Fi 7 on value tiers. Mirrors how real vendors stage a new standard. |

## 7. Sources

- [IEEE 802.11bn (Wikipedia)](https://en.wikipedia.org/wiki/IEEE_802.11bn)
- [Qualcomm: Wi-Fi 8, advancing wireless through ultra high reliability](https://www.qualcomm.com/news/onq/2025/07/wi-fi-8-advancing-wireless-through-ultra-high-reliability)
- [What Will Wi-Fi 8 Be? A Primer on IEEE 802.11bn (arXiv)](https://arxiv.org/pdf/2303.10442)
- [Tutorial on 802.11bn Multi-AP Coordination (arXiv)](https://arxiv.org/pdf/2606.13759)
- Earlier sources for certification date, FastConnect 8800 and BT 6.3: REAL-WORLD-CHECKS.md R39.
