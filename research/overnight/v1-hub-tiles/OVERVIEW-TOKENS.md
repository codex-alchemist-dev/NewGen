# The Overview (hub) number tokens handed over by the CPU/GPU/SKU folder

Overnight research (not V2). The sibling folder's second sweep ([gpu/09-second-sweep.md](../v1-cpu-gpu-sku/gpu/09-second-sweep.md)) found 25 number tokens on the Overview that it had not cross-checked, and passed them to this folder. This file analyses each one. Nothing here is decided.

**Re-run first:** I re-ran the same kind of token check against *both* folders together. Of 171 number-with-unit tokens on the hub, every one except "+200%" now appears somewhere in the two folders' research. The pass below gives each handed-over token a verdict with its arithmetic or source.

**Verdicts:** ✓ holds · ≈ holds after rounding · ⚑ stronger than today's norm (a strength to keep).

## FOveros 2.0

| Token (hub, verbatim) | Check | Verdict |
|---|---|---|
| "448 Tbps of aggregate bandwidth at 0.08 pJ/bit — a 31× efficiency gain over equivalent electrical links" / "×31 Signal efficiency vs Cu" | 2.5 / 0.08 = 31.25, using the hub's own "~2.5 pJ/bit electrical" | ✓ |
| "PAM-8 silicon photonic ring modulators; 1310nm wavelength" | 1310 nm is the standard O-band for silicon photonics (✓). Shipping optical links mostly use PAM-4. PAM-8 packs 3 bits/symbol at a tighter SNR budget, an ambitious but real choice for short, low-loss on-package reaches | ✓ / ⚑ (stronger than today's norm) |
| "because photons travel faster through the waveguide medium than electrons through copper at scale, tile-to-tile signaling latency drops by ~70%" / "−70% Tile-to-tile latency" | Holds, as already ruled by the coordinator in round 1: "copper at scale" means RC-limited repeated wires (~50 ps/mm) against a silicon-nitride waveguide (~7 ps/mm). Cross-check with the hop model: 0.63 ns inner-ring and 0.84 ns edge-to-edge are 58–69% below a ~2 ns electrical die-to-die link (UCIe class), matching "~70%" | ✓ |

## Kache Kore

| Token | Check | Verdict |
|---|---|---|
| "Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB" | 4 GB = 4,096 MB (U9, I9, X9; X7 is 3 GB, sibling CA-2). AMD's 192 MB is real (Ryzen 9 9950X3D2, web-checked earlier; see coordinator-mistakes #8) | ✓ |
| "×40 vs AMD 3D V-Cache size" | 4,096 / 96 MB (one CCD's L3 with V-Cache) = 42.7 → "×40" rounds down. Against the 192 MB two-CCD part it is 21×. Both readings favour Kache | ≈ |
| "3D V-Cache · 64 MB or 96 MB stacked SRAM" | the real V-Cache die is 64 MB; 96 MB is the CCD's total L3 with it | ✓ |
| "−70% DRAM round-trips for hot worksets", "100% APU-unified", "1% low frametime stability" | qualitative marketing figures with no stated basis; consistent with the bLLC story | ✓ (claim) |
| "L3 CACHE CONTENTS · 96MB · 1,572,864 CACHE LINES · 64B" | 1,572,864 × 64 B = 100,663,296 B = 96 MiB exactly | ✓ |

## Elementalist (vs Xe2 Battlemage)

| Token | Check | Verdict |
|---|---|---|
| "RT rays/clock +200%" (3×) | Real Xe2 RTU: 3 traversal pipelines, 18 box and 2 triangle intersections per unit ([Gamers Nexus](https://gamersnexus.net/news/intel-fights-back-arc-battlemage-xe2-gpus-changing-hyper-threading)). 3× per clock means about 9 pipelines' worth, or 54 box tests per unit, which is plausible for a 2028 RTU and in line with V1's RTU5 BVH4 + prune-array story | ✓ (plausible; G) |
| "Shader IPC +120%" | the same figure is on the Elementalist page | ✓ |
| "AI TOPS/unit +340%" (4.4×) | already analysed by the sibling as GD-9 / M5: it matches no single basis (dense FP4/clk 4.0×, sparse 7.5×, per-unit TOPS 6.6×). Not repeated here | → sibling |

## Killer S1

| Token | Check | Verdict |
|---|---|---|
| "Max Configuration 2× S1 — 8 total bands", "Up to 11.5 Gbps combined" | Intel's real Wi-Fi 7 BE200 is 5.8 Gbps (2×2, 320 MHz, 4096-QAM; [Intel](https://www.intel.com/content/www/us/en/products/details/wireless/wi-fi-7-series.html)). 2 × 5.76 = 11.5 Gbps, so this is exactly two best-in-class Wi-Fi 7 radios | ✓ |

## I/O

| Token | Check | Verdict |
|---|---|---|
| "Thunderbolt 6 · 160 Gbps sym · 240 Gbps boost" | exactly 2× TB5's 80 / 120 Gbps | ✓ |
| "Up to 4× TB6 / USB4 Gen 5 ports" | 4 × 160 = 640 Gbps symmetric, 80 GB/s, which a PCIe 6.0 ×16-class backhaul can carry. The TB5/TB6, PCIe 6/7 and "USB4 Gen 5" naming conflicts are already logged (CROSS-CHECKS rows 92–94, OPEN-QUESTIONS #36) | ✓ |
| "PCIe 6.0 ×4 feeds NVMe at up to ~24 GB/s" | PCIe 6.0 ×4 is ~32 GB/s raw per direction, so ~24 GB/s is ~75%, a realistic SSD ceiling | ✓ |

## Audio (SoRT / AcoustX)

| Token | Check | Verdict |
|---|---|---|
| "0.0% frame cost — 118mW for what costs a CPU 1.8W" | 1,800 / 118 = 15.3× | ✓ |
| "compat.h recompiles Steam-Audio-era titles at 94% lower power" | 1 − 118/1,800 = 93.4%, so the hub rounds up to 94%. The AcoustX page's own benchmark is the source of record; at 93% the claim is safely true | ≈ |

## LPNPU

| Token | Check | Verdict |
|---|---|---|
| "The LPNPU (88 TOPS, <1.4W, always-on)" | 88 / 1.4 = 63 TOPS/W, the number tile-tech N1 explains with CIM weight banks. Above the ISSCC 2026 digital CIM at 62.84 TOPS/W at 8b (SPECULATION-LOOP-2) | ✓ |

## Chart ticks (from SVGs, not in the text extract)

"0.2×", "0.8×", "4 W" (the Lunar Eclipse PPW chart axes) and "1% low" are axis labels. No check is needed.

## The one token neither folder had covered
"RT rays/clock +200%" is now covered above.
