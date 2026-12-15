# Killer SignalBoost S1 (Intel 14A-E, with OPPO): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "Eight Bands. One Intelligence."
- "Intel Killer's gaming network intelligence meets OPPO Semiconductor's signal engineering expertise in a single integrated tile."
- Badges: "WiFi 7 (802.11be)", "Bluetooth Core 6.2", "5G mmWave + Sub-6", "SONAR Presence", "8 WiFi Bands", "11.5 Gbps Combined", "360° LinkBoost Coverage", "<30ms Gaming Latency"
- "The Wireless Foundation of Eventide"
- Tagline: "Whether you're competing in esports, uploading 4K video files, working remotely on 5G, or simply expecting your device to sense your presence and wake"

## Kept decisions
- 2 Killer S1 per X9. (V1 has one S1 on Standard, two on X500.) Kept.
- OPPO is a NewGen member. Lineage line can name OPPO (member list in project memory).

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| K1 | "8 WiFi bands" dual chip | KEEP | 4 per chip × 2 = 8. Arithmetic OK |
| K2 | "11.5 Gbps dual", "5.8 Gbps single" | KEEP (S) | 2 × 5.8 = 11.6, so 11.5 is fine after overhead |
| K3 | "WiFi 5 approved channels" on 5 GHz; "WiFi-6 band" on 6 GHz; "WLAN-6 standard" | PROPOSED (awaiting Francis) | Garbled. 5 GHz and 6 GHz are the bands. Drop the "WiFi-5/WiFi-6 band" wording |
| K4 | "Bluetooth Core 6.2 (approved 2024)" | PROPOSED (awaiting Francis) | BT 6.2 was adopted in late 2025 per the Bluetooth SIG release. Correct the year |
| K5 | "LC3 ... Bluetooth 6.2's new mandatory codec" | FLAG | LC3 came with LE Audio in Bluetooth 5.2. It is not new in 6.2. Fix |
| K6 | "BT LE min latency 2–4 ms vs ~7.5 ms" | PROPOSED (awaiting Francis) | Unsourced. Mark S with the test |
| K7 | "Low-Latency LE (LLL)" profile; "−35% RX power" | PROPOSED (awaiting Francis) | Could not confirm the LLL name in the 6.2 release notes. Verify before publishing |
| K8 | "Bluetooth hops ... 1600 times per second" | KEEP | BT classic hop rate. Correct for BR/EDR |
| K9 | "40 channels 2402–2480 MHz" | PROPOSED (awaiting Francis) | BR/EDR uses 79 channels, LE uses 40. Say which |
| K10 | "~30 ms gaming latency" vs "<30 ms" | KEEP (S) | |
| K11 | "+25% TX power ... 115 m" | KEEP (S) | Check regulatory EIRP limits per region before any page claims range |
| K12 | "OPPO Reno13 (2024) X1 SignalBoost chip" | PROPOSED (awaiting Francis) | Verify the product and chip name before publishing. Reads as a real product claim |
| K13 | "AT&T + T-Mobile roaming integration" carrier aggregation | PROPOSED (awaiting Francis) | Confusing and possibly wrong. Remove |
| K14 | "SONAR ~3 m, Doppler, <10 mW on LPNPU" | KEEP (S) | Conflicts with LPNPU's "<1.4 W" tile figure. Both fine if SONAR is a sub-block. Say so |
| K15 | "Intel's 15+ years" vs "over a decade" | PROPOSED (awaiting Francis) | Pick one |
| K16 | "Killer Prioritization ... ~30 ms" under load | KEEP (S) | |
| K17 | "Power Draw (Active WiFi 7) ~800–1200 mW" | KEEP (S) | |
| K18 | "Mesh 3–5 devices deep", "<100 ms coordination" | KEEP (S) | |

## Surpass list
1. Dual-chip 8-band MLO with dedicated gaming band (G as WiFi 7 MLO; S for this implementation). Lineage: Killer (Intel) and OPPO.
2. Presence radar from WiFi Doppler (S). Precedent: WiFi sensing research exists (G as research). Keep the privacy line: no camera, no audio.
3. Two-chip failover and +6 dB diversity (S).
4. Lineage: OPPO's signal-source changer (V1 claim, verify, see K12).

## V1 verbatim additions (audit item 4)
- Band plan per chip: "2× 5 GHz, 1× 2.4 GHz, 1× 6 GHz"; dual chip "8 total".
- "320 MHz Channel Width: Up from WiFi 6E's 160 MHz max, doubling available spectrum per band."
- "4K-QAM Modulation: Higher modulation density (vs WiFi 6E's 1024-QAM) packs more data per symbol, reaching 5.8 Gbps per chip theoretical maximum."
- Codecs: "aptX Lossless: Qualcomm's truly lossless codec, ~350 kbps."; "LDAC: Sony's high-resolution codec, up to 990 kbps (vs. SBC baseline 128–345 kbps). Supports Hi-Res Audio (up to 32-bit/96 kHz)."; "SBC (Baseline): Classic Sub-band Coding, 128–345 kbps."
- "5G Sub-6 GHz: Nationwide coverage (up to ~300 Mbps in real-world conditions)."
