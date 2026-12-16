# Round 18: speculation loop 2 on the 10 lowest-confidence new items (Dec 16)

Research only, not V2. Every item is proposed; Francis decides. Numbers: `loop2_model.py` → `loop2_model.out`; C1 re-run: `c1_rerun.py` → `c1_rerun.out`.

Method: took the 10 "N" rows with the lowest confidence in `ranking/rank_all.py`, re-grepped V1 (`/tmp/v1/all.txt`) and v2-docs (read-only) for each, web-checked the precedent, then upgraded, re-scoped or withdrew each.

## Result at a glance
| ID | Was (conf) | Now | Verdict | Why |
|---|---|---|---|---|
| X6 | 6G front-end headroom (0.3) | n/a | **Withdrawn** | Nothing to build yet (below) |
| XB7 | Ruby-lifetime thermometer (0.4) | n/a | **Withdrawn** | Physics says it adds nothing |
| C8 | CGRA / eFPGA tile (0.5) | n/a | **Withdrawn** | No perf/W win; Xeon-only fit |
| H2 | DDR per-bank PIM (0.5) | 0.6 | **Upgraded, re-scoped** | JEDEC LPDDR6-PIM track exists |
| C10 | Neuromorphic core (0.5) | 0.7 | **Upgraded, re-scoped (smaller)** | Sensor does the neuromorphic part |
| P4 | UCIe partner port (0.5) | 0.6 | **Upgraded, now extends a decision** | UCIe already in approved 14A-E roster |
| C5 | ZAM logic-layer PIM (0.5) | 0.6 | **Upgraded, now extends a decision** | Kept "logic in the ZAM base die" |
| C3 | Photonic external I/O (0.5) | 0.7 | **Upgraded** | Lightmatter (a NewGen member) ships L200 in 2026 |
| C9 | Wi-Fi 8 (0.6) | 0.9 | **Upgraded** | Shipping client silicon since Mar 2026 |
| ST3 | Battery-backed persistence (0.6) | 0.7 | **Re-scoped (smaller)** | The real case is TB-scale hibernate |

