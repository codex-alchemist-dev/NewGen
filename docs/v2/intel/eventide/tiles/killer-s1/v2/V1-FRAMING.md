# Killer SignalBoost S1: V1 framing, verbatim

Read in full on Dec 18 2026 for the per-tile V2 thread. This is the reading the V2 work builds on. Quotes are exact; where V1 pages disagree with each other, both readings are quoted and the conflict is listed at the end.

Sources: `Intel/Eventide/Tile/KillerS1/index.html` (tile page), `Intel/Eventide/index.html` (hub), `Intel/Eventide/Tile/LPNPU/index.html`, `Intel/Eventide/Technology/ThreadDirector/index.html`, `Intel/Eventide/Family/{Atom500,AtomUltra500}/index.html`, `Intel/Eventide/SKU/*/index.html` (107 pages).

## Tile page: identity and hero
- Eyebrow: "Wireless · Killer SignalBoost S1 · Intel × OPPO · Intel 14A-E"
- Hero: "Eight Bands. One Intelligence."
- Lede: "Intel Killer's gaming network intelligence meets OPPO Semiconductor's signal engineering expertise in a single integrated tile. The Killer SignalBoost S1 combines quad-band WiFi 7 per chip with advanced Bluetooth Core 6.2 dual-mode operation, 5G Sub-6 and mmWave support, and SONAR presence detection — delivering network performance optimized for competitive gaming, content creation, and always-on wireless scenarios."
- Badges: "Intel × OPPO", "BBK Electronics", "WiFi 7 (802.11be)", "Bluetooth Core 6.2", "5G mmWave + Sub-6", "SONAR Presence", "Intel 14A-E".
- Stat row: "8 · WiFi Bands · 2× chip configuration"; "11.5 · Gbps Combined · Max throughput (dual)"; "360° · LinkBoost Coverage · Antenna integration"; "<30ms · Gaming Latency · With Killer Engine active".

## Intel Killer: Gaming Network Intelligence
- "Intel's Killer networking engine has served competitive gamers for over a decade, delivering packet-level prioritization that distinguishes gaming traffic from background network noise."
- "Killer Prioritization Engine: Hardware-level packet classification detects gaming traffic patterns (UDP port ranges, latency-sensitive protocols) and elevates them in the transmission queue, ensuring gaming packets arrive ahead of bulk downloads."
- "Killer Intelligence Engine: Real-time network environment analysis monitors signal strength, interference, channel utilization, and access point capabilities. Smart AP Selection dynamically switches to the strongest, least congested access point available."
- "DoubleShot Pro: Simultaneous multi-adapter throughput aggregation. When configured with 2× S1 chips, DoubleShot Pro combines both WiFi 7 chips' bandwidth for non-gaming downloads, then instantly segregates back to single-chip operation for gaming latency prioritization."
- "What this means: Gaming latency remains consistently ~30ms even when heavy downloads run concurrently. Compare this to standard WiFi without Killer Engine: latency spikes to 80–160ms under load."

## OPPO SignalBoost: Hardware Signal Excellence
- "OPPO Semiconductor's Reno13 series (2024) introduced the X1 SignalBoost chip, proving that hardware-level signal optimization can dramatically improve real-world WiFi and cellular performance."
- "Dynamic Signal Source Changer: The X1 chip dynamically selects transmission sources (MIMO antenna combinations, frequency bands) in real-time based on environmental conditions…"
- "+25% TX Power Boost: Legitimate power amplification increases transmit power, extending effective coverage to 115 meters in ideal conditions — 40% beyond standard WiFi 6E."
- "AI LinkBoost: Machine-learning-driven band and channel switching predicts interference and pre-emptively changes frequency allocation 200ms before congestion occurs."
- "Cloud Game Signal Algorithm: Specialized latency prediction and bandwidth allocation for cloud gaming (GeForce NOW, PlayStation Plus Premium) — maintains 1-bar gameplay without stuttering."
- "The S1 re-engineers these OPPO innovations for Intel's 14A-E Eventide APU package, embedding the same RF engineering discipline into the modem and antenna co-design."

## OPPO S1 lineage (real OPPO chips, researched Dec 18 2026)
V1 frames the tile as "Intel × OPPO" with the badge "BBK Electronics", and its OPPO section rests on OPPO's own connectivity silicon. The real line it builds on:

| Year | OPPO chip | Shipped in | What it does (as published) |
|---|---|---|---|
| Dec 2021 | MariSilicon X | Find X5 Pro | OPPO's first self-developed chip: imaging NPU ([TechCrunch](https://techcrunch.com/2021/12/14/oppos-first-self-developed-chip-is-all-about-imaging-performance/)) |
| Dec 2022 | MariSilicon Y | (announced at INNO DAY 2022) | Bluetooth audio SoC on TSMC N6RF; 12 Mb/s with OPPO's URLC codec; 24-bit/192 kHz audio; on-chip NPU ([Notebookcheck](https://www.notebookcheck.net/OPPO-MariSilicon-Y-unveiled-as-a-first-gen-audio-SoC-backed-to-transcend-current-Bluetooth-features-and-functions.674555.0.html)) |
| Nov 2024 | **SignalBoost X1** | Reno13 series, Find X8 | Self-developed connectivity chip: "smooth performance even in low-signal environments", play with "just one bar"; +25% Wi-Fi transmit power, coverage up to 115 m, with AI LinkBoost and Wi-Fi positioning ([Gizmochina](https://www.gizmochina.com/2024/11/21/oppo-reno-13-series-equip-custom-networking-chip-x1-reportedly-can-play-smoothly-with-one-bar-of-signal/); [VARINDIA](https://varindia.com/news/Power-Meets-Play:-OPPO-Reno13%E2%80%99s-Dual-Chip-Advantage)) |
| Oct 2025 | **Shanhai communication enhancement chip** (山海通信增强芯片) | Find X9 series | Connects six antenna sensing units for "antenna-level" signal sensing (claimed first); −58% signal attenuation; Wi-Fi gaming in weak signal: directional signal up to +200%, average latency −35%; Bluetooth to 400 m; paired with the "Shanhai signal map" AI network selection, +42.3% accuracy ([NetEase, OPPO launch coverage](https://www.163.com/dy/article/KAS5R89G051191D6.html)) |

The Find X9 itself: Wi-Fi 7 with 320 MHz at 6 GHz, 2×2 MIMO, Bluetooth 6.0, 5G NR ([OPPO Find X9 specs](https://www.oppo.com/en/smartphones/series-find/find-x9/specs/)). Search found no OPPO product published as "S1"; in Eventide the S1 is the next chip of this line, built with Intel for a laptop package.

What the OPPO line contributes to the tile, by V1's own wording: hardware signal strength in weak coverage ("1-bar gameplay"), antenna and band source selection ("Dynamic Signal Source Changer"), transmit power ("+25% TX Power Boost", "115 meters"), predictive band and channel switching ("AI LinkBoost"), and cloud-game signal handling. The latest Bluetooth (Core 6.3, released 6 May 2026, [Bluetooth SIG](https://www.bluetooth.com/de/blog/just-released-bluetooth-core-6-3/)) and the cellular modem ("5G Sub-6 and mmWave", "firmware updates for new 5G standards (e.g., 5G Advanced)") sit on the same tile.

## Wi-Fi 7 and MLO
- "WiFi 7's marquee feature — Multi-Link Operation (MLO) — allows a single device to simultaneously use multiple frequency bands and channels without losing connection. This is the foundation of Killer SignalBoost S1's performance"
- "Low-Latency Gaming Band: One band (e.g., 5 GHz or 6 GHz, less congested) dedicated to UDP gaming traffic. Single-path, minimal hops, ~8ms latency. Killer Engine steers gaming packets here exclusively."
- "High-Throughput Band: Another band simultaneously carrying bulk downloads, streaming, background OS tasks."
- Per chip: "320 MHz Channel Width", "4K-QAM Modulation … reaching 5.8 Gbps per chip theoretical maximum", "EHT (Extremely High Throughput)", "Quad-Band Per Chip: Each S1 chip: 2× 5 GHz, 1× 2.4 GHz, 1× 6 GHz (WLAN-6 standard). Dual chips = 8 total bands available to MLO scheduler."

## Bluetooth Core 6.2
- "Bluetooth Core 6.2 (approved 2024) introduces significant latency reductions, enhanced power efficiency, and a new isochronous stream architecture…"
- "…enabling simultaneous multi-device connectivity without interference — a first for mobile APUs."
- Table vs 5.4: "LE Min Latency ~7.5 ms → 2–4 ms"; "Power Efficiency (LE) −35% RX power in LE mode"; "Gaming Latency Modes: Low-Latency LE (LLL) standard profile"; "BT/WiFi Coexistence: Predictive frequency hopping, MIC avoidance".
- Coexistence: "Time-Domain Multiplexing … Average latency overhead: <2ms."; "Predictive Hopping: Bluetooth 6.2's new 'Adaptive Channel Map'…".
- "Controller Latency Target: <8ms round-trip for gaming controller input (button press → signal sent). BT 5.4: 15–25ms baseline."
- "Headset Latency Target: <20ms audio render latency … Supports aptX Low Latency HD, LDAC, and the new LC3 codec at sub-20ms render delay."
- "…enable LLL mode and pre-allocate 1 ms of guaranteed timeslot access every 7.5 ms for controller input."
- "Power-Saving Default: When no game is active, Bluetooth reverts to standard LE power-saving mode (−35% RX power vs. LLL sustained mode)."
- Three-layer coexistence: "Layer 1 — Frequency Hopping: Bluetooth hops across 40 channels … 1600 times per second."; "Layer 2 — Dynamic Spectrum Sensing"; "Layer 3 — Band Offload to 5/6 GHz … Bluetooth controller on 2.4 GHz undisturbed, gaming data on 6 GHz."
- Codecs: "aptX Lossless … ~350 kbps", "LDAC … up to 990 kbps", "LC3 … Bluetooth 6.2's new mandatory codec", "SBC (Baseline)".
- Mesh: "<100ms coordination latency"; "A 'pause game' command broadcasts … (~5–10ms propagation)"; "time-locked to within 2ms"; "extending mesh range to 3–5 devices deep."

## Dual chip
- "Higher-tier Eventide X500 systems ship with 2× S1 chips, unlocking full spatial diversity and capacity"
- Single: "4 Bands", "5.8 Gbps", "1× 360° LinkBoost", "Mobile, productivity". Dual (X500 Class): "8 Bands", "4× 5 GHz, 2× 2.4 GHz, 2× 6 GHz", "11.5 Gbps", "2× 360° LinkBoost", "Gaming, content creation".
- "Diversity Gain (Dual) 2x Spatial"; "MIMO Streams Full 8×8 MIMO capacity"; "Signal Resilience +6 dB diversity gain"; "Failover One chip failure ≠ total loss".
- "Gaming Band Chip 1, dedicated 5/6 GHz"; "Bulk Downloads Chip 2, all 8 bands"; "Isolation No cross-chip interference".

## SONAR
- "Intel SONAR is a novel use of WiFi signals as a proximity radar."
- "SONAR analyzes Doppler shift in reflected 5/6 GHz WiFi signals to detect human presence up to ~3 meters away"
- "Distance Estimation: … whether you're 0.5m away (close) or 2.5m away (far). Threshold: ~3m effective range."
- "Ultra-Low Power: SONAR processing runs on the LPNPU (Low-Power Neural Processing Unit), consuming <10 mW continuously — comparable to a WiFi beacon."
- "Privacy by Design: No thermal imaging, no camera, no audio."
- "Use Cases: Display auto-wake on user approach. Auto-dim when user steps away. Pause video on idle. Mute microphone if room is empty (conference call safety). Anti-theft: alert if laptop moved while unattended."
- LPNPU page: "SONAR (Signal Observation and Nearfield Analysis Radar)"; "SONAR wakes the display from black screen at sub-100ms latency"; spec rows "Detection Range ~3 meters", "Wake Latency <100ms", "Frequency Band WiFi 6 / 6E", "Power Draw Negligible", "Privacy Impact Zero imaging"; "The system learns spatial occupancy patterns, enabling predictive wake sequencing".

## 5G
- "The Killer SignalBoost S1 integrates a full 5G modem, enabling Eventide APU systems to operate independent of WiFi infrastructure."
- "5G Sub-6 GHz: Nationwide coverage (up to ~300 Mbps in real-world conditions)"; "5G mmWave (FR2): … sub-500m … Gigabit-class throughput"; "Dual Connectivity (EN-DC)"; "VoLTE"; "Carrier Aggregation: Bond up to 3× 5G Sub-6 carriers for peak throughput (e.g., AT&T + T-Mobile roaming integration)."
- "Eventide's 5G modem is fully software-configurable via the Killer Intelligence Center, allowing operators to push firmware updates for new 5G standards (e.g., 5G Advanced) without hardware redesign."

## Killer Intelligence Center
- Tiles: "Network Monitor", "App Priorities", "Game Mode: One-click optimization: boosts gaming app priority, disables background updates, dedicates WiFi band.", "AI Learning", "Traffic Visualization: Sankey diagrams…", "Manual Override", "Band Steering", "Power Profile: … Low-Latency LE auto-disables in power-saving mode."

## Spec table (selected rows)
"MIMO 8×8 capable per 2× chip configuration"; "Coverage (TX) 115 m effective"; "Range (LE) ~240 m line-of-sight"; "5G Sub-6 3GPP Release 16+"; "SONAR Power <10 mW continuous"; "Package FOveros 2.0 Photonic Substrate"; "Interconnect Lightmatter photonic fabric · unified memory"; "Power Draw (Idle) <50 mW"; "Power Draw (Active WiFi 7) ~800–1200 mW (full 8×8 MIMO, dual chip)"; "Power Draw (Bluetooth LLL) ~120 mW (low-latency mode)".

## Use cases and close
- "Competitive Gaming … SONAR auto-pauses on idle. Result: consistent <30ms gaming latency even under network load."
- "Content Creator Upload: DoubleShot Pro aggregates both S1 chips (11.5 Gbps) … Dual 5G mmWave on-device backup."
- "Always-On SONAR Presence … All powered by <10 mW LPNPU processing."
- Close: "The Killer SignalBoost S1 is not just a modem tile — it's a comprehensive wireless platform that unifies Intel's 15+ years of gaming network intelligence with OPPO Semiconductor's proven hardware RF expertise."

## Elsewhere in V1
- Hub card: "KILLER X1 / WiFi7"; hub section: "Intel® Killer™ × OPPO SignalBoost S1 · Intel 14A-E · Up to 2× chips"; hub table "8 | WiFi bands (2× chip)"; "SONAR Presence | WiFi-signal proximity detection · LPNPU-powered"; hub footer "Killer SignalBoost S1 developed in collaboration with OPPO Semiconductor Division and Intel Wireless Products Group."
- Thread Director page: "Killer S1 packet steering happens in-fabric, with latency-sensitive flows routed to the fastest path." and the row "Packet steering (Killer S1 fabric) | <1 ns".
- Atom 500: "Single Killer S1 tile — quad-band WiFi 7".
- Atom Ultra 500: "the signature DX suffix: dual Killer S1 controllers running independent quad-band WiFi 7 MLO stacks — 8 bands total"; "DX suffix: 2× Killer S1 controllers, independent quad-band MLO — 8 bands total, phone appears as two devices"; "The top phone tier — dual-ISP WiFi bonding is the signature, headline feature."
- SKU pages: 81 read "1× X1 chip (4 bands)", 18 read "2× X1 chips (8 bands total)"; Wi-Fi line "Intel® Killer™ Wi-Fi 7 (802.11be)". Every family lists Wake on Wi-Fi (SONAR); Core i500 has no LP Island and no LPNPU (SKU pages).

## Added in the Dec 18 audit
The full, numbered V1 technology register (68 items, with V2 status) is in [V1-AUDIT.md](V1-AUDIT.md). Facts this file missed:
- Hub: "on Atom Ultra 500, a signature dual-Killer-S1 8-band WiFi bonding trick"; Atom 500 "Single, compact Killer S1 (4 bands)"; "DX suffix: full-size dual Killer S1 (8 bands) / Signature dual-ISP WiFi bonding; the top phone tier."
- Hub: "The OPPO-derived AI LinkBoost and the Intel Killer Prioritization Engine work in tandem: hardware-level gaming traffic prioritisation combined with dynamic multi-band signal optimisation — maintaining consistent <30ms gaming latency even under maximum network contention."
- Thread Director: "Packet steering (Killer S1 fabric) <1 ns · Real-time demux inside the controller fabric".
- Dual chip: "Dead Zone Mitigation 2× antenna coverage"; "Aggregation DoubleShot Pro active".
- Use cases: "Fail-safe: 4G LTE fallback if 5G drops."; "Zero WiFi dependency."
- SKU: 18 SKUs carry two chips (Atom Ultra DX/DXL/DXXL, Core Ultra X7/X9 HX/HK/HKX); 8 Core i500 F/T SKUs read "Not present (Killer S1 tile disabled)" yet list "Intel® Wake on Wi-Fi (SONAR)".
- No V1 page states a SIM or eSIM count.

## Conflicts inside V1 (REJECTED Dec 18: these framed V1 as wrong; kept as a record only)
1. ~~S1 vs X1~~ **Settled by Francis, Dec 18: the name is Killer S1.** It is OPPO × Intel, as BionzXR is Sony × Intel: the newest chip in OPPO's signal-chip line, with Intel Killer features. The "X1" on the hub card and SKU chip rows is not the tile's name.
2. "Full 8×8 MIMO" vs 11.5 Gbps: at 2.88 Gbps per 320 MHz 4K-QAM stream, 11.5 Gbps is 4 streams.
3. SONAR "runs on the LPNPU", but Core i500 has no LPNPU while its SKU pages list SONAR.
4. "Bluetooth Core 6.2 (approved 2024)": the SIG released 6.2 in November 2025; 6.3 followed on May 5 2026.
5. LC3 "Bluetooth 6.2's new mandatory codec" and "Adaptive Channel Map" as new in 6.2: LC3 came with LE Audio (5.2), adaptive hopping with 1.2.
6. "AT&T + T-Mobile" carrier aggregation spans two operators.
7. LPNPU page "Frequency Band WiFi 6 / 6E" vs tile page Wi-Fi 7.
