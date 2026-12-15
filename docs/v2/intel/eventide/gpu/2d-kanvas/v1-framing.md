# 2D Kanvas (2DKR) V1 framing (verbatim)

Source: `Intel/Eventide/GPU/2DKanvas/index.html` (page: "2D Kanvas — Eventide Deep Dive"), plus the 2DKR rows of the Eventide index.

## Page head
- Kicker: "Ancillary Tile · Intel 14A-E · 2DKR · Architecture Deep Dive"
- Headline: "2D KANVAS RENDERER"
- Lede: "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers. Every transistor dedicated to one mission: rendering the desktop at sub-millisecond latency while consuming less than a watt."
- Stat tiles: "<1W Active Power Draw — Entire tile under load", "0 3D ALUs — Pure 2D silicon", "<0.3ms Frame Latency — Desktop composition", "14A-E Process Node — Intel efficiency node".
- Chips: "Intel 14A-E", "Modernised Blitter Engine", "Zero 3D ALUs", "Sub-ms UI Latency", "<1W Active".

## Design philosophy · "WHY DEDICATED 2D SILICON"
- "Every modern GPU — from integrated to discrete — wastes significant silicon area and power budget on desktop composition."
- "This is architectural waste."
- "By moving all 2D composition to a dedicated tile built on Intel 14A-E, the Eventide APU achieves something no competitor can: the desktop is completely invisible to the 3D GPU."
- "During gaming, the Arc Elementalist Xe5 dedicates 100% of its shader array, memory bandwidth, and thermal budget to the 3D workload..."
- Spec table: "Architecture: Scanline-based 2D pipeline", "3D ALUs: None (0)", "Blitter engine: Modernised, hardware-accelerated", "Alpha blend units: 8 parallel", "Overlay layers: 16 hardware layers", "Max resolution: 8K60 per output", "Active power: <1W (full desktop load)", "Idle power: <0.1W (static desktop)", "Die area: ~4 mm² (Intel 14A-E)".

## Pipeline · "THE SCANLINE MACHINE"
- "The 2DKR operates on a fundamentally different rendering model than any GPU."
- "Where GPUs tile-rasterize triangles in parallel, the 2DKR processes rectangles scanline-by-scanline — the natural unit of 2D window composition. This isn't a compromise; it's an optimization."
- "The scanline model processes these operations in a single clock cycle per line, with zero triangle setup overhead."
- "The Modernised Blitter Engine at the core of the 2DKR is a direct descendant of the blitter hardware that powered every PC from the IBM PC/AT onward — re-engineered for 8K HDR composition with hardware alpha blending, gamma-correct sub-pixel anti-aliasing, and a 16-layer overlay compositor."
- Stage strip: "1 CMD FETCH → 2 RECT DISPATCH → 3 SCANLINE RAST → 4 ALPHA BLEND (8-unit parallel) → 5 OVERLAY COMP (16-layer) → 6 DISPLAY OUT ('Direct scanout to panel')".
- "The display controller reads directly from the overlay compositor's output buffer — eliminating the copy-to-framebuffer step that plagues GPU-based composition."

## Power · "INVISIBLE POWER"
- "The 2DKR consumes less than one watt under full desktop composition load — rendering windows, compositing alpha-blended overlays, running smooth 120Hz scrolling, and driving animated taskbar elements. Under static desktop (no movement), power drops below 100 milliwatts."
- "a discrete GPU in 'desktop idle' still draws 5–12 watts maintaining its 3D pipeline, shader array, and memory controller in a ready state."
- Table: "Full composition load <1W", "Static desktop <0.1W", "Overlay during gaming 0W GPU overhead", "120Hz scroll smoothing <0.5W", "Peak (all 16 layers, 8K, HDR) ~0.8W".
- Compare: "Desktop idle W −85%", "UI frame latency −92%", "GPU freed for 3D 100%", "Overlay GPU cost 0W".

## API routing · "TWO PIPELINES, ZERO CONTENTION"
- "The Eventide driver stack implements hardware-level API routing that separates 2D and 3D rendering at the command level."
- "This split happens at the API layer, before command buffer submission, with zero latency overhead."
- "No mode switches. No shader preemption. No pipeline stalls. No resource contention."
- Routing list: "DirectComposition / DWM → 2DKR", "DXGI overlay surfaces → 2DKR (game overlays, stream widgets)", "Windows.UI.Composition → 2DKR", "Direct3D 11/12 → Arc Xe5 / Xe4E", "Display scanout → 2DKR (final output compositing)".

## Eventide index (2DKR rows)
- "The 2DKR handles every pixel you see when you're not gaming — windows, taskbar, overlays, scrolling — at sub-millisecond latency and under a watt."
- Table: "Architecture: Modernised Blitter Engine · scanline pipeline", "Power <1W active · <0.1W idle · 0W GPU overhead", "Process Intel 14A-E · ~4 mm²", "Role Desktop composition · game overlays · API routing".
- Tile mosaic: "Tiles built on 14A-E ... 2DKR ... Display partial logic".