## Withdrawn
**X6, 6G-ready front end.** V1 has no 6G (0 hits); v2-docs 0 hits. 3GPP Release 21 freezes the physical layer in Sept 2028 and the protocol in Dec 2028, and the final ASN.1 freeze is March 2029 ([Qualcomm, Jun 2026](https://www.qualcomm.com/news/onq/2026/06/6g-standardization-release-21-milestones)). Qualcomm also says the new ~7 GHz spectrum needs a new RF front end, so "6G-ready" can't be designed before the spec and band exist. V1's own pattern (5G-Advanced via a firmware path) is the honest route once Rel-21 is out. Brief question 8 is narrowed to Wi-Fi 8.

**XB7, ruby-lifetime chassis thermometer.** Ruby decay-time thermometry resolves only ±2.5 K at 300 K ([PMC7570664](https://pmc.ncbi.nlm.nih.gov/articles/PMC7570664)). A 1 mm sapphire shell carrying ~500 W/m² has a 14 mK inside-to-outside gradient (k ≈ 35 W/m·K). A thermistor on the inner face already reads the outer skin to better than 0.02 K, so the ruby path adds nothing. Ceraluminesium's Cr³⁺ dopant stays a colour and compression choice, not a sensor.

**C8, CGRA / eFPGA tile.** Real precedent exists inside Intel's own node family: QuickLogic eFPGA hard IP on Intel 18A ([QuickLogic](https://www.quicklogic.com/efpga-ip/intel-18a-with-quicklogic-efpga-hard-ip/)). But C8 only fits Xeon slack (round 16), and every Xeon workload I could name already has a fixed block (QAT, DSA, IAA, DLB on the SKU pages) or a programmable one (XMX5, HNPU). An eFPGA loses to those on perf/W by roughly an order of magnitude. If Francis wants reconfigurability, the cheap form is a small eFPGA in the I/O tile for protocol agility, not a tile.

## Upgraded or re-scoped
**C9, Wi-Fi 8 (0.6 → 0.9).** Shipping client silicon now exists: Qualcomm FastConnect 8800 (MWC Mar 2026, 6 nm, 802.11bn, 11.6 Gbps peak PHY, 4×4) also carries Bluetooth 7.0 with Channel Sounding and UWB 802.15.4z with radar, in one chip ([CNX](https://www.cnx-software.com/2026/03/03/qualcomm-wifi-8-solutions-fastconnect-8800-mobile-client-and-qualcomm-dragonwing-networking-platforms/)); Broadcom showed Wi-Fi 8 parts in Oct 2025 ([CNX](https://www.cnx-software.com/2025/10/22/broadcom-unveils-wifi-8-chips-for-access-points-and-clients/)). V1 Killer S1 is Wi-Fi 7 + Bluetooth 6.2. The one-chip precedent also backs B4 (UWB) and a Bluetooth 7.0 bump, all inside Killer S1 on 14A-E. Trade-off: 802.11bn is not ratified yet (expected 2028), so a V2 claim is "Wi-Fi 8 ready", the same framing Qualcomm uses.

**C3, photonic external I/O (0.5 → 0.7).** Lightmatter, already NewGen's photonic-fabric member, lists Passage L200 at 32 Tbps and L200X at 64 Tbps total per chip, available 2026 ([Business Wire](https://www.businesswire.com/news/home/20250331315231/en/Lightmatter-Announces-Passage-L200-the-Fastest-Co-Packaged-Optics-for-AI)). That is 2-4 TB/s per direction against V1 Xeon's UPI (24 GT/s, 4 links, ×20 lanes ≈ 0.24 TB/s): **8-17×**. Cost stays high (a new tile, Xeon slack only, round 16 already counted it inside X7's 63 %). Not the same as FOveros 2.0's external laser module: that brings light in, C3 sends data out.

**C5, GEMV op in the ZAM base die (0.5 → 0.6, now E).** Elementalist kept "Logic in the ZAM base die for blend, BVH refit and ray culling" under its feed-gap fixes (targets.md, Francis Dec 15), and V1 calls ZAM "a near-memory solution combining compute logic with DRAM stacks". C5 is now one more op on that kept logic: weight-streaming GEMV for LLM decode. New: **power-matched PIM.** ZAM is the package's thermal limit (98.9 °C at 42 TB/s, floorplan round 14), so PIM may not add watts. External 42 TB/s costs ~430 W at 1.28 pJ/bit. The same watts read internally at 0.3-0.6 pJ/bit give 90-179 TB/s, so **2.1-4.3× (3.2× at 0.4 pJ/bit): 70B INT4 decode ~1,200 → ~3,800 tok/s** on X9. Base-die MAC energy (~25 W at INT4) is extra. Precedent: Samsung HBM-PIM, SK hynix AiM. Must come true: internal bank-parallel read at ≤0.4 pJ/bit in ZAM (S).

**P4, UCIe partner-chiplet port (0.5 → 0.6, now E).** The approved 14A-E roster already hosts "UCIe 1.1 at 48G" on Klangkerne and the PSM, as their bridge to the photonic base. P4 becomes one exposed UCIe port on the photonic base for a partner chiplet (a NewGen member's sensor-AI or radio die), reusing that IP. Cost falls 3.0 → 1.5. Trade-off: third-party dies need the decided FOveros 2.0 #3 known-good stack gate. FOveros DECISIONS P7 allows UCIe-A to be noted in one line as a comparator, so page framing stays FOveros-first.

**C10, event-vision path (0.5 → 0.7, smaller).** The neuromorphic part lives in the sensor. Prophesee GenX320 (320×320) runs at 36 µW in its ultra-low-power mode and ~3 mW active ([Prophesee docs](https://docs.prophesee.ai/stable/hw/sensors/genx320.html)); Prophesee and Qualcomm have a production-ready smartphone pairing; Sony IMX636 is the Sony-lineage part. 36 µW is 0.36 % of PH1's 10 mW standby budget. Even 1 M events/s is only ~4 MB/s, so Eventide needs an event-sensor port plus a small event-to-tensor binner in front of the LPNPU, not a 2-4 mm² neuromorphic core. Cost 1.5 → 0.5. V1 IPU 8.2 is Bayer-only and has no event input. i500 has no NPU, so reach stays 4.

**H2, LPDDR6-PIM (0.5 → 0.6).** Samsung and SK hynix are jointly pushing LPDDR6-PIM for JEDEC standardization ([wccftech](https://wccftech.com/samsung-collaborates-with-sk-hynix-in-preparation-of-a-superior-more-efficient-lpddr6-pim-memory/)); Samsung claims ~70 % energy saving for PIM. Eventide's part shrinks to PIM command support in the memory controller; the compute is in the DRAM part. Atom (V1 LPDDR6X-10400, ~83 GB/s on a 64-bit-class bus, A): 8B INT4 decode 21 → 42-83 tok/s at 2-4× internal. No PIM date exists yet, so confidence stays moderate.

**ST3, guaranteed-hibernate reserve (0.6 → 0.7, smaller).** eADR and CXL Global Persistent Flush are the precedent for flushing on power loss. The real need is size. X9's full 2 TB ZAM takes 83 s to hibernate at V1's 24 GB/s NVMe (~0.9 Wh at ~40 W); a 64 GB working set takes 2.7 s and Atom's 48 GB takes 6.9 s at UFS 5.0. So ST3 becomes firmware: keep enough battery to finish hibernating the TB-memory SKUs, sized from the dirty-page count. Holding ZAM in self-refresh instead costs 1.29 W (8 × 0.161 W, floorplan round 14), so 1 Wh lasts only ~47 min. Reach falls to 3 (TB-memory SKUs).

## Effect on the ranking
Three rows withdrawn (now listed under "Withdrawn in round 18" in the ranking). C10 and ST3 move into the value top 25 because their cost fell. C5 and P4 now count as extensions of kept or approved V2 items. Morning top 10 unchanged.

> **Update (round 117):** 24 GB/s is a sequential figure. Real SSDs write fast only into the SLC cache (9100 Pro 2 TB: 12.9 GB/s for 226 GB, then ~1.9 GB/s), so a full 2 TB image costs ~10.8 Wh, not 0.9 Wh. ST3 stays at ~1 Wh by sizing the image from in-use pages (Windows: 40 %/20 % of RAM) and capping it to the cache. See round117/122.
