REJECTED pitch (Francis, Dec 18): combined-thread work, superseded by the per-tile V2 report.

# Killer SignalBoost S1 (wireless tile, Intel 14A-E): V2 notes

Status: round 1, PROPOSED items only. Nothing here is decided. Francis decides.
Owner thread: "Design IO, Killer S1 and PSM tiles V2". Scope: docs only.
Node: Intel 14A-E (locked for good; any node change needs Francis's explicit go-ahead).

Figure key: GIVEN = stated in V1. CALC = derived here from a stated formula. EST = order-of-magnitude estimate, not measured. Precedent items cite a public source.

---

## 1. V1 framing (verbatim)

Source: `Intel/Eventide/Tile/KillerS1/index.html`, plus the hub (`Intel/Eventide/index.html`), SKU pages and `Intel/Eventide/Technology/`.

- Tile headline: "Eight Bands. One Intelligence."
- Tile page: "Intel Killer's gaming network intelligence meets OPPO Semiconductor's signal engineering expertise in a single integrated tile."
- Stats: "8 WiFi Bands · 2× chip configuration", "11.5 Gbps Combined · Max throughput (dual)", "360° LinkBoost Coverage", "<30ms Gaming Latency · With Killer Engine active".
- Per-chip: "320 MHz Channel Width", "4K-QAM Modulation", "reaching 5.8 Gbps per chip theoretical maximum", "Quad-Band Per Chip: Each S1 chip: 2× 5 GHz, 1× 2.4 GHz, 1× 6 GHz".
- Dual-chip table (X500 class): "Max Throughput 11.5 Gbps", "Antennas 2× 360° LinkBoost", "MIMO Streams: Full 8×8 MIMO capacity", "Signal Resilience +6 dB diversity gain".
- Bluetooth Core 6.2: "approved 2024", "LE Min Latency 2–4 ms", "Power Efficiency −35% RX power in LE mode", "Low-Latency LE (LLL)".
- Coexistence: "Layer 1 — Frequency Hopping … 40 channels … 1600 times per second", "Layer 2 — Dynamic Spectrum Sensing", "Layer 3 — Band Offload to 5/6 GHz".
- SONAR: "Intel SONAR is a novel use of WiFi signals as a proximity radar", "~3 meters", "SONAR processing runs on the LPNPU (Low-Power Neural Processing Unit), consuming <10 mW continuously".
- 5G: "5G Sub-6 GHz: Nationwide coverage (up to ~300 Mbps in real-world conditions)", "Carrier Aggregation: Bond up to 3× 5G Sub-6 carriers (e.g., AT&T + T-Mobile roaming integration)".
- Power: "Power Draw (Idle) <50 mW", "Power Draw (Active WiFi 7) ~800–1200 mW (full 8×8 MIMO, dual chip)", "Power Draw (Bluetooth LLL) ~120 mW".
- Package: "Package FOveros 2.0 Photonic Substrate", "Interconnect Lightmatter photonic fabric · unified memory".
- Hub (`Intel/Eventide/index.html`): card reads "KILLER X1 / WiFi7"; section reads "Intel® Killer™ × OPPO SignalBoost S1 · Intel 14A-E · Up to 2× chips"; SONAR is listed as "Key Roles Wake-on-Voice · SONAR · TD Co-Pilot".
- SKU pages (all 107): single-chip SKUs read "1× X1 chip (4 bands)" (81 SKUs); dual-chip SKUs read "2× X1 chips (8 bands total)" (18 SKUs). Their Wi-Fi line reads "Intel® Killer™ Wi-Fi 7 (802.11be) — via Killer SignalBoost S1".
- Hub, families: "a signature dual-Killer-S1 8-band WiFi bonding trick" on Atom Ultra 500.

### V1 conflicts (flagged for the coordinator, not resolved here)

1. **Name.** Tile, SKU Wi-Fi line and family text say S1. SKU chip-count rows and the hub chip card say X1. Choose one name in V1 before V2 copy is written.
2. **MIMO.** Tile dual-chip table says "Full 8×8 MIMO capacity" and power note says "full 8×8 MIMO". Throughput does not support it. CALC: a 320 MHz 4K-QAM stream carries about 2.5 Gbps (3,920 subcarriers, 10 bits, 5/6 coding, 12.8 µs symbol), so 5.8 Gbps per chip is about two spatial streams. Two chips make four streams, which gives 11.5 Gbps. 8×8 would give about 23 Gbps.
3. **Bluetooth date.** Tile: "approved 2024". Public record: the Bluetooth SIG released Core 6.2 in November 2025 ([TechPowerUp, Nov 5 2025](https://www.techpowerup.com/342634/the-bluetooth-sig-releases-bluetooth-core-6-2-specifications)). Correct the date.
4. **LC3 status.** Tile calls LC3 "Bluetooth 6.2's new mandatory codec". LC3 arrived with LE Audio in Bluetooth 5.2. Check the wording before V2 copy.
5. **Adaptive channel map.** Tile presents "predictive hopping" as new in 6.2. Adaptive frequency hopping has been in Bluetooth since 1.2. Check which part is new.
6. **5G carrier aggregation.** "AT&T + T-Mobile roaming integration" cannot be a single carrier-aggregation set. Carrier aggregation runs within one network.
7. **SONAR location.** SONAR runs on the LPNPU, which sits on the 06E LP Island (hub, SKU pages). This tile is 14A-E. The tile depends on a different node. Record the cross-tile link.
8. **SONAR on i500 SKUs.** Family facts say Core i500 has its LPNPU disabled. Check which SKUs get SONAR at all.
9. **Unified memory on a radio tile.** Interconnect row says "Lightmatter photonic fabric · unified memory". A radio tile has no unified-memory role in V1 text. Ask.
10. **Idle figure vs chip idle rule.** Tile idle is under 50 mW. The Francis rule is that every chip idles below 1 W. Idle is fine, but the S1 idle budget is not written anywhere.

---

## 2. Proposed additions (PROPOSED, product voice)

### S1-1. Dual-chip radio cores (PROPOSED)
Each S1 chip is a scalable radio core. One chip (4 bands) or two (8 bands). Each chip keeps its own antenna and failover path, which is V1's "One chip failure ≠ total loss".
- Throughput: 5.8 Gbps per chip (GIVEN). Dual 11.5 Gbps (GIVEN).
- CALC: at 4 total spatial streams, dual throughput 11.5 Gbps matches V1. Correct the 8×8 wording to 4 streams per dual configuration, or add a second chip-pair design if 8 streams are wanted.

### S1-2. Idle budget (PROPOSED)
- Radio idle: EST ≤20 mW (down from GIVEN <50 mW), by gating the 6 GHz and 2.4 GHz front ends between beacons.
- Bluetooth idle: EST ≤5 mW with LE power saving (GIVEN −35% RX).
- Keeps the S1 well inside the chip idle rule (below 1 W).

### S1-3. SONAR sensing front end on the tile, inference on the LPNPU (PROPOSED)
- Sensing: IEEE 802.11bf (WLAN sensing) is the standards track for Wi-Fi sensing. Not yet checked: its ratification status and what it defines. Check before a V2 page cites it.
- Presence sensing airtime: EST ≤1% of channel time.
- Power: GIVEN <10 mW for the LPNPU inference. The S1 front end adds EST ≤5 mW.
- Detection latency: EST ≤200 ms from approach to wake (a V1 figure is not given).
- Cross-node cost: the 14A-E tile sends a feature frame to the 06E LPNPU each sensing window. Figure: EST 1 kB per 100 ms, about 80 bit/s.

### S1-4. Low-latency Bluetooth slot pinned by HWTD (PROPOSED)
- Controller input: GIVEN <8 ms round trip. Audio render: GIVEN <20 ms.
- Slot: GIVEN 1 ms guaranteed every 7.5 ms. The HWTD grants and revokes the slot.
- Added latency: CALC ≤0.2 ms for an HWTD grant, which is within the sub-100 ns decision class plus the BT slot scheduler.

### S1-5. Gaming-band failover (PROPOSED)
When the gaming band fails, traffic moves to a second band within one frame of the gaming clock.
- Failover time: EST ≤4 ms (Wi-Fi 7 Multi-Link Operation is the mechanism; check link-switch times in the MLO spec before a V2 page quotes them).
- Gaming latency under failover: EST ≤30 ms, which matches the V1 headline.

### S1-6. Carrier aggregation within one operator (PROPOSED, corrects V1)
- Up to 3 carriers from one operator, which matches V1's "up to 3×" count.
- The "AT&T + T-Mobile" wording comes out.

---

## 3. Open questions for the coordinator (round 1)

1. Which name is canonical, S1 or X1?
2. Correct the MIMO wording from 8×8 to four streams, or keep 8×8 and change the dual figure?
3. Should SONAR inference stay on the 06E LPNPU, or move onto the S1 tile?
4. Confirm the Bluetooth 6.2 release date and the LC3 wording.
5. Confirm which SKUs carry SONAR.

No cards go to Francis from this thread.

## 4. Francis morning list (coordinator ruling, Dec 17)
Conflicts 1, 2, 3, 5, 6, 10, 11, 12 and questions a, b, c, e, f, g go on Francis's morning list.
