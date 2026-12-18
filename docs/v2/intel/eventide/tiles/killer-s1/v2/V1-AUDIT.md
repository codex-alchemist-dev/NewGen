# Killer S1: verbatim V1 audit (Dec 18 2026)

Status: audit for the coordinator. Francis rejected every V2 proposal from this thread on Dec 18 ("imma reject ALL of your proposals for now"). Nothing here is a proposal.

Pages read word for word from `origin/main`:
- **TILE**: `Intel/Eventide/Tile/KillerS1/index.html`, all 333 text lines.
- **HUB**: `Intel/Eventide/index.html`, the Killer card, the S1 section, the Atom section and the footer.
- **ATOM**: `Intel/Eventide/Family/Atom500/index.html`.
- **ATOMU**: `Intel/Eventide/Family/AtomUltra500/index.html`.
- **CU, XEON, CORE, I500**: `Intel/Eventide/Family/{CoreUltra500,CoreXeon500,Core500,CoreI500}/index.html`.
- **TD**: `Intel/Eventide/Technology/ThreadDirector/index.html`.
- **LPNPU**: `Intel/Eventide/Tile/LPNPU/index.html`.
- **IO**: `Intel/Eventide/Tile/IO/index.html`. It has no Killer, Wi-Fi, Bluetooth or cellular text.
- **SKU**: `Intel/Eventide/SKU/*/index.html`, 107 pages. These were generated; where they disagree, the family pages win (Francis, Dec 18).

Search for SIM and eSIM: no V1 page names a SIM, eSIM or SIM count (grep for `sim`, `esim`, `e-sim`, `nano-sim`, `dual sim` and `sim card` across Intel/). The SIM figures come only from Francis's Dec 18 direction (section 3).

## 1. V1 technology register: every V1 technology, with its V2 status

Status key:
- **V1**: carried into V2 as V1 states it.
- **Decided**: a V2 item Francis decided (14A-E roster S1, S5, T1, T2, Dec 16).
- **Francis Dec 18**: his own direction in chat on Dec 18.

No rejected thread proposal supersedes anything.

### Identity and lineage
| # | V1 technology, verbatim | Page | V2 status |
|---|---|---|---|
| 1 | "Wireless · Killer SignalBoost S1 · Intel × OPPO · Intel 14A-E" | TILE eyebrow | V1. Name **Killer S1** (Francis Dec 18). |
| 2 | "Intel Killer's gaming network intelligence meets OPPO Semiconductor's signal engineering expertise in a single integrated tile." | TILE lede | V1. Francis Dec 18: "this is Oppo × Intel… the latest and greatest version of the oppo S1 chip, featuring intel killer™ features". |
| 3 | Badges "Intel × OPPO", "BBK Electronics" | TILE, HUB | V1 |
| 4 | "Killer SignalBoost S1 developed in collaboration with OPPO Semiconductor Division and Intel Wireless Products Group." | HUB footer | V1 |
| 5 | "Intel® Killer™ × OPPO SignalBoost S1 · Intel 14A-E · Up to 2× chips" | HUB | V1 |
| 6 | "unifies Intel's 15+ years of gaming network intelligence with OPPO Semiconductor's proven hardware RF expertise" | TILE close | V1 |

