# HNPU (Intel 04A): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "256 TOPS. On the World's Most Advanced Node."
- "The HNPU is the primary AI compute engine for on-device LLM inference, Copilot+ compliance, real-time upscaling, and heavy background AI workloads."
- Badges: "Intel 04A", "256 TOPS", "INT2→FP32", "OpenVINO 5.0", "XeSS 5.0", "Sole Intel IP"
- Stats: "256 TOPS Peak Throughput", "32 MB Scratchpad SRAM", "7 Precision Modes", "344 TOPS w/ LPNPU"
- "Generation-on-Generation: vs Lunar Lake NPU 4.0" / "Eventide HNPU vs Lunar Lake 120 TOPS: +112% uplift"

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| H1 | 256 TOPS INT2 peak | KEEP (S for silicon) | Peak throughput claim, no tile-level evidence given |
| H2 | "INT2 ... 4× the effective throughput of INT4 at the same silicon area" | FLAG | Own table says INT2 256T vs INT4 180T = 1.42x, not 4x |
| H3 | AI Throughput row: "64 TOPS (FP16)" | PROPOSED (awaiting Francis) | Precision table says FP16 48T. Pick 48 TOPS (table), fix headline row |
| H4 | "~6–8 W sustained; ~12–14 W turbo" | KEEP | 256 TOPS / 7 W = ~37 TOPS/W, page says ~35 |
| H5 | "On-device LLM ... 7B–13B parameter models" real time | PROPOSED (awaiting Francis) | 32 MB SRAM cannot hold weights. A 7B model at INT2 is ~1.75 GB, so weights stream from ZAM. Rewrite the claim |
| H6 | "model size stays under 64 MB, fitting entirely in tile SRAM" | KEEP (narrow) | Applies only to the XeSS model (32-48 MB) |
| H7 | "Copilot+ compliance: 256 TOPS = 6.4× minimum 40 TOPS" | KEEP | 256/40 = 6.4, arithmetic correct. Copilot+ names are a Microsoft spec: verify current threshold |
| H8 | "+112% uplift" vs Lunar Lake 120 TOPS | FLAG (minor) | 256/120 = +113%. Round to +113% |
| H9 | "3× perf/watt: ~35 TOPS/W vs ~12" | KEEP | 2.9x, label as "~3×" |
| H10 | Hardware Thread Director escalation: LPNPU 0.3–0.5 W, HNPU 6–12 W, GPU XMX5 | KEEP | Power budgets are S until tile sim exists |
| H11 | "Model inference runs entirely on the HNPU's tile array, freeing GPU XMX5" | KEEP | Architecture claim |

## Kept decisions that touch HNPU
- 04A node (the only compute node that is not 06E on this tile). Unchanged.
- All tile-to-tile data is photonic (Foveros 2.0). HNPU reads weights from ZAM over the photonic link, not PCIe.

## Surpass list (per tile, with precedent)
1. Weights-in-ZAM streaming at 42 TB/s peak X9 (S). Precedent: HBM4 is JEDEC-final at up to 8 Gb/s per pin, about 2 TB/s per stack (G, JESD270-4, April 2025). X9's 42 TB/s over 8 stacks is about 5.25 TB/s per stack, which is 2.6x HBM4 per stack (S).
2. Power per token: at 6-8 W for 256 TOPS (~35 TOPS/W) the HNPU is already 3x Lunar Lake NPU 4.0 by V1's own numbers. Keep as V1 claim, label G/S per coordinator physics check.
3. Mixed-precision ladder INT2 to FP32 on one tile (G-style, most NPUs now expose INT4/FP8 paths).
4. Lineage: none (Intel sole IP). Pair with XeSS 5.0 pipeline on Elementalist (G, Intel XeSS path exists).

## Open items for coordinator
- See OPEN-QUESTIONS Q7 (HNPU numbers).

## V1 verbatim additions (audit item 4)
- XeSS timing: "~0.5–1.2 ms per frame (independent of GPU load)"; target resolutions "1440p → 4K, 1080p → 4K, 720p → 1440p native".
- Engine support: "Unreal Engine 5.5+, custom pipelines via OpenVINO"; "XeSS 5.0 is production-ready across AAA titles".
## Record
- V1 headline "64 TOPS (FP16)" and V1 table "FP16 48T" both stand as the record. Proposed fix awaits Francis (Q7).
