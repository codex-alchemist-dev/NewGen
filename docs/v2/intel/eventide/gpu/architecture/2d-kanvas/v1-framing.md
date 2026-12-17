# 2D Kanvas V1 framing (verbatim)

Source of truth for what V1 already says. Nothing below may be re-proposed as new in V2.
Read in full: `Intel/Eventide/GPU/2DKanvas/index.html` (main). Scanned for 2DKR / 2D Kanvas / 2DKanvas / blitter: Eventide hub (`Intel/Eventide/index.html`), Thread Director page, Elementalist page, Druid page, Display tile page, all six family pages, all 108 SKU pages, `scripts/generate-eventide-skus.js`, `scripts/eventide-sku-model.js`, `scripts/generate-eventide-family-pages.js`, `Intel/Eventide/assets/tile-catalog.js`, `tile-sizes.js`, `spec-engine.js`.

## 1. 2DKanvas page: identity lines

- Title: "2D Kanvas — Eventide Deep Dive"
- Eyebrow: "Ancillary Tile · Intel 14A-E · 2DKR · Architecture Deep Dive"
- Hero: **"2D KANVAS RENDERER"**
- Lede: "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers. Every transistor dedicated to one mission: rendering the desktop at sub-millisecond latency while consuming less than a watt."
- Badges: "Intel 14A-E" · "Modernised Blitter Engine" · "Zero 3D ALUs" · "Sub-ms UI Latency" · "<1W Active"
- Hero stats: "<1W Active Power Draw — Entire tile under load" · "0 3D ALUs — Pure 2D silicon" · "<0.3ms Frame Latency — Desktop composition" · "14A-E Process Node — Intel efficiency node"

## 2. Section "Design Philosophy · Separation of Concerns" — "WHY DEDICATED 2D SILICON"

- "Every modern GPU — from integrated to discrete — wastes significant silicon area and power budget on desktop composition. Window borders, taskbar animations, scrolling text, and notification overlays all compete for the same 3D pipeline used by games and compute workloads. This is architectural waste."
- "The 2D Kanvas Renderer eliminates it entirely. By moving all 2D composition to a dedicated tile built on Intel 14A-E, the Eventide APU achieves something no competitor can: the desktop is completely invisible to the 3D GPU."
- "During gaming, the Arc Elementalist Xe5 dedicates 100% of its shader array, memory bandwidth, and thermal budget to the 3D workload — while the 2DKR silently handles the Steam overlay, the Discord notification, the taskbar clock, and the FPS counter. No context switches. No shader preemption. No stolen cycles."
- Spec table: Process Intel 14A-E · Architecture Scanline-based 2D pipeline · 3D ALUs None (0) · Shaders None (0) · Z-buffer None · Blitter engine Modernised, hardware-accelerated · Alpha blend units 8 parallel · Overlay layers 16 hardware layers · Max resolution 8K60 per output · Active power <1W (full desktop load) · Idle power <0.1W (static desktop) · Die area ~4 mm² (Intel 14A-E)

## 3. Section "Pipeline Architecture · Modernised Blitter Engine" — "THE SCANLINE MACHINE"

- "The 2DKR operates on a fundamentally different rendering model than any GPU. Where GPUs tile-rasterize triangles in parallel, the 2DKR processes rectangles scanline-by-scanline — the natural unit of 2D window composition. This isn't a compromise; it's an optimization."
- "Desktop windows are axis-aligned rectangles. Scrolling is a vertical shift. Text rendering is a horizontal blit. The scanline model processes these operations in a single clock cycle per line, with zero triangle setup overhead."
- "The Modernised Blitter Engine at the core of the 2DKR is a direct descendant of the blitter hardware that powered every PC from the IBM PC/AT onward — re-engineered for 8K HDR composition with hardware alpha blending, gamma-correct sub-pixel anti-aliasing, and a 16-layer overlay compositor."
- Six stages: "STAGE 1 CMD FETCH Command ring buffer read" · "STAGE 2 RECT DISPATCH Rectangle decomposition" · "STAGE 3 SCANLINE RAST Line-by-line rasterization" · "STAGE 4 ALPHA BLEND 8-unit parallel alpha composite" · "STAGE 5 OVERLAY COMP 16-layer overlay stack" · "STAGE 6 DISPLAY OUT Direct scanout to panel"
- "The overlay compositor supports 16 hardware layers — each independently scrollable, alpha-blendable, and addressable. The taskbar, notification center, Start menu, and in-game overlays each occupy their own layer. Layer switching is instantaneous (no framebuffer rebuild), and the display controller reads directly from the overlay compositor's output buffer — eliminating the copy-to-framebuffer step that plagues GPU-based composition."

## 4. Section "Power Efficiency · Desktop Without Cost" — "INVISIBLE POWER"