### Intel Killer side
| # | V1 technology, verbatim | Page | V2 status |
|---|---|---|---|
| 7 | "Killer Prioritization Engine: Hardware-level packet classification detects gaming traffic patterns (UDP port ranges, latency-sensitive protocols) and elevates them in the transmission queue" | TILE | V1 |
| 8 | "Killer Intelligence Engine: Real-time network environment analysis monitors signal strength, interference, channel utilization, and access point capabilities. Smart AP Selection dynamically switches to the strongest, least congested access point available." | TILE | V1. Francis Dec 18 extends it: two chips can join two separate routers, "choose the best set of two seperate routers". |
| 9 | "DoubleShot Pro: Simultaneous multi-adapter throughput aggregation. When configured with 2× S1 chips, DoubleShot Pro combines both WiFi 7 chips' bandwidth for non-gaming downloads, then instantly segregates back to single-chip operation for gaming latency prioritization." | TILE | V1 |
| 10 | "Gaming latency remains consistently ~30ms even when heavy downloads run concurrently… standard WiFi without Killer Engine: latency spikes to 80–160ms under load." Stat "<30ms Gaming Latency · With Killer Engine active" | TILE, HUB | V1 |
| 11 | Killer Intelligence Center tiles: "Network Monitor", "App Priorities", "Game Mode", "AI Learning", "Traffic Visualization" (Sankey), "Manual Override", "Band Steering", "Power Profile: … Low-Latency LE auto-disables in power-saving mode." | TILE | V1 |
| 12 | "Packet steering (Killer S1 fabric) <1 ns · Real-time demux inside the controller fabric"; "SYN/ACK cadence flags interactive traffic; large TCP windows flag bulk transfers. Killer S1 packet steering happens in-fabric, with latency-sensitive flows routed to the fastest path." | TD | V1 |

### OPPO SignalBoost side
| # | V1 technology, verbatim | Page | V2 status |
|---|---|---|---|
| 13 | "OPPO Semiconductor's Reno13 series (2024) introduced the X1 SignalBoost chip" | TILE | V1. This is the real lineage. The real OPPO line is in V1-FRAMING.md. |
| 14 | "Dynamic Signal Source Changer: The X1 chip dynamically selects transmission sources (MIMO antenna combinations, frequency bands) in real-time based on environmental conditions, reducing dead zones" | TILE | V1 |
| 15 | "+25% TX Power Boost: Legitimate power amplification increases transmit power, extending effective coverage to 115 meters in ideal conditions — 40% beyond standard WiFi 6E." | TILE | V1. Delivered by **Decided T1** Doherty + DPD, which the roster says is "not a replacement for that boost". |
| 16 | "AI LinkBoost: Machine-learning-driven band and channel switching predicts interference and pre-emptively changes frequency allocation 200ms before congestion occurs." | TILE, HUB | V1 |
| 17 | "Cloud Game Signal Algorithm: … (GeForce NOW, PlayStation Plus Premium) — maintains 1-bar gameplay without stuttering." | TILE | V1 |
| 18 | "The S1 re-engineers these OPPO innovations for Intel's 14A-E Eventide APU package, embedding the same RF engineering discipline into the modem and antenna co-design." | TILE | V1 |

### Wi-Fi
| # | V1 technology, verbatim | Page | V2 status |
|---|---|---|---|
| 19 | "WiFi 7 (802.11be) · Quad-band per chip" | TILE, HUB | Standard superseded by **Decided S1: Wi-Fi 8 (IEEE 802.11bn)**. Quad-band per chip stays V1. |
| 20 | "Quad-Band Per Chip: Each S1 chip: 2× 5 GHz, 1× 2.4 GHz, 1× 6 GHz (WLAN-6 standard). Dual chips = 8 total bands available to MLO scheduler." | TILE | V1. Francis Dec 18: "8-band MLO" as a headline. |
| 21 | MLO: "allows a single device to simultaneously use multiple frequency bands and channels without losing connection. This is the foundation of Killer SignalBoost S1's performance" | TILE | V1 |
| 22 | "Low-Latency Gaming Band: One band (e.g., 5 GHz or 6 GHz, less congested) dedicated to UDP gaming traffic. Single-path, minimal hops, ~8ms latency. Killer Engine steers gaming packets here exclusively." | TILE | V1 |
| 23 | "High-Throughput Band: Another band simultaneously carrying bulk downloads, streaming, background OS tasks." | TILE | V1 |
| 24 | "320 MHz Channel Width"; "4K-QAM Modulation … reaching 5.8 Gbps per chip theoretical maximum"; "EHT (Extremely High Throughput)"; "Channel Width 320 MHz (5/6 GHz), 80/160 MHz (legacy)" | TILE | V1. Decided S1 Wi-Fi 8 keeps 320 MHz and 4096-QAM. |
| 25 | "Max Throughput (Single) 5.8 Gbps"; "Max Throughput (Dual) 11.5 Gbps"; "Up to 11.5 Gbps combined" | TILE, HUB | V1 |
| 26 | "MIMO 8×8 capable per 2× chip configuration"; "Full 8×8 MIMO capacity" | TILE | V1. Decided T2 uses all 8 chains. |
| 27 | "Coverage (TX) 115 m effective (with 360° LinkBoost antenna)"; "360° LinkBoost Coverage · Antenna integration" | TILE, HUB | V1 |
| 28 | "Antenna Config (Single) 1× 360° Intel LinkBoost (quad-band)"; "Antenna Config (Dual) 2× 360° Intel LinkBoost · full spatial diversity" | TILE | V1 |

