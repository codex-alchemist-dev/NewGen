# Killer SignalBoost S1: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/KillerS1/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `killers1`. Dossier: [11-KillerS1](../dossiers/11-KillerS1.md).

## Specs on `Tile/KillerS1` (verbatim)

**Eyebrow / headline** (Tile/KillerS1): "Wireless · Killer SignalBoost S1 · Intel × OPPO · Intel 14A-E" — "Eight Bands. One Intelligence."

| Field | V1 value (verbatim) |
|---|---|
| Bands | 2× 5 GHz, 1× 2.4 GHz, 1× 6 GHz |
| Max Throughput | 5.8 Gbps |
| Antennas | 1× 360° LinkBoost |
| Use Case | Mobile, productivity |
| Bands | 4× 5 GHz, 2× 2.4 GHz, 2× 6 GHz |
| Max Throughput | 11.5 Gbps |
| Antennas | 2× 360° LinkBoost |
| Use Case | Gaming, content creation |
| MIMO Streams | Full 8×8 MIMO capacity |
| Signal Resilience | +6 dB diversity gain |
| Dead Zone Mitigation | 2× antenna coverage |
| Failover | One chip failure ≠ total loss |
| Gaming Band | Chip 1, dedicated 5/6 GHz |
| Bulk Downloads | Chip 2, all 8 bands |
| Aggregation | DoubleShot Pro active |
| Isolation | No cross-chip interference |

| Feature | Bluetooth 5.4 | Bluetooth 6.2 |
|---|---|---|
| LE Min Latency | ~7.5 ms | 2–4 ms |
| LE Max PHY | 2 Mbps | 2 Mbps (same, but optimized framing) |
| Isochronous Streams | Basic LE CIS/BIS | Enhanced CIS, multi-stream coordination |
| Power Efficiency (LE) | Baseline | −35% RX power in LE mode |
| Gaming Latency Modes | N/A | Low-Latency LE (LLL) standard profile |
| BT/WiFi Coexistence | Reactive only | Predictive frequency hopping, MIC avoidance |

| Category | Specification | Details |
|---|---|---|
| WiFi Standard | WiFi 7 (802.11be) · Quad-band per chip |  |
| Bands (Single Chip) | 2× 5 GHz, 1× 2.4 GHz, 1× 6 GHz WLAN |  |
| Max Bands (Dual Chip) | 8 total: 4× 5 GHz, 2× 2.4 GHz, 2× 6 GHz |  |
| Channel Width | 320 MHz (5/6 GHz), 80/160 MHz (legacy) |  |
| Modulation | 4K-QAM (4096), EHT |  |
| Max Throughput (Single) | 5.8 Gbps |  |
| Max Throughput (Dual) | 11.5 Gbps |  |
| Multi-Link Operation | Full MLO · simultaneous band aggregation |  |
| MIMO | 8×8 capable per 2× chip configuration |  |
| Killer Prioritization | Packet-level gaming traffic classification |  |
| AI LinkBoost | Dynamic band/channel switching · +25% TX power |  |
| Coverage (TX) | 115 m effective (with 360° LinkBoost antenna) |  |

*Table continues (22 more rows).*

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| INTEL KILLER | WiFi Standard | WiFi 7 (802.11be) · Quad-band per chip |
| INTEL KILLER | Max Configuration | 2× S1 — 8 total bands |
| INTEL KILLER | Max Throughput | Up to 11.5 Gbps combined |
| INTEL KILLER | Cellular | 5G Sub-6 + mmWave · 4G LTE · VoLTE |
| INTEL KILLER | Bluetooth | Bluetooth Core 6.2 |
| INTEL KILLER | SONAR Presence | WiFi-signal proximity detection · LPNPU-powered |
| INTEL KILLER | Process | Intel 14A-E |
| Wireless · Intel × OPPO/BBK · 14A-E | WiFi bands (2× chip) | 8 |
| Wireless · Intel × OPPO/BBK · 14A-E | WiFi Generation | 7 |
| Wireless · Intel × OPPO/BBK · 14A-E | LinkBoost Antenna | 360° |

## Catalog entry `killers1` (verbatim)

- **Name:** Killer SignalBoost S1 · **Codename:** Killer™ S1 Wireless · **Category:** Wireless
- **Node:** Intel 14A-E
- **Tagline:** "Eight bands. One intelligence."
- **Short:** "Intel × OPPO co-engineered Wi-Fi 7 / Bluetooth / cellular tile with adaptive multi-band arbitration."
- "Drives Intel® Killer™ Wi-Fi 7 (802.11be) across up to two X1 chips, quad-band each, for eight total simultaneous bands."
- "Bluetooth Core 6.2 and 5G Sub-6/mmWave cellular share the same tile and antenna-steering logic."
- "Powers SONAR — Wake-on-Wi-Fi presence sensing that detects a user approaching before they touch the device."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Wi-Fi"**.
- NUMBERS-TABLE row **"Bluetooth"**.
- CROSS-CHECKS "Killer chip" (S1 vs catalog "two X1 chips"); PARTNER-CHECKS (Rivet, Zeku)
