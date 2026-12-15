# 2D Kanvas V1 claims ledger

Area: V1 record is **~4 mm²** on 14A-E. **9.6 mm²** is proposed by the coordinator, awaiting Francis. Scan-out is **not** in the 2DKR (kept decision: display is its own tile).

## Arithmetic used in this ledger
- 8K = 7680 × 4320 = 33.2 Mpx. At 60 Hz that is 1.99 Gpx/s.
- 16 full-screen layers at 8K60 = 3.2 × 10^10 layer-pixel blends per second.
- With 8 alpha units, that needs about 4.0 × 10^9 blends per unit per second. One blend per clock means about 4 GHz per unit.
- One 8K line is 7680 px. At 8 alpha units that is 960 clocks per line, not one.
- If every layer is re-read from DRAM at 4 bytes per pixel: 16 × 1.99 Gpx/s × 4 B ≈ 127 GB/s. At a few pJ per bit, that traffic alone is around 1 W or more. The "<1 W" figure only holds if the frame is damage-limited, compressed, and kept on die.
- A 1000 × 300 window at 8K is about 0.9% of the frame.

| # | V1 claim | Mechanism | Precedent | Gap | Label |
|---|---|---|---|---|---|
| K1 | "Zero 3D ALUs. Zero shaders. Zero Z-buffers." | Fixed-function 2D path | Fixed-function 2D blit and overlay blocks are standard | None; the claim is true by design | G |
| K2 | "<1W active" at "full desktop load", "Peak (all 16 layers, 8K, HDR) ~0.8W" | Blend array, line buffers, FB path | Overlay planes and compositors are standard | The arithmetic above: 16 full-screen layers at 8K60 needs about 4 GHz per alpha unit, and about 127 GB/s of traffic if DRAM is read. Only damage-limited, compressed, on-die composition closes this. The page's "peak" figure is therefore a dirty-rect figure, and the page must say so | S (coordinator physics; the key open item) |
| K3 | "processes these operations in a single clock cycle per line" | Per-line scan | Span-based scanline raster is standard | 7680 px / 8 units = 960 clocks per 8K line. The claim is wrong as written. It can be restated as "per span" | P (rewrite) |
| K4 | "<0.3ms frame latency"; "sub-millisecond UI latency" | Line-streamed output | Line-streamed or sliced scan-out is standard in display pipelines | "Frame latency" needs a definition. Scan-order slicing (Elementalist api-feature-audit.md) can make a sub-ms line latency plausible. A full 8K frame in 0.3 ms is not | S |
| K5 | "<0.1W static desktop" | Panel self-refresh stops the pipeline | Panel self-refresh (PSR and PSR2 selective update) is shipping on eDP | Works if the static frame is held by the panel. Needs the display-tile handshake | G (with PSR) |
| K6 | "8K60 per output" | Display link | Needs a compressed display link at 8K60 HDR | The display tile's PHY must carry it. Specified on the display tile, not here | P |
| K7 | Stage 6 "Direct scanout to panel"; "display controller reads directly from the overlay compositor's output buffer" | Scan-out inside 2DKR | None | Conflicts with the kept decisions: 2DKR has no scan-out, and display is its own tile. Re-route to a frame handoff into the display tile | P (rewrite: "hands frames to display tile") |
| K8 | "16 hardware layers", "layer switching is instantaneous (no framebuffer rebuild)" | Overlay planes | Multi-plane overlay (MPO) is shipping | Count of 16 is a design choice. Only dirty layers should be blended | G (MPO) / S (16) |
| K9 | "8 parallel" alpha units | Blend array | Standard | Tied to K2 and K3 | G (design) / see K2 |
| K10 | "gamma-correct sub-pixel anti-aliasing" | Filter path | Standard in text rendering | None | G |
| K11 | "Modernised Blitter Engine ... a direct descendant of the blitter hardware that powered every PC from the IBM PC/AT onward" | History | Hardware blitters appear on PC graphics cards in the early 1990s (2D accelerators). The PC/AT itself had no GPU blitter, to my knowledge | Factual claim that looks wrong. Verify before any page copy | P (fix the history line) |
| K12 | "−85% desktop idle W", "−92% UI frame latency", "Desktop idle: discrete GPU draws 5–12 W" | Comparison | None | No baseline cited. The 5–12 W range needs a source | S (cite or drop) |
| K13 | "Overlay GPU cost 0W"; "0W GPU overhead" | Accounting | None | True only for GPU watts. 2DKR still draws power. Say "0 GPU watts" | G (wording) |
| K14 | Driver API routing "with zero latency overhead" | Driver split | Hybrid routing is standard | "Zero" is not measurable. The routing policy lives in the NewGen driver, not in the 2DKR | S (driver thread) |
| K15 | "No mode switches. No shader preemption. No pipeline stalls." | Two pipelines | Standard | Depends on K14 | S |
| K16 | "Scanline" as "the natural unit of 2D window composition" | Framing | Windows are axis-aligned rectangles | Framing only | G (framing) |

## Summary for the coordinator
- K2 and K3 are the two items that change a number on the page. K7 changes an architecture claim.
- K11 is a history line to fix before publishing.
- Area is pending Francis: V1 record ~4 mm², proposed 9.6 mm². Change only after his decision.
