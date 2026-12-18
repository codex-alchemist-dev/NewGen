# 2D Kanvas Renderer (2DKR) V2 base: V1 restored

Status: **Dec 18 2026.** Francis rejected every V2 proposal, so this is the V2 base for 2DKR. It is the V1 tile as V1 defines it, with every V1 fact listed in V1-AUDIT.md §1 carried over. It makes no new proposals. One item is superseded, by a decision Francis made himself (§6). The open family-coverage questions are in open-questions.md and have no proposed answers.

Sources: the V1 pages on `main`, quoted in V1-AUDIT.md §1 (2DKR page, hub, family pages, Thread Director, Elementalist, ZAM, LPNPU, SKU block).

## 1. What it is

- 2DKR is an **Ancillary Tile**: "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers. Every transistor dedicated to one mission: rendering the desktop at sub-millisecond latency while consuming less than a watt."
- Its role is "Desktop composition · game overlays · API routing". The hub calls it one of "three distinct graphics architectures": "Arc Elementalist for extreme performance, Arc Druid for sustained efficiency, and the 2D Kanvas Renderer for zero-cost desktop composition."
- Why it exists: "the desktop is completely invisible to the 3D GPU". During gaming, Elementalist keeps "100% of its shader array, memory bandwidth, and thermal budget" for 3D, while the 2DKR handles the Steam overlay, the Discord notification, the taskbar clock and the FPS counter. "No context switches. No shader preemption. No stolen cycles."
- It also lets the 3D GPU tiles "power down entirely at idle" (SKU block): "Full desktop responsiveness with every 3D GPU tile powered off".

## 2. Node and architecture

| Item | V1 |
|---|---|
| Process | **Intel 14A-E** ("Intel efficiency node"; hub: 14A-E is the "most cost-efficient node on package; reduces BOM on non-critical tiles") |
| Die area | **~4 mm²** (Intel 14A-E) |
| Architecture | **Scanline-based 2D pipeline**, the **Modernised Blitter Engine** ("Modernised hardware blend/scale/composite pipeline") |
| 3D ALUs / shaders / Z-buffer | None (0) / None (0) / None |
| Alpha blend units | **8 parallel** |
| Overlay layers | **16 hardware layers**, "each independently scrollable, alpha-blendable, and addressable" |
| Max resolution | **8K60 per output** |
| Composition quality | 8K HDR, hardware alpha blending, gamma-correct sub-pixel anti-aliasing |
| Memory | On the unified ZAM + DDR6 address space ("every byte of ZAM and DDR6 is accessible by every tile — … 2DKR"); Atom uses LPDDR6X with no ZAM and no Kache Kore |
| Lineage (V1 words) | "a direct descendant of the blitter hardware that powered every PC from the IBM PC/AT onward" |

**The scanline machine.** "Where GPUs tile-rasterize triangles in parallel, the 2DKR processes rectangles scanline-by-scanline — the natural unit of 2D window composition." "Desktop windows are axis-aligned rectangles. Scrolling is a vertical shift. Text rendering is a horizontal blit." Each of these takes "a single clock cycle per line, with zero triangle setup overhead."

**The six stages:**

| Stage | What it does |
|---|---|
| 1 CMD FETCH | Command ring buffer read |
| 2 RECT DISPATCH | Rectangle decomposition |
| 3 SCANLINE RAST | Line-by-line rasterization |
| 4 ALPHA BLEND | 8-unit parallel alpha composite |
| 5 OVERLAY COMP | 16-layer overlay stack |
| 6 DISPLAY OUT | V1: "Direct scanout to panel". Superseded, see §6 |

**Layers.** The taskbar, notification centre, Start menu and in-game overlays each sit on their own layer. Layer switching is instantaneous: there is no framebuffer rebuild and no copy-to-framebuffer step.

## 3. Power and latency