- "The 2DKR consumes less than one watt under full desktop composition load — rendering windows, compositing alpha-blended overlays, running smooth 120Hz scrolling, and driving animated taskbar elements. Under static desktop (no movement), power drops below 100 milliwatts."
- "Compare this to GPU-based desktop composition on competing platforms: a discrete GPU in "desktop idle" still draws 5–12 watts maintaining its 3D pipeline, shader array, and memory controller in a ready state. The 2DKR has no 3D pipeline to power, no shader array to idle, no high-bandwidth memory to keep warm. It draws only what 2D composition demands — and 2D composition demands almost nothing."
- "The result: during gaming, the desktop overlay adds zero watts to the GPU power budget. The FPS counter, the Discord overlay, the stream chat widget — all rendered by the 2DKR, all invisible to the Arc Elementalist's thermal envelope."
- "vs GPU-BASED DESKTOP COMPOSITION": Desktop idle W −85% · UI frame latency −92% · GPU freed for 3D 100% · Overlay GPU cost 0W
- Power table: Full composition load <1W · Static desktop <0.1W · Overlay during gaming 0W GPU overhead · 120Hz scroll smoothing <0.5W · Peak (all 16 layers, 8K, HDR) ~0.8W

## 5. Section "API Routing · Game Header Split" — "TWO PIPELINES, ZERO CONTENTION"

- "The Eventide driver stack implements hardware-level API routing that separates 2D and 3D rendering at the command level. When a game runs, the driver identifies 2D overlay surfaces — HUD elements, Steam overlay, Discord chat, system notifications, video capture widgets — and routes them to the 2DKR's command queue. 3D draw calls, compute dispatches, and ray tracing commands route to the Arc GPU pipeline."
- "This split happens at the API layer, before command buffer submission, with zero latency overhead. The game sees a single GPU; Windows sees a single display adapter. But internally, two independent silicon pipelines execute simultaneously, each optimized for its workload class. No mode switches. No shader preemption. No pipeline stalls. No resource contention."
- Routing table: DirectComposition / DWM → 2DKR (all desktop compositing) · DXGI overlay surfaces → 2DKR (game overlays, stream widgets) · Windows.UI.Composition → 2DKR (UWP/WinUI animations) · Direct3D 11/12 → Arc Xe5 / Xe4E (3D rendering) · Vulkan → Arc Xe5 / Xe4E (3D rendering) · DirectCompute / OpenCL → Arc Xe5 / Xe4E (GPU compute) · Video decode (H.266/AV1) → Media Engine (shared) · Display scanout → 2DKR (final output compositing)

## 6. Eventide hub (`Intel/Eventide/index.html`)

- Package diagram label: "2DKR".
- 14A-E card: "Tiles built on 14A-E: MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic".
- Graphics section: "Three GPU architectures. One for everything." "Eventide houses three distinct graphics architectures: Arc Elementalist for extreme performance, Arc Druid for sustained efficiency, and the 2D Kanvas Renderer for zero-cost desktop composition." "Each operates on dedicated silicon — freeing every transistor to do exactly what it was designed for."
- 2DKR card: "Intel® · Ancillary Tile" · "2D Kanvas Renderer" · "2DKR · Intel 14A-E · Dedicated 2D Silicon" · "Purpose-built silicon for all desktop GUI composition. Zero 3D ALUs. Zero shaders. Zero Z-buffers." · "The 2DKR handles every pixel you see when you're not gaming — windows, taskbar, overlays, scrolling — at sub-millisecond latency and under a watt. During gaming, it renders all 2D overlays with zero GPU overhead, freeing the Arc Elementalist and Druid entirely for 3D workloads." · Architecture "Modernised Blitter Engine · scanline pipeline" · 3D capability "None — pure 2D acceleration" · Power "<1W active · <0.1W idle · 0W GPU overhead" · Process "Intel 14A-E · ~4 mm²" · Role "Desktop composition · game overlays · API routing" · Desktop idle W −85% · UI frame latency −92% · GPU freed for 3D 100%
- Display Engine: "The Eventide Display Engine unifies all display output from every GPU tier — Elementalist, Druid, and 2DKR — through a single centralised controller tile. No GPU-to-GPU frame copies, no MUX switch, no awkward GPU ownership per display. Any GPU handles any display simultaneously: Wallpaper Engine on LPiGPU, desktop UI on 2DKR, and a game on HPiGPU — all concurrently, with zero contention." iDP 1.0 "capable of 16K at 1200Hz on a single cable"; "iDP Color Depth Up to 96-bit (RGB+MCY)".
- Families: Core 500 "2DKR, MFX QuickSync"; Core i500 "2DKR, MFX QuickSync, IPU" next to "F-suffix: no GPU at all"; Atom 500 "Compact LPiGPU (Arc Druid) + 2DKR compositor" and "just 2DKR-first efficiency"; Atom Ultra 500 "Bigger LPiGPU (Arc Druid) class + 2DKR".
- AFFINITY: "2D Kanvas keeps scrolling silky while GPUs sleep, FOveros 2.0 cuts power to entire tiles (dark fiber-optic interconnects leak nothing), the display drops below the industry 1Hz floor to true refresh-on-demand". Supersaver: "Active silicon LPE cores only" · "All other tiles Full power-cut" · "Display 0Hz refresh-on-demand" · "2DKR Sole display renderer". Efficiency: "Arc Druid Ultra-low standby" · "2DKR Primary display renderer".