### Dual chip
| # | V1 technology, verbatim | Page | V2 status |
|---|---|---|---|
| 29 | "Higher-tier Eventide X500 systems ship with 2× S1 chips, unlocking full spatial diversity and capacity" | TILE | V1. Francis Dec 18: higher-end chips "DOUBLE the Killer S1 tile", each counted as a core. |
| 30 | Single: "4 Bands · 2× 5 GHz, 1× 2.4 GHz, 1× 6 GHz · 5.8 Gbps · 1× 360° LinkBoost · Mobile, productivity". Dual: "8 Bands · 4× 5 GHz, 2× 2.4 GHz, 2× 6 GHz · 11.5 Gbps · 2× 360° LinkBoost · Gaming, content creation" | TILE | V1 |
| 31 | "Diversity Gain (Dual) 2x Spatial"; "Signal Resilience +6 dB diversity gain"; "Dead Zone Mitigation 2× antenna coverage"; "Failover One chip failure ≠ total loss" | TILE | V1 |
| 32 | Traffic Segregation (Dual): "Gaming Band Chip 1, dedicated 5/6 GHz"; "Bulk Downloads Chip 2, all 8 bands"; "Aggregation DoubleShot Pro active"; "Isolation No cross-chip interference" | TILE | V1 |
| 33 | "dual Killer S1 controllers running independent quad-band WiFi 7 MLO stacks — 8 bands total"; "DX suffix: 2× Killer S1 controllers, independent quad-band MLO — 8 bands total, phone appears as two devices"; "The top phone tier — dual-ISP WiFi bonding is the signature, headline feature." | ATOMU | V1. Francis Dec 18: the two chips "cna even connect to SEPERATE routers". |
| 34 | "on Atom Ultra 500, a signature dual-Killer-S1 8-band WiFi bonding trick"; "DX suffix: full-size dual Killer S1 (8 bands) / Signature dual-ISP WiFi bonding; the top phone tier." | HUB | V1 |
| 35 | Atom 500: "Single, compact Killer S1 (4 bands)" (HUB); "Single Killer S1 tile — quad-band WiFi 7" (ATOM) | HUB, ATOM | V1 |

### Bluetooth
| # | V1 technology, verbatim | Page | V2 status |
|---|---|---|---|
| 36 | "Bluetooth Core 6.2 · Dual-mode LE+BR/EDR" | TILE, HUB, SKU (99) | Francis Dec 18: "the latest bluetooth", which today is Core 6.3 (Bluetooth SIG, released 6 May 2026). Dual-mode stays V1. Francis Dec 18: "double the bluetooth devices" on two-chip parts. |
| 37 | "LE Min Latency ~7.5 ms → 2–4 ms"; "−35% RX power in LE mode"; "Enhanced CIS, multi-stream coordination"; "Predictive frequency hopping, MIC avoidance" | TILE table | V1 |
| 38 | "Low-Latency LE (LLL) standard profile"; "Controller Latency Target: <8ms round-trip"; "Headset Latency Target: <20ms audio render latency"; "pre-allocate 1 ms of guaranteed timeslot access every 7.5 ms for controller input"; "Power-Saving Default … (−35% RX power vs. LLL sustained mode)" | TILE | V1 |
| 39 | Coexistence: "Band Segregation"; "Time-Domain Multiplexing … Average latency overhead: <2ms"; "2.4 GHz Contention Avoidance: … a learned model"; "Predictive Hopping: … 'Adaptive Channel Map'" | TILE | V1 |
| 40 | Three layers: "Layer 1 — Frequency Hopping: … 40 channels … 1600 times per second … provides a blacklist to the Bluetooth modem"; "Layer 2 — Dynamic Spectrum Sensing: … a spectral monitor on the 2.4 GHz RF frontend"; "Layer 3 — Band Offload to 5/6 GHz" | TILE | V1 |
| 41 | Codecs: "aptX Lossless … ~350 kbps"; "LDAC … up to 990 kbps … up to 32-bit/96 kHz"; "LC3 … <20ms"; "SBC (Baseline) 128–345 kbps"; "aptX Low Latency HD" | TILE | V1 |
| 42 | Mesh: "<100ms coordination latency"; "Coordinated Mesh Broadcast … (~5–10ms propagation)"; "Multi-Stream Isochronous Sync … time-locked to within 2ms"; "Relay Nodes … 3–5 devices deep" | TILE | V1 |
| 43 | "Range (LE) ~240 m line-of-sight"; "Power Draw (Bluetooth LLL) ~120 mW (low-latency mode)" | TILE | V1 |

