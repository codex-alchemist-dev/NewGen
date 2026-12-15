# 2D Kanvas V2 surpass list (14A-E, 2DKR; area pending Francis: V1 ~4 mm², proposed 9.6 mm²)

Goal: make the "under a watt" claim hold for real content, not only for a static desktop. The surpass list is built to make K2 and K3 in the ledger true by design.

| # | Tech | Precedent | Numbers it buys | Label |
|---|---|---|---|---|
| Z1 | **Damage-limited composition**: only regions that changed are re-blended, each frame | Damage-region composition in shipping compositors; eDP PSR2 selective update | Power scales with damaged area. A 1000 × 300 window at 8K is 0.9% of the frame (ledger arithmetic). This is what makes the 1 W figure honest | G (method) |
| Z2 | **Lossless framebuffer compression on the layer path** | GPU framebuffer and color compression, shipping on Intel and AMD | Cuts DRAM traffic. The 127 GB/s case from the ledger falls by the compression ratio (est. 1.5 to 3×, not measured). Brings the DRAM-read case closer to 1 W | G (method) / S (ratio) |
| Z3 | **Panel self-refresh handoff**: with no damage, the display tile holds the static frame and 2DKR sleeps | eDP PSR and PSR2 | Static desktop below 0.1 W (V1 figure), with 2DKR fully gated | G |
| Z4 | **Glyph and text cache**: glyphs are rasterised once and blitted after that | Glyph caches in GPU text stacks | Fewer blends per glyph on text-heavy frames (est.). Makes the "UI latency" claim more plausible on terminals and editors | G (method) |
| Z5 | **Per-layer power gating**: the 16 overlay pipes gate off when idle | Block gating (see Druid S2) | An idle overlay costs near zero. Most of the 16 layers are idle most of the time (est.) | G (block) |
| Z6 | **Span-based scanline rasteriser** (rewrite of K3): spans per row, not one cycle per row | Span raster | Makes the 8-unit blend array match 8K line throughput: 960 clocks per line is the cost, so line time is a budget, not a single cycle | G (method) |
| Z7 | **Line-streamed hand-off to the display tile** | Elementalist scan-order sliced rendering (api-feature-audit.md) | Sub-ms line latency. Whole-frame 0.3 ms is not claimed | S |
| Z8 | **Dirty-layer scheduling**: a layer only enters the blend chain when it changes | Multi-plane overlay (MPO) | Cuts the 16-layer worst case to the number of changed layers (est.) | G (method) |
| Z9 | **Gaming overlay path**: HUD, Steam, Discord and capture overlays go to 2DKR; their cost to the GPU is 0 GPU watts | MPO and game overlays | Keeps overlays off the Elementalist clock and tile power | G (design) / S (driver split, see K14) |
| Z11 | **Worst-case traffic route** (coordinator ruling Q1): lossless layer compression, static-layer residency in on-tile SRAM or Kache, and damage tracking in HW | Same as Z1 and Z2 | Cuts the 127 to 255 GB/s worst case, about 1.2 to 2.4 W at ZAM's 1.2 pJ/bit. Worst case stays a separate row | G (method) / S (numbers) |
| Z10 | **Flip and presentation timing counters on the display tile** (not 2DKR) | Elementalist api-feature-audit.md (kept, display tile) | Keeps the 2DKR free of scan-out logic | G (design) |

## What this list does not do
- It does not add scan-out to 2DKR. Display stays on its own tile.
- It does not add 3D. Zero 3D ALUs stays.
- It does not change the area; the 9.6 mm² proposal awaits Francis.

## Open for the coordinator (OPEN-QUESTIONS.md, Q1 and Q2)
- Whether the page states "under a watt" only for damage-limited composition, with the full-screen worst case as a separate row.
- Whether K3 is rewritten as "per span" and the 960-clock line budget is shown.