| Case | V1 |
|---|---|
| Full composition load | **<1W** |
| Static desktop | **<0.1W** |
| 120 Hz scroll smoothing | **<0.5W** |
| Peak (all 16 layers, 8K, HDR) | **~0.8W** |
| Overlay during gaming | **0W GPU overhead** |
| Frame latency (desktop composition) | **<0.3 ms**; "Sub-ms UI Latency" |

## 4. Comparison: against competitors' GPU composition

V1 compares 2DKR with GPU-based desktop composition on competing platforms: "a discrete GPU in "desktop idle" still draws 5–12 watts maintaining its 3D pipeline, shader array, and memory controller in a ready state."

| Measure | V1 |
|---|---|
| Desktop idle W | −85% |
| UI frame latency | −92% |
| GPU freed for 3D | 100% |
| Overlay GPU cost | 0W |

On Elementalist, 2DKR offload is "a real but small +3–5% effective 3D throughput — the 1.04× term". Elementalist lists it as its own line "precisely because it should not be folded into the larger multipliers to inflate them."

## 5. Routing and scheduling

**API routing ("hardware-level API routing … at the API layer, before command buffer submission, with zero latency overhead"):**

| API | Routed to |
|---|---|
| DirectComposition / DWM | 2DKR (all desktop compositing) |
| DXGI overlay surfaces | 2DKR (game overlays, stream widgets) |
| Windows.UI.Composition | 2DKR (UWP/WinUI animations) |
| Direct3D 11/12, Vulkan | Arc Xe5 / Xe4E (3D rendering) |
| DirectCompute / OpenCL | Arc Xe5 / Xe4E (GPU compute) |
| Video decode (H.266/AV1) | Media Engine (shared) |
| Display scanout | V1: 2DKR (final output compositing). Superseded, see §6 |

**Game header split.** The driver identifies 2D overlay surfaces (HUD, Steam overlay, Discord chat, notifications, capture widgets) and sends them to the 2DKR command queue. 3D, compute and ray tracing go to Arc. "The game sees a single GPU; Windows sees a single display adapter."

**Thread Director:**
- "GPU path swap (Druid ↔ 2D Kanvas) · 100–500 ns · Frame-end detection, display tile redirect"
- "Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark."
- "2D Kanvas composites scrolling while the GPUs sleep"
- "UI threads outrank everything"
- On CASUAL, "2D Kanvas owns the display path"
- Escalation to 2D Kanvas happens "without a driver round-trip"

**Display Engine.** "Any GPU handles any display simultaneously: Wallpaper Engine on LPiGPU, desktop UI on 2DKR, and a game on HPiGPU." On the SKU pages: "Any GPU tile (Elementalist, Druid, 2DKanvas) can drive any output".

## 6. Superseded (Francis's own decision)

| V1 | Replaced by |
|---|---|
| Stage 6 "Direct scanout to panel"; routing "Display scanout → 2DKR (final output compositing)"; "the display controller reads directly from the overlay compositor's output buffer" | **The Display tile owns scan-out** (Francis, Dec 15). 2DKR composes, and the Display tile reads 2DKR's composed output buffer and scans it out. Nothing else about the output path changes. |

## 7. Families (V1 words)

| Family | V1 |
|---|---|
| Atom 500 | "Arc® Druid LP iGPU + 2DKanvas frame-level routing"; LPDDR6X, no ZAM, no Kache Kore; "0.05W Idle floor" |
| Atom Ultra 500 | "Bigger Arc® Druid class than Atom 500 + 2DKanvas" |
| Atom (hub) | "just 2DKR-first efficiency" |
| Core 500 | "Arc® Druid low-power iGPU + 2DKanvas compositor" |
| Core i500 | "2DKanvas, MFX QuickSync, IPU camera pipeline"; hub: "F-suffix: no GPU at all" |
| Core Ultra 500, Core Xeon 500 | Their family pages and the hub family table do not list 2DKR (open question, see open-questions.md) |

Open family-coverage questions are in open-questions.md, for Francis, with no proposed answers.