### SONAR
| # | V1 technology, verbatim | Page | V2 status |
|---|---|---|---|
| 44 | "Intel SONAR is a novel use of WiFi signals as a proximity radar … Doppler shift in reflected 5/6 GHz WiFi signals to detect human presence up to ~3 meters away" | TILE | V1 |
| 45 | "Distance Estimation: … 0.5m away (close) or 2.5m away (far). Threshold: ~3m effective range." | TILE | V1 |
| 46 | "SONAR processing runs on the LPNPU … consuming <10 mW continuously"; "SONAR Power <10 mW continuous" | TILE | V1 |
| 47 | "Privacy by Design: No thermal imaging, no camera, no audio. … no cloud upload" | TILE | V1 |
| 48 | Uses: "Display auto-wake on user approach. Auto-dim when user steps away. Pause video on idle. Mute microphone if room is empty … Anti-theft: alert if laptop moved while unattended." | TILE | V1 |
| 49 | "SONAR (Signal Observation and Nearfield Analysis Radar)"; "wakes the display from black screen at sub-100ms latency"; "learns spatial occupancy patterns, enabling predictive wake sequencing"; specs "~3 meters", "<100ms", "WiFi 6 / 6E", "Doppler Analysis" | LPNPU | V1 |
| 50 | "Intel® Wake on Wi-Fi (SONAR)" (Core i500 F/T SKUs); "Up to 2× 360° Intel LinkBoost antennae; SONAR user presence via WiFi signal" | SKU | V1 |

### Cellular
| # | V1 technology, verbatim | Page | V2 status |
|---|---|---|---|
| 51 | "The Killer SignalBoost S1 integrates a full 5G modem, enabling Eventide APU systems to operate independent of WiFi infrastructure." | TILE | V1. Francis Dec 18: "5G (or newer/higher 👀)". Decided S5: "6G-ready RF front end" (no 6G spec claimed). |
| 52 | "5G Sub-6 GHz: … up to ~300 Mbps"; "3GPP Release 16+" | TILE | V1 |
| 53 | "5G mmWave (FR2): Ultra-high-bandwidth short-range (sub-500m). … Gigabit-class throughput" | TILE | V1 |
| 54 | "Dual Connectivity (EN-DC): Simultaneous 4G LTE + 5G for load balancing" | TILE | V1 |
| 55 | "VoLTE: High-definition voice over LTE" | TILE | V1 |
| 56 | "Carrier Aggregation: Bond up to 3× 5G Sub-6 carriers for peak throughput (e.g., AT&T + T-Mobile roaming integration)." | TILE | V1 |
| 57 | "Eventide's 5G modem is fully software-configurable via the Killer Intelligence Center, allowing operators to push firmware updates for new 5G standards (e.g., 5G Advanced) without hardware redesign." | TILE | V1 |
| 58 | "Dual 5G mmWave on-device backup" (Content Creator Upload) | TILE | V1 |
| 59 | "Fail-safe: 4G LTE fallback if 5G drops."; "Zero WiFi dependency." (Remote Work on 5G) | TILE | V1 |
| 60 | "Cellular 5G Sub-6 + mmWave · 4G LTE · VoLTE" (HUB); "5G Sub-6 / mmWave, 4G LTE, VoLTE" (87 SKUs) | HUB, SKU | V1 |

