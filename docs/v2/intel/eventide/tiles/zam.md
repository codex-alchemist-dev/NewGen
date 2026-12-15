# ZAM (Intel Z-Angle Memory) + memory controller (Intel 14A-E): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "Eventide breaks from convention — the base configuration uses no DDR memory at all."
- "Intel Z-Angle Memory chips, mounted directly on the FOveros 2.0 photonic substrate, deliver bandwidth that dwarfs anything in the discrete GPU world."
- Badges: "5–6 TB/s Total Bandwidth", "Up to 2 TB Unified", "~8 ns Kache Kore Latency", "−75% Power vs GDDR7"
- "ZAM is bandwidth-optimised, not latency-optimised — raw access latency is approximately 40% higher than GDDR7."
- "All memory is fully unified across every APU tile — CPU, GPU, NPU, no exceptions."
- "Smart Memory Tiling automatically pins frequently-accessed texture mipmap levels and shader constants in Kache Kore"

## Kept decisions
- ZAM die 13.84 x 12.0 mm, same across NewGen.
- X9: 8 stacks, 2 TB, ~42 TB/s peak, ~1.2 pJ/bit. ZAM DVFS-scaled, never gated, one unified pool.
- Memory controller: 2 ECC ZAM controllers + one DDR5 / LPDDR5X / CAMM2 / DDR6 / LPDDR6X controller (on 14A-E).

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| Z1 | "base configuration uses no DDR memory" | CHANGED | Kept MC has a DDR-family controller on every SKU (populated per SKU). The "no DDR" base claim must be restated |
| Z2 | "DDR6 ... Higher SKUs only", "third dual-channel controller" | CHANGED | Kept decision: one multi-standard controller. Ask Q5 to confirm the wording |
| Z3 | "2–3 TB/s per controller", "5–6 TB/s total (2× ctrl)" | CHANGED | Kept X9 figure is 42 TB/s over 8 stacks, about 5.25 TB/s per stack. The V1 2–3 TB/s is the base SKU per controller. Both must be labelled by SKU (Q4) |
| Z4 | "−75% power vs GDDR7" | KEEP (S) | |
| Z5 | "~40% higher raw latency than GDDR7" | KEEP (S) | |
| Z6 | "1 TB ZAM + 1 TB DDR6" | KEEP (S) | |
| Z7 | 42 TB/s at 1.2 pJ/bit | FLAG (physics, for coordinator) | 42 TB/s = 336 Tb/s. × 1.2 pJ/bit = ~403 W of memory power at peak. The floorplan note used 192 W at 20 TB/s, which is the same rate. At the X9 peak the memory alone is ~400 W against a 2 kW Unleashed budget. Coordinator to decide the peak duty and whether the 1.2 pJ/bit includes the photonic link |
| Z8 | "Kache Kore latency ~8 ns" | PROPOSED (awaiting Francis) | Sonoral page says 9 ns. Pick 8 ns, fix Sonoral |
| Z9 | "+~8× aggregate BW vs DDR5 controller", "−60% controller power" | PROPOSED (awaiting Francis) | No baseline given. Mark S or cite |
| Z10 | "Photonic link ... sub-nanosecond signalling overhead" and "sub-2 ns coherency signalling" | KEEP (S) | Two different numbers for the same link. Keep the sub-2 ns coherency figure only |
| Z11 | "Inline ECC · Xeon 500 class" | KEEP | Kept: ECC on both ZAM controllers |
| Z12 | "Memory utilisation +~40%", "AI model load −90%" | PROPOSED (awaiting Francis) | Unsourced. Remove or mark S with the test |
| Z13 | "TSV at optimised angles", "Z-angle" naming | PROPOSED (awaiting Francis) | The name is V1's. Its meaning as "angle" is not explained. Keep the name, drop the TSV-angle explanation until the coordinator confirms the structure |
| Z14 | "2× dual-channel" controllers each managing "one ZAM stack" | CHANGED | With 8 stacks on X9, one controller per stack is wrong. Restate |
| Z15 | DirectStorage 2.0 "4-tier" pipeline; "−85% asset load latency"; "−95% shader stall" | PROPOSED (awaiting Francis) | Unsourced percentages. Mark S |

## Surpass list
1. Bandwidth per stack: 5.25 TB/s per stack at X9 (S), against HBM4 at about 2 TB/s per stack (G, JEDEC JESD270-4, April 2025). That is about 2.6× HBM4 per stack. 8 stacks give 42 TB/s peak (S).
2. Power: 1.2 pJ/bit (S). Coordinator must check against HBM4 energy numbers before any page shows a ratio.
3. Unified pool across CPU, GPU, NPU with hardware coherency over the photonic fabric (S). Precedent: Apple unified memory is G for the architecture style (not for the bandwidth).
4. Zero-copy CPU-GPU sharing (G as a design; V1's "elimination of CPU-to-GPU copies" is a known property of unified-memory SoCs).
5. Lineage: no member company. This is an Intel tile. Lightmatter (photonic fabric) is the member link.

## Note for the coordinator
- The "−75% vs GDDR7" and "1.2 pJ/bit" can both hold only if GDDR7 is ~4.8 pJ/bit at the system level. That is plausible, but the GDDR7 reference is not cited anywhere on the page. Cite it or drop it.

## V1 verbatim additions (audit item 4)
- "Higher-SKU Eventide processors — Core Ultra 500 and Xeon 500 — add a third dual-channel memory controller supporting standard DDR6-9600+ or LPDDR6X-10400 memory, providing up to an additional 1 TB of conventional DRAM for a total unified capacity of 2 TB."
- "DDR6-9600 vs DDR5-6400 (PRIOR GEN)": "Transfer rate +50%", "BW per channel +50%".
- Pipeline: "The pipeline has four tiers : NVMe storage streams game assets at PCIe 6.0 speeds into DDR6 staging memory. The memory scheduler pre-fetches anticipated assets from DDR6 into ZAM runtime memory based on the application's access patterns."
- Badges: "4-tier data pipeline", "Zero stutter, predictive pre-fetch".
