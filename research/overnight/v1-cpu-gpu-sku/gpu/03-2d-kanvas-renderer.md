# Dossier: 2D Kanvas Renderer (2DKR), V1

Source: `Intel/Eventide/GPU/2DKanvas/index.html` (main e240fba), verbatim `../verbatim/GPU_2DKanvas.txt`. Overview 2DKR card. Memory: V2 floorplan thread sized 2DKR at 9.6 mm² on 14A-E with **no scan-out** (V2 decision, conflicts with V1's "Display scanout → 2DKR").

## 1. Framing (verbatim)

- Eyebrow "Ancillary Tile · Intel 14A-E · 2DKR · Architecture Deep Dive"; title "2D KANVAS / RENDERER".
- Tagline: "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers. Every transistor dedicated to one mission: rendering the desktop at sub-millisecond latency while consuming less than a watt."
- Badges: "Intel 14A-E" · "Modernised Blitter Engine" · "Zero 3D ALUs" · "Sub-ms UI Latency" · "<1W Active"
- Stats: "<1W Active Power Draw / Entire tile under load" · "0 3D ALUs / Pure 2D silicon" · "<0.3ms Frame Latency / Desktop composition" · "14A-E Process Node / Intel efficiency node"
- Sections: "WHY DEDICATED 2D SILICON" ("This is architectural waste." / "the desktop is completely invisible to the 3D GPU." / "No context switches. No shader preemption. No stolen cycles.") · "THE SCANLINE MACHINE" ("This isn't a compromise; it's an optimization.") · "INVISIBLE POWER" ("2D composition demands almost nothing.") · "TWO PIPELINES, ZERO CONTENTION".
- Overview card: "Intel® · Ancillary Tile / 2D Kanvas Renderer / 2DKR · Intel 14A-E · Dedicated 2D Silicon"; "The 2DKR handles every pixel you see when you're not gaming".

## 2. Spec table (verbatim)

Process Intel 14A-E · Architecture Scanline-based 2D pipeline · 3D ALUs None (0) · Shaders None (0) · Z-buffer None · Blitter engine Modernised, hardware-accelerated · Alpha blend units 8 parallel · Overlay layers 16 hardware layers · Max resolution 8K60 per output · Active power <1W (full desktop load) · Idle power <0.1W (static desktop) · Die area ~4 mm² (Intel 14A-E).
Overview: Architecture "Modernised Blitter Engine · scanline pipeline" · Power "<1W active · <0.1W idle · 0W GPU overhead" · Process "Intel 14A-E · ~4 mm²" · Role "Desktop composition · game overlays · API routing".

## 3. Pipeline (SVG)

Stage 1 CMD FETCH (command ring buffer read) → 2 RECT DISPATCH (rectangle decomposition) → 3 SCANLINE RAST (line-by-line) → 4 ALPHA BLEND (8-unit parallel) → 5 OVERLAY COMP (16-layer stack) → 6 DISPLAY OUT ("Direct scanout to panel"). Prose: "a single clock cycle per line"; "gamma-correct sub-pixel anti-aliasing"; "the display controller reads directly from the overlay compositor's output buffer — eliminating the copy-to-framebuffer step".

## 4. Power claims

vs GPU-based composition: Desktop idle W −85% · UI frame latency −92% · GPU freed for 3D 100% · Overlay GPU cost 0W. Breakdown: Full composition load <1W · Static desktop <0.1W · Overlay during gaming 0W GPU overhead · 120Hz scroll smoothing <0.5W · Peak (all 16 layers, 8K, HDR) ~0.8W. Discrete GPU "desktop idle" "5–12 watts".

## 5. API routing table (verbatim)

DirectComposition / DWM → 2DKR (all desktop compositing) · DXGI overlay surfaces → 2DKR (game overlays, stream widgets) · Windows.UI.Composition → 2DKR (UWP/WinUI animations) · Direct3D 11/12 → Arc Xe5 / Xe4E · Vulkan → Arc Xe5 / Xe4E · DirectCompute / OpenCL → Arc Xe5 / Xe4E · Video decode (H.266/AV1) → Media Engine (shared) · Display scanout → 2DKR (final output compositing).
"This split happens at the API layer, before command buffer submission, with zero latency overhead. The game sees a single GPU; Windows sees a single display adapter."

## 6. Inconsistencies

1. **"14A-E … Intel efficiency node"** (hero stat) vs 06E being "Efficiency-First Node" and 14A-E the "Extended Mature Node" (overview).
2. **Max resolution 8K60 per output** vs Display Engine 16K@1200Hz, "120Hz scrolling" claims, and SKU max displays up to 6. If 2DKR does final scan-out compositing for every output, 8K60 caps the platform; overview AFFINITY Supersaver says "2DKR: Sole display renderer".
3. **"Display scanout → 2DKR"** vs Display Engine tile ("unifies all display output from every GPU tier — Elementalist, Druid, and 2DKR — through a single centralised controller tile"). Two different owners of scan-out. (V2 floorplan already decided "no scan-out" on 2DKR.)
4. **Game sees one GPU / Windows sees one adapter** vs 2DKR being a separate tile that also composites DWM; fine, but "Display scanout → 2DKR" and "No MUX" display-engine claims overlap.
5. **Elementalist "2DKR offload 1.04×" (+3–5%)** vs this page "GPU freed for 3D 100%" and "dedicates 100% of its shader array". The Elementalist page explicitly calls it "Minor, Honest Multiplier".
6. **Family/Atom pages** call it "2DKanvas" (one word) and "2DKanvas frame-level routing"; page title "2D Kanvas Renderer"; SKU sections use "2DKR". Naming variants: 2D Kanvas / 2DKanvas / 2DKR / Kanvas.
7. **Die area ~4 mm²** (V1) vs V2 floorplan sizing 9.6 mm² from V1 parts (memory note round 6, coordinator-checked).

## 7. Real-world notes

- "a direct descendant of the blitter hardware that powered every PC from the IBM PC/AT onward": the IBM PC/AT had no blitter. Hardware blitters on PCs arrived with the IBM 8514/A (1987) and later Windows accelerators (S3 etc.); the Amiga is the famous blitter. Real-world error; flag, don't change.
- Desktop dGPU idle 5–12W: plausible (RTX 40/50 idle ~10–20W multi-monitor), fine.

## 8. Open questions

- Who owns scan-out: 2DKR or the Display Engine tile (V2 says not 2DKR)?
- 8K60 per output: raise to match the Display Engine, or clarify it's 2DKR's composition limit with the Display Engine scaling?
- Fix "efficiency node" label (14A-E is the mature/cost node)?