### Silicon, package, power
| # | V1 technology, verbatim | Page | V2 status |
|---|---|---|---|
| 61 | "Process Node Intel 14A-E" | TILE, HUB | V1. The node is locked. Decided 14A-E RF items: high-Q inductors, MIM capacitors and varactors. |
| 62 | "Package FOveros 2.0 Photonic Substrate"; "a single FOveros 2.0-integrated tile" | TILE | V1 |
| 63 | "Interconnect Lightmatter photonic fabric · unified memory" | TILE | V1 |
| 64 | "Power Draw (Idle) <50 mW"; "Power Draw (Active WiFi 7) ~800–1200 mW (full 8×8 MIMO, dual chip)" | TILE | V1. Decided T2 keeps the 0.8–1.2 W envelope. |

### Use cases
| # | V1 technology, verbatim | Page | V2 status |
|---|---|---|---|
| 65 | Competitive Gaming: "Dedicated low-latency WiFi band for game traffic. Killer Prioritization suppresses all background updates. Bluetooth LLL mode for controller (<8ms). SONAR auto-pauses on idle." | TILE | V1 |
| 66 | Content Creator Upload: "DoubleShot Pro aggregates both S1 chips (11.5 Gbps)… Killer Intelligence prioritizes upload queue vs. preview rendering." | TILE | V1 |
| 67 | Remote Work on 5G: "Primary connectivity via 5G Sub-6 when away from WiFi… Bluetooth headset (LC3 codec, <20ms latency) and mouse" | TILE | V1 |
| 68 | Always-On SONAR Presence: "Display auto-wakes as you approach (<3m SONAR range)… All powered by <10 mW LPNPU processing." | TILE | V1 |

## 2. Where the tile ships (SKU pages, generated; the family pages win)
- Two chips: 18 SKUs read "2× X1 chips (8 bands total)": P3-534DX, P3-537DXL, P3-538DXXL, P5-554DX, P5-557DXL, P5-558DXXL, P7-574DX, P7-577DXL, P7-578DXXL, P9-594DX, P9-597DXL, P9-598DXXL, X7-577HX, X7-578HK, X7-579HKX, X9-597HX, X9-598HK, X9-599HKX. So the dual tile ships on the Atom Ultra DX phones and on Core Ultra X7/X9 HX/HK/HKX.
- One chip: 81 SKUs read "1× X1 chip (4 bands)".
- No tile: 8 SKUs read "Not present (Killer S1 tile disabled)": I3-536F, I3-537T, I5-556F, I5-557T, I7-576F, I7-577T, I9-596F, I9-597T. These Core i500 F/T SKUs list "Intel® Wake on Wi-Fi (SONAR)" anyway.
- Cellular row: "5G Sub-6 / mmWave, 4G LTE, VoLTE" on 87 SKUs. The 20 Core i500 SKUs show no cellular value; their table rows are shifted.
- "X1 chip" on the SKU rows and "KILLER X1 / WiFi7" on the hub card are not the tile's name. The name is Killer S1 (Francis Dec 18).

## 3. Francis's own direction, Dec 18 (stands)
- "its killer S1 because this is, like Sony × Intel for Bionz XR Quick Sync, this is Oppo × Intel. This is the latest and greatest version of the oppo S1 chip, featuring intel killer™ features, quadband MLO, the latest bluetooth, and 5G (or newer/higher 👀) technology."
- "our hgiher end chips DOUBLE the Killer S1 tile, as with the fact we treat everything as a core… double the bluetooth devices, quad physical sim PLUS double the active e-sims theoretically, and… 8-band MLO. And because the 4-band groups are completely seperate wifi chips, they cna even connect to SEPERATE routers… it can coordinate within itself to choose the best set of two seperate routers for speed and connectivity, split the work of bluetooth, connect to various cell towers, etc."
- Also decided earlier (Dec 16 cards, 14A-E roster): S1 Wi-Fi 8, S5 6G-ready RF front end, T1 Doherty + DPD, T2 array-gain uplink.

