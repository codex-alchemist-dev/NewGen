# Killer S1 Tile V2: start here (summary for Francis)

This page sums up `NOTES.md` (round 1, S1-1 to S1-6), `ROUND-3.md` (latency and jitter budgets), `ROUND-4.md` (ns-3 hop latency, idle push), `ROUND-5.md` (Wi-Fi 7 tricks) and `ROUND-6.md` (client-only levers, real PPDU lengths, several gamers). Every V2 item is PROPOSED and adds to V1; none changes the tile's point. Where an open question did not need a node decision, the default taken here is marked **(default)**.

## What V1 says (kept as is)
- "Eight Bands. One Intelligence." Intel Killer × OPPO on 14A-E, with one or two chips, each quad-band (2× 5 GHz, 6 GHz, 2.4 GHz), 320 MHz and 4K-QAM.
- Throughput 5.8 Gbps per chip and 11.5 Gbps dual. "<30ms Gaming Latency · With Killer Engine active". Bluetooth Core 6.2 with a low-latency mode of "<8ms". 5G Sub-6 and mmWave.
- "Always-On SONAR Presence": Wi-Fi Doppler radar to ~3 m, LPNPU-driven, "<10 mW continuously".
- Decided for V2: Wi-Fi 8 (802.11bn), Doherty + DPD, and 8-chain array gain (14A-E roster T1/T2).

## The V2 headline, in figures
- **Game packet over Wi-Fi with 8 busy neighbours (ns-3):**
  - Plain Wi-Fi 7: p99 2.8 ms.
  - Killer duplication across two links plus the router's short game backoff: p99 0.81 ms.
  - Adding a router-enforced A-MPDU cap: ROUND6_HEADLINE.
  - V1's "<30 ms under load" holds with margin in every marked-game case.
- **Bluetooth controller at 2 kHz:** ≤0.8 ms from button to host, against V1's "<8ms".
- **SONAR ≤0.3 mW in idle** (V1 <10 mW). It detects an approach in ≤0.75 s and the display wakes before a person arrives from 3 m.
- **Idle:** chip 1 draws ≈0.5 mW when you're away and ≈1.3 mW when you're present. Chip 2 is power-cut and back in 10–50 ms.

## Technologies
| Item | What it is | Key figures |
|---|---|---|
| S1-1 dual radio cores | One or two chips, each its own failover path | 2.88 Gbps per stream; V1's 5.8/11.5 Gbps = 2/4 streams |
| Wi-Fi hop budget | p50/p95/p99/p99.9 targets, checked in ns-3 | targets ≤0.25 / 0.6 / 1.0 / 2.0 ms |
| Tick Lock (round 5) | Duplicate game packets on two MLO links while HWTD sees a game. Uses the AP's restricted TWT or short-VO profile when offered. | ≈4.7 mW, 1.6% airtime |
| ROUND-6 client levers | Real 5.5 ms PPDUs, several gamers, UL OFDMA, EMLSR/NSTR, puncture-aware pick, pre-send | see `ROUND-6.md` |
| Low-Latency LE 2.0 | Bluetooth 6.2 Shorter Connection Intervals at 0.5 ms | ≤0.8 ms button to host; ≤25 mW |
| 5G air latency | Configured grants | 1–2 ms Sub-6, 0.3–0.6 ms mmWave |
| SONAR timing | 100 Hz sounding when needed; 10 Hz when present, 2 Hz when absent | 0.47 m range resolution; ≤250 ms approach-to-wake when active |
| Idle push | Deep TWT and listen interval, Bluetooth sniff, SONAR tied to HWTD presence | chip 1 ≤1.5 mW; chip 2 ~0 |
| S1-5 gaming-band failover | MLO link move | ≤4 ms |
| S1-6 carrier aggregation | Within one operator | up to 3 carriers |

## Defaults taken (PROPOSED, so the work can go on)
- **"8×8 MIMO" reading (default):** 8 RF chains with 4 spatial streams. This keeps every V1 number (8×8, 5.8 and 11.5 Gbps) and fits decided T2.
- **SONAR inference stays on the 06E LPNPU (default),** as V1 says. The S1 front end does the sounding and a small pre-filter.
- **The hop targets are written as Wi-Fi 8 targets (default).** On Wi-Fi 7, Tick Lock with a cooperating AP meets p99 ≤1.0 ms in simulation.
- **Short VO backoff is used only when the AP advertises it (default).** The Killer never lowers its own EDCA values (certification risk, `ROUND-6.md`).
- **Short downlink A-MPDU is not used.** It gives no latency gain and halves the download.
- **Carrier aggregation within one operator (default).** The "AT&T + T-Mobile" example comes out of V2 copy.

## On Francis's morning list (not settled here)
1. **Name:** S1 (tile, Wi-Fi lines) or X1 (SKU chip rows, hub card)?
2. **"8×8 MIMO":** accept the 8-chain, 4-stream reading?
3. **Bluetooth 6.2 date:** V1 says "approved 2024"; the SIG released 6.2 in November 2025.
4. **Bluetooth slot:** replace V1's "1 ms every 7.5 ms" with 0.5 ms intervals (a V1 spec improvement)?
5. **SONAR on Core i500:** those SKUs have the LPNPU disabled.
6. **LC3 and "predictive hopping" wording:** both predate 6.2.
7. **Tick Lock:** take it as the V2 gaming feature?
