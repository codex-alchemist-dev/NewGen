# X9 power roll-ups (176 W and 2 kW) and what V1 leaves unbudgeted by family (reference only)

This is overnight research, not V2. The roll-ups use only V1 figures already gathered in these files: [POWER-BUDGET](POWER-BUDGET.md), [FABRIC-LOAD](FABRIC-LOAD.md), [MEMORY-POWER](MEMORY-POWER.md), [POWER-DENSITY](POWER-DENSITY.md), [ATOM-POWER](ATOM-POWER.md) and the fact sheets. Everything is at full load at once, which is a worst case; real workloads don't max every block together. Nothing here is a decision.

## 1. X9, Performance 176 W

| Block | V1 basis | Low W | High W |
|---|---|---|---|
| 4× E1080 | 15 W per tile in Performance (V1 generator) | 60 | 60 |
| ZAM at "5–6 TB/s" | ≈1.1 pJ/bit (−75% vs GDDR7) | 45 | 54 |
| FOveros 2.0 at V1's stated flows | 71–93 Tbps × 0.08 pJ/bit | 5.7 | 7.4 |
| HNPU | "~6–8 W sustained" | 6 | 8 |
| IPU | 0 (camera off) to "8.5 W active" | 0 | 8.5 |
| Thread Director | "~2–3 W typical" | 2 | 3 |
| Druid | hub "3W floor" | 3 | 3 |
| Always-on floor (LPE, LPNPU, Killer, GNA, Klangkerne…) | POWER-BUDGET | 0.84 | 0.84 |
| MFX, 2DKR | 0.8–1.2 W; <1 W | 0.8 | 2.2 |
| **Everything but the CPU** | | **123** | **147** |
| **Left for 4 Compute Tiles (376 cores incl. LP)** | 176 − above | **53** | **29** |
| **Per core** | ÷ 376 | **0.14 W** | **0.08 W** |

**Real reference:** Lunar Lake Core Ultra 7 258V has 17 W base and 37 W max turbo for 8 cores (4P + 4 LP-E), GPU and NPU included ([Intel ARK](https://www.intel.com/content/www/us/en/products/sku/240957/specifications.html)). That is about 2.1 W per core at base, as an upper bound that includes the SoC.

**Reading:**
- At full memory and GPU load, V1's 176 W leaves 0.08–0.14 W per core, which is about 15–25× below a real low-power laptop core at base.
- The X9 Performance profile therefore can't run all 376 cores and full ZAM and full GPU at once. That is normal for a big chip; real chips share the budget dynamically. V1 names the arbiter. The hub's Thread Director card says it "Handles 5-class core arbitration, tile sleep/wake, GPU escalation, NPU offload decisions, and thermal budget allocation — all in hardware, at sub-100ns latency." The TD page's loop step "Thermal, Power & AFFINITY Check" says it will "Query per-core thermal headroom and the active AFFINITY™ contract." **So V1 names the arbiter (TD) but gives no numbers for how the 176 W is split.**
- With ZAM idle (no 45–54 W), the cores get about 0.22–0.26 W each. That is still a light per-core share, but plausible for 288 of the cores being small SPE.

## 2. X9, Unleashed 2,000 W (dock)

| Block | V1 basis | Low W | High W |
|---|---|---|---|
| 4× E1080 | 350 W per tile Unleashed (V1 generator) | 1,400 | 1,400 |
| FOveros 2.0 at full 448 Tbps | 0.08 pJ/bit | 35.8 | 35.8 |
| ZAM at 5–6 TB/s | ≈1.1 pJ/bit | 45 | 54 |
| HNPU turbo | "~12–14 W" | 12 | 14 |
| Druid D390 max | "22W" | 22 | 22 |
| IPU, TD, always-on, MFX, 2DKR | as above | 3.6 | 14.5 |
| **Everything but the CPU** | | **1,518** | **1,540** |
| **Left for 4 Compute Tiles** | 2,000 − above | **482** | **460** |
| **Per tile / per core** | ÷ 4 / ÷ 376 | **120 / 1.28 W** | **115 / 1.22 W** |

**Reading:**
- **V1's own 2 kW numbers leave about 115–120 W per Compute Tile.** This lands on the V2 floorplan's 119 W per CPU tile (Francis's 2 kW split). V1 and V2 agree on the CPU share.
- The difference is only on the GPU side. V1 has 350 W per E1080, and V2 has 275 W per E1080 with the freed watts going elsewhere.
- 1.2–1.3 W per core is a real desktop-class sustained figure for small cores and light for big ones. This is consistent with POWER-DENSITY's finding that the Compute Tile, at 1.61 W/mm², is a hot tile.

## 3. What V1 leaves unbudgeted, by family

| Family | Main gaps (source file) |
|---|---|
| **Atom 500** | TD 2–3 W = the whole 2–3 W Performance envelope. Druid's 3 W floor exceeds it. IPU 8.5 W active is 3–4×. The 0.3 W Efficiency profile = LPNPU idle alone. LPDDR6X power is unstated, and 50 GB/s ≈ 2–2.4 W. Silicon is 3–4× a flagship phone SoC. (ATOM-POWER, MEMORY-POWER, PACKAGE-BY-FAMILY) |
| **Atom Ultra 500** | TD + Druid floor (5–6 W) = the whole budget on the 5 W parts. Memory power is unbudgeted. Silicon is 3.4–5× a phone SoC. (same) |
| **Core 500** | Full-rate ZAM is 32–37 W against a 5–15 W Performance TDP (2–7×). Silicon is about 3× Lunar Lake's logic. (MEMORY-POWER, PACKAGE-BY-FAMILY) |
| **Core i500** | No ZAM (DDR6). It has the same fixed tiles and the TD 2–3 W at 25–130 W TDP, so it is the least strained family. Silicon is about 3× Lunar Lake. (PACKAGE-BY-FAMILY) |
| **Core Ultra 500** | Full-rate ZAM is 0.6–5.1× TDP on the 9–53 W parts. The tile set fills about 76–86% of a whole HX package. The Elementalist parts are locked at 35–53 W and never reach Unleashed (sibling PW-1). (MEMORY-POWER, PACKAGE-BY-FAMILY) |
| **Core Xeon 500 / X9** | At 176 W full load, 0.08–0.14 W per core is left. At 2 kW, the E1080 and Compute Tile densities are the hottest: 1.56–1.78 and 1.61 W/mm². The CPU share at 2 kW agrees with V2. (this file, POWER-DENSITY) |

**Common thread:** the tile pages give one set of watts written at laptop and X9 scale, and the SKU pages give family envelopes that are 10–100× smaller at the low end. **V1 names the arbiter**: the Thread Director's "thermal budget allocation — all in hardware" (hub). **But V1 gives no per-family numbers** for how each family's tile figures scale or how the budget is split. That is one open item spanning every family, for Francis.