## 4. Where the V2 work missed or contradicted V1
1. **The OPPO partnership was treated as background.** K1–K11 were built from the Intel side only. The OPPO technologies (#13–18) were never used as the base of any item. The OPPO lineage was researched only after Francis pushed (PR 813).
2. **Quad-band per chip was misread.** V1 #20 says "Each S1 chip: 2× 5 GHz, 1× 2.4 GHz, 1× 6 GHz". V2 K3 said quad-link duplication works "On two-chip parts", which implies one chip has fewer than four links. One chip already has four.
3. **Separate routers and dual-ISP bonding were never used.** V1 #33–34 says "independent quad-band … MLO stacks", "phone appears as two devices" and "dual-ISP WiFi bonding is the signature, headline feature". Every V2 sim (rounds 6 and 7) put all links on one access point MLD. Section 1 of the report even says "a home access point offers 2 to 4 links" as if that capped the 8 bands.
4. **Smart AP Selection was ignored.** V1 #8 says it "dynamically switches to the strongest, least congested access point available". It is the V1 base for choosing two routers, and V2 never cited it.
5. **V1 traffic segregation was contradicted in the sims.** V1 #22, #32 and #65 put gaming on a dedicated band ("Chip 1, dedicated 5/6 GHz", "Killer Engine steers gaming packets here exclusively") and bulk traffic on the other chip. Rounds 6 and 7 ran the game copy and the 1.2 Gb/s bulk download on the same links of the same router.
6. **The V1 gaming metric was replaced without saying so.** V1 #10 and #22 state "<30ms" and "~8ms". V2 set its own p99 ≤1 ms hop target and never stated whether V1's figures stand beside it.
7. **The sims did not use the V1 radio setup.** V1 #24 specifies 320 MHz and 4K-QAM. The sims used 80 MHz links, EHT-MCS 9 and 2 streams, and placed every device 5 m away. That leaves out V1's "1-bar gameplay" (#17) and the 115 m coverage (#15, #27).
8. **Cellular was treated as one generic modem.** V1 #58 has "Dual 5G mmWave on-device backup", #54 EN-DC and #56 carrier aggregation across operators. K5 Twin Path used one 5G link. Nothing covered two-chip parts having two cellular sides (Francis: quad physical SIM, double active eSIMs, several towers).
9. **Carrier aggregation was narrowed against V1.** Default 6 ("Carrier aggregation within one operator") and conflict 6 in V1-FRAMING overruled V1 #56 ("AT&T + T-Mobile roaming integration") with no web check. Coordinator rule 8 forbids that.
10. **The Bluetooth doubling was missed.** Two chips mean two Bluetooth radios (V1 #30: "2× 2.4 GHz"). V2 never split Bluetooth devices across chips. Francis: "double the bluetooth devices", "split the work of bluetooth".
11. **V1's 8×8 was reinterpreted.** Default 1 read "Full 8×8 MIMO" as 8 chains with 4 streams. V1-FRAMING conflict 2 framed V1's 11.5 Gbps as inconsistent. That is a V2 ruling on a V1 fact, made without Francis.
12. **V1 was framed as wrong in several places.** Francis question 5 and V1-FRAMING conflicts 4–7 listed V1 wording "to correct": Bluetooth 6.2 "approved 2024", LC3, Adaptive Channel Map, AT&T + T-Mobile, and LPNPU "WiFi 6 / 6E". Francis's direction is now "the latest bluetooth", so the version question is his. The rest should not have been pitched as fixes.
13. **Disabled-tile SKUs were never noted.** The 8 Core i500 F/T SKUs ship with "Killer S1 tile disabled" but still list SONAR Wake on Wi-Fi. K7 discussed i500 SONAR without this.
14. **V1 technologies were not written into the V2 docs.** V2-REPORT.md lists only K1–K15. Most of section 1 (#7–64) was quoted in V1-FRAMING.md but not carried into the V2 document as the tile's technology set. This covers Killer Intelligence Center, three-layer coexistence, codecs, mesh, the EN-DC/VoLTE/CA modem, FOveros 2.0, Lightmatter and the power figures. Section 1 of this audit is now that register.
15. **Each tile was not counted as a core.** K11 split each chip into four "link cores". V1 hub "Up to 2× chips" and Francis ("we treat everything as a core") count the tile itself. K11 never said that.
16. **The Thread Director's in-fabric packet steering was not built on.** V1 #12 gives "<1 ns" packet steering "inside the controller fabric". K2 Lane Sense handed timing to HWTD without citing that V1 path.

## 5. Marked REJECTED (Dec 18)
These are rejected: K1–K15 in V2-REPORT.md, the defaults in its section 3, the questions in its section 4, the conclusions of ROUND-6.md and ROUND-7.md, the deck, and the V1-FRAMING.md "conflicts" list. The sim data stays as material only. Round 8 (dual router) was started and then stopped. It is not committed.

## 6. V1 restored on all 16 points (coordinator, Dec 18)
For the V2 docs, these V1 positions stand as V1 states them. The register in section 1 is the tile's technology set.
1. The OPPO side is carried in full: X1 SignalBoost lineage, Dynamic Signal Source Changer, +25% TX Power Boost (delivered by decided T1), AI LinkBoost and Cloud Game Signal Algorithm (#13–18).
2. Each chip is quad-band: "2× 5 GHz, 1× 2.4 GHz, 1× 6 GHz". Dual chips give "8 total bands available to MLO scheduler" (#20).
3. On dual-chip parts the two chips run "independent quad-band … MLO stacks", appear "as two devices" and do "dual-ISP WiFi bonding". Per Francis, each chip can join a separate router (#33–34).
4. Smart AP Selection "dynamically switches to the strongest, least congested access point available" (#8).
5. The traffic split stands: "Gaming Band — Chip 1, dedicated 5/6 GHz"; "Bulk Downloads — Chip 2, all 8 bands"; "DoubleShot Pro active"; "No cross-chip interference" (#32).
6. Gaming latency is "<30ms" with the Killer Engine active (consistently "~30ms" under heavy download, against 80–160 ms without it). On the dedicated gaming band it is "~8ms" (#10, #22).
7. The radio is "320 MHz Channel Width", "4K-QAM", 5.8 Gbps per chip and 11.5 Gbps dual. Coverage is "115 m effective" and the "1-bar gameplay" promise stands (#15, #17, #24–27).
8. Cellular is "a full 5G modem" with Sub-6, mmWave, EN-DC, VoLTE and 4G LTE fallback, plus "Dual 5G mmWave on-device backup" (#51–60).
9. Carrier aggregation stays as V1 states it: "Bond up to 3× 5G Sub-6 carriers … (e.g., AT&T + T-Mobile roaming integration)" (#56).
10. On two-chip parts Bluetooth is doubled: "2× 2.4 GHz" per V1, and Francis's "double the bluetooth devices", "split the work of bluetooth".
11. MIMO is "Full 8×8 MIMO capacity" and "8×8 capable per 2× chip configuration", as V1 states it (#26).
12. V1 wording is not pitched as something to correct. The Bluetooth version follows Francis's "the latest bluetooth".
13. Killer S1 ships on 18 dual-chip SKUs (Atom Ultra P3/P5/P7/P9 DX, DXL and DXXL; Core Ultra X7/X9 HX, HK and HKX) and 81 single-chip SKUs. It is disabled on the 8 Core i500 F/T SKUs, which still list "Intel® Wake on Wi-Fi (SONAR)" (section 2).
14. Every V1 technology is written into the V2 docs (section 1). Each one names its replacement where Francis superseded it: Wi-Fi 8 (S1) and the latest Bluetooth.
15. Each Killer S1 tile counts as a core (hub "Up to 2× chips"; Francis "we treat everything as a core").
16. Thread Director packet steering: "Packet steering (Killer S1 fabric) <1 ns · Real-time demux inside the controller fabric" (#12).

**SIM and eSIM (Francis, Dec 18, his figures; not in V1):** on dual-tile parts, "quad physical sim PLUS double the active e-sims", connecting to "various cell towers".

Round 8 (dual router) is on hold until Francis reopens proposals.