## 7. Thread Director page

- Latency table: "GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns — Frame-end detection, display tile redirect".
- Frame Classification: "Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark. Complex shaders detected last frame? Druid DVFS is pre-scaled before the next command buffer arrives."
- "Eventide has a hardware accelerator for everything — 3D on Druid and Elementalist, 2D on Kanvas, media on MFX, …"
- Context 01: "LP Island first. Compute tile dark, E1080 tiles dark, 2D Kanvas owns the display path. Every SKU — including the biggest Xeon 9 — can live here."
- "Smoothness-First Arbitration: Under any envelope, UI threads outrank everything. 2D Kanvas composites scrolling while the GPUs sleep, and input latency is a budget line the Thread Director refuses to cut — at 0.5W or 2,000W."
- "Detects workloads better served by an accelerator and escalates to Arc E1080, Druid, 2D Kanvas, HNPU, or LPNPU — without a driver round-trip."

## 8. Elementalist page

- Compounding table: "2DKR offload 1.04×".
- "2DKR Contribution · Minor, Honest Multiplier. The 2D Kanvas Renderer pulls UI, HUD and overlay compositing out of the 3D pipeline entirely. That is worth a real but small +3–5% effective 3D throughput — the 1.04× term above. It is listed as its own line precisely because it should not be folded into the larger multipliers to inflate them."

## 9. SKU pages, generator and catalogue

- Every one of the 108 SKU pages has "Graphics — 2DKanvas (2D)": "2DKanvas (2DKR) is purpose-built 2D silicon — zero 3D ALUs, zero shaders, zero Z-buffers. Every transistor is dedicated to rendering the desktop at sub-millisecond latency for well under a watt, so the 3D GPU tiles can power down entirely at idle." Rows: Tile 2DKanvas (2DKR) · Process Node Intel 14A-E · Function "Dedicated 2D/GUI compositor; no 3D ALUs" · Blitter Engine "Modernised hardware blend/scale/composite pipeline" · Typical Power "< 1W sustained desktop composition" · Enables "Full desktop responsiveness with every 3D GPU tile powered off".
- Tooltip: "2D Kanvas Renderer — a shader-free 2D compositing tile that lets 3D GPU tiles power down entirely at idle."
- "Lithography (Ancillary): Intel 14A-E · MFX, IPU, 2DKR, I/O, Klangkerne, PSM, Killer S1, Display, GNA".
- Display rows: "Unified Display Engine — Any GPU tile (Elementalist, Druid, 2DKanvas) can drive any output — no MUX switching, no GPU-to-GPU frame copy".
- Druid row on SKU pages: "Function Always-on low-power 3D + desktop composition fallback".
- `eventide-sku-model.js` Core i500: "Arc Druid only (F-suffix = no iGPU at all) … has IPU/2DKR/MFX."
- Family generator: Core 500 "Arc® Druid low-power iGPU + 2DKanvas compositor"; Core i500 "2DKanvas, MFX QuickSync, IPU camera pipeline"; Atom 500 "Arc® Druid LP iGPU + 2DKanvas frame-level routing" and sub "The Eventide architecture in a phone SoC — LP Island, Arc Druid, 2DKanvas, Thread Director"; Atom Ultra 500 "Bigger Arc® Druid class than Atom 500 + 2DKanvas".
- `tile-catalog.js` kanvas2d: tagline "Purpose-built 2D silicon. Zero shaders. Zero waste."; short "A dedicated desktop-compositing tile with no 3D ALUs at all — the entire chip exists to draw 2D UI at sub-millisecond latency for under a watt."; detail "2DKanvas takes over desktop composition, window management and static-UI rendering so the 3D GPU tiles can power all the way down." "A modernised Blitter Engine handles blend, scale and composite operations natively — no shader cores are present on this die at all." "Enables true zero-3D-GPU idle states: full desktop responsiveness with every Elementalist tile and Arc Druid completely powered off." Display entry: "any Elementalist tile, Arc Druid, or 2DKanvas can drive any output — no MUX switching, no added latency."
- `tile-sizes.js`: `kanvas2d: nm2(5600000, 6600000)` (5.6 × 6.6 mm render box before node density; a drawing size, not a spec).

## 10. Already in V1, so never re-propose

Dedicated 2D tile with no 3D ALUs, shaders or Z-buffer · scanline rect pipeline and modernised blitter · 8 alpha-blend units · 16 hardware overlay layers, each scrollable and alpha-blendable · gamma-correct sub-pixel AA · HDR composition · API routing of DWM / DirectComposition / DXGI overlays / Windows.UI.Composition to 2DKR · overlays during gaming at 0 W GPU cost · <0.1 W static desktop · Refresh On Demand to 0 Hz (hub/TD) · TD frame classification and Druid ↔ 2DKR path swap · "any GPU drives any output" through the shared Display Engine · 2DKR as sole renderer in Supersaver.
