# 2D Kanvas Renderer (2DKR): verbatim V1 audit

Status: **Dec 18 2026.** Francis rejected every V2 proposal for now (cmsg_011cwNwQFsdCEqjf38967pPqQgWY8Z9Bi7xRrRKfFW8KPp). This file is a fresh re-read of V1 on `main`. It quotes every V1 fact about 2DKR word for word, gives the page each comes from, and lists every place the V2 work missed or contradicted V1. Nothing here is a proposal.

The page short names used below are these:

| Short name | V1 page on `main` |
|---|---|
| **2DKR page** | `Intel/Eventide/GPU/2DKanvas/index.html` |
| **Hub** | `Intel/Eventide/index.html` |
| **Atom fam.** | `Intel/Eventide/Family/Atom500/` |
| **Atom Ultra fam.** | `Intel/Eventide/Family/AtomUltra500/` |
| **Core fam.** | `Intel/Eventide/Family/Core500/` |
| **i500 fam.** | `Intel/Eventide/Family/CoreI500/` |
| **Ultra fam.** | `Intel/Eventide/Family/CoreUltra500/` |
| **Xeon fam.** | `Intel/Eventide/Family/CoreXeon500/` |
| **TD** | `Intel/Eventide/Technology/ThreadDirector/` |
| **Elementalist** | `Intel/Eventide/GPU/Elementalist/` |
| **LPNPU** | `Intel/Eventide/Tile/LPNPU/` |
| **ZAM** | `Intel/Eventide/Tile/ZAM/` |
| **Display** | `Intel/Eventide/Tile/Display/` |
| **SKU** | `Intel/Eventide/SKU/*`: every one of the 107 SKU pages carries the same 2DKR block. The SKU pages are generated, and the family page wins over them (Francis). |

No other V1 page names 2DKR. The Druid, Display, CPU, PSM, IO and other tile pages were checked and do not.

---

## 1. V1 facts, verbatim

### 1.1 Identity and taglines

- 2DKR page, hero:
  - "Ancillary Tile · Intel 14A-E · 2DKR · Architecture Deep Dive"
  - "2D KANVAS RENDERER"
  - "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers. Every transistor dedicated to one mission: rendering the desktop at sub-millisecond latency while consuming less than a watt."
- 2DKR page, badges: "Intel 14A-E" · "Modernised Blitter Engine" · "Zero 3D ALUs" · "Sub-ms UI Latency" · "<1W Active".
- 2DKR page, stat cards:
  - "<1W Active Power Draw · Entire tile under load"
  - "0 3D ALUs · Pure 2D silicon"
  - "<0.3ms Frame Latency · Desktop composition"
  - "14A-E Process Node · Intel efficiency node"
- Hub card:
  - "2D Kanvas Renderer · 2DKR · Intel 14A-E · Dedicated 2D Silicon"
  - "Purpose-built silicon for all desktop GUI composition. Zero 3D ALUs. Zero shaders. Zero Z-buffers. The 2DKR handles every pixel you see when you're not gaming — windows, taskbar, overlays, scrolling — at sub-millisecond latency and under a watt. During gaming, it renders all 2D overlays with zero GPU overhead, freeing the Arc Elementalist and Druid entirely for 3D workloads."
- Hub card spec rows:
  - "Architecture · Modernised Blitter Engine · scanline pipeline"
  - "3D capability · None — pure 2D acceleration"
  - "Power · <1W active · <0.1W idle · 0W GPU overhead"
  - "Process · Intel 14A-E · ~4 mm²"
  - "Role · Desktop composition · game overlays · API routing"
- Hub, GPU section: "Eventide houses three distinct graphics architectures: Arc Elementalist for extreme performance, Arc Druid for sustained efficiency, and the 2D Kanvas Renderer for zero-cost desktop composition. Each operates on dedicated silicon — freeing every transistor to do exactly what it was designed for."
- SKU block:
  - "2DKanvas (2DKR) is purpose-built 2D silicon — zero 3D ALUs, zero shaders, zero Z-buffers. Every transistor is dedicated to rendering the desktop at sub-millisecond latency for well under a watt, so the 3D GPU tiles can power down entirely at idle."
  - Tooltip: "2D Kanvas Renderer — a shader-free 2D compositing tile that lets 3D GPU tiles power down entirely at idle."

### 1.2 Why it exists (2DKR page, "WHY DEDICATED 2D SILICON")

- "Every modern GPU — from integrated to discrete — wastes significant silicon area and power budget on desktop composition. Window borders, taskbar animations, scrolling text, and notification overlays all compete for the same 3D pipeline used by games and compute workloads. This is architectural waste."
- "The 2D Kanvas Renderer eliminates it entirely. By moving all 2D composition to a dedicated tile built on Intel 14A-E, the Eventide APU achieves something no competitor can: the desktop is completely invisible to the 3D GPU."
- "During gaming, the Arc Elementalist Xe5 dedicates 100% of its shader array, memory bandwidth, and thermal budget to the 3D workload — while the 2DKR silently handles the Steam overlay, the Discord notification, the taskbar clock, and the FPS counter. No context switches. No shader preemption. No stolen cycles."

### 1.3 Spec table (2DKR page)

| V1 row | V1 value |
|---|---|
| Process | Intel 14A-E |
| Architecture | Scanline-based 2D pipeline |
| 3D ALUs | None (0) |
| Shaders | None (0) |
| Z-buffer | None |
| Blitter engine | Modernised, hardware-accelerated |
| Alpha blend units | 8 parallel |
| Overlay layers | 16 hardware layers |
| Max resolution | 8K60 per output |
| Active power | <1W (full desktop load) |
| Idle power | <0.1W (static desktop) |
| Die area | ~4 mm² (Intel 14A-E) |

The SKU block gives these rows:
- Process Node: "Intel 14A-E"
- Function: "Dedicated 2D/GUI compositor; no 3D ALUs"
- Blitter Engine: "Modernised hardware blend/scale/composite pipeline"
- Typical Power: "< 1W sustained desktop composition"
- Enables: "Full desktop responsiveness with every 3D GPU tile powered off"

### 1.4 The scanline machine (2DKR page)

- "The 2DKR operates on a fundamentally different rendering model than any GPU. Where GPUs tile-rasterize triangles in parallel, the 2DKR processes rectangles scanline-by-scanline — the natural unit of 2D window composition. This isn't a compromise; it's an optimization."
- "Desktop windows are axis-aligned rectangles. Scrolling is a vertical shift. Text rendering is a horizontal blit. The scanline model processes these operations in a single clock cycle per line, with zero triangle setup overhead."
- "The Modernised Blitter Engine at the core of the 2DKR is a direct descendant of the blitter hardware that powered every PC from the IBM PC/AT onward — re-engineered for 8K HDR composition with hardware alpha blending, gamma-correct sub-pixel anti-aliasing, and a 16-layer overlay compositor."
- Pipeline stages:
  - "STAGE 1 CMD FETCH · Command ring buffer read"
  - "STAGE 2 RECT DISPATCH · Rectangle decomposition"
  - "STAGE 3 SCANLINE RAST · Line-by-line rasterization"
  - "STAGE 4 ALPHA BLEND · 8-unit parallel alpha composite"
  - "STAGE 5 OVERLAY COMP · 16-layer overlay stack"
  - "STAGE 6 DISPLAY OUT · Direct scanout to panel"
- "The overlay compositor supports 16 hardware layers — each independently scrollable, alpha-blendable, and addressable. The taskbar, notification center, Start menu, and in-game overlays each occupy their own layer. Layer switching is instantaneous (no framebuffer rebuild), and the display controller reads directly from the overlay compositor's output buffer — eliminating the copy-to-framebuffer step that plagues GPU-based composition."

### 1.5 Power (2DKR page, "INVISIBLE POWER")

- "The 2DKR consumes less than one watt under full desktop composition load — rendering windows, compositing alpha-blended overlays, running smooth 120Hz scrolling, and driving animated taskbar elements. Under static desktop (no movement), power drops below 100 milliwatts."
- "Compare this to GPU-based desktop composition on competing platforms: a discrete GPU in "desktop idle" still draws 5–12 watts maintaining its 3D pipeline, shader array, and memory controller in a ready state. The 2DKR has no 3D pipeline to power, no shader array to idle, no high-bandwidth memory to keep warm. It draws only what 2D composition demands — and 2D composition demands almost nothing."
- "The result: during gaming, the desktop overlay adds zero watts to the GPU power budget. The FPS counter, the Discord overlay, the stream chat widget — all rendered by the 2DKR, all invisible to the Arc Elementalist's thermal envelope."
- "vs GPU-BASED DESKTOP COMPOSITION": "Desktop idle W −85%" · "UI frame latency −92%" · "GPU freed for 3D 100%" · "Overlay GPU cost 0W". The hub repeats the first three.
- Power table:
  - "Full composition load <1W"
  - "Static desktop <0.1W"
  - "Overlay during gaming 0W GPU overhead"
  - "120Hz scroll smoothing <0.5W"
  - "Peak (all 16 layers, 8K, HDR) ~0.8W"

### 1.6 API routing (2DKR page, "TWO PIPELINES, ZERO CONTENTION")

- "The Eventide driver stack implements hardware-level API routing that separates 2D and 3D rendering at the command level. When a game runs, the driver identifies 2D overlay surfaces — HUD elements, Steam overlay, Discord chat, system notifications, video capture widgets — and routes them to the 2DKR's command queue. 3D draw calls, compute dispatches, and ray tracing commands route to the Arc GPU pipeline."
- "This split happens at the API layer, before command buffer submission, with zero latency overhead. The game sees a single GPU; Windows sees a single display adapter. But internally, two independent silicon pipelines execute simultaneously, each optimized for its workload class. No mode switches. No shader preemption. No pipeline stalls. No resource contention."
- Routing table:

| API | Routed to |
|---|---|
| DirectComposition / DWM | 2DKR (all desktop compositing) |
| DXGI overlay surfaces | 2DKR (game overlays, stream widgets) |
| Windows.UI.Composition | 2DKR (UWP/WinUI animations) |
| Direct3D 11/12 | Arc Xe5 / Xe4E (3D rendering) |
| Vulkan | Arc Xe5 / Xe4E (3D rendering) |
| DirectCompute / OpenCL | Arc Xe5 / Xe4E (GPU compute) |
| Video decode (H.266/AV1) | Media Engine (shared) |
| Display scanout | 2DKR (final output compositing) |

### 1.7 Families: which ones carry 2DKR, and in what words

| Family | V1 words (page) |
|---|---|
| Atom 500 | "The Eventide architecture in a phone SoC — LP Island, Arc Druid, 2DKanvas, Thread Director — with no Compute Tile, no Elementalist, and no Kache Kore." · "Arc® Druid LP iGPU + 2DKanvas frame-level routing" · "LPDDR6X primary memory — no ZAM, no DDR6" · "0.05W Idle floor" (Atom fam.) |
| Atom Ultra 500 | "Bigger Arc® Druid class than Atom 500 + 2DKanvas" (Atom Ultra fam.) |
| Atom (hub) | "No Compute Tile, no Elementalist GPU, no Kache Kore — just 2DKR-first efficiency" |
| Core 500 | "Arc® Druid low-power iGPU + 2DKanvas compositor" (Core fam.) · hub: "LPiGPU (Arc Druid) only · LPNPU AI (88 TOPS) · 2DKR, MFX QuickSync" |
| Core i500 | "2DKanvas, MFX QuickSync, IPU camera pipeline" (i500 fam.) · hub: "No Low Power Island · LPiGPU only (no E1080) · No NPU (AI disabled) · 2DKR, MFX QuickSync, IPU · No BionzXR · F-suffix: no GPU at all" |
| Core Ultra 500 | **No mention of 2DKR or 2DKanvas** on Ultra fam. or in the hub family table ("Up to ×1 Arc E1080 · LPiGPU (Arc Druid)") |
| Core Xeon 500 | **No mention of 2DKR or 2DKanvas** on Xeon fam. or in the hub family table ("Up to 4× Arc E1080 · LPiGPU (Arc Druid)") |
| Every SKU, Ultra and Xeon included | The 2DKR block in §1.3; display "2 simultaneous native · Up to 5,120×2,880 @ 240 Hz" (on the A, C, I and U pages checked) |

### 1.8 Other tiles that name 2DKR

- **Thread Director (TD):**
  - "GPU path swap (Druid ↔ 2D Kanvas) · 100–500 ns · Frame-end detection, display tile redirect"
  - "Frame Classification · Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark."
  - "3D on Druid and Elementalist, 2D on Kanvas, media on MFX…"
  - On CASUAL: "LP Island first. Compute tile dark, E1080 tiles dark, 2D Kanvas owns the display path. Every SKU — including the biggest Xeon 9 — can live here."
  - "Smoothness-First Arbitration · Under any envelope, UI threads outrank everything. 2D Kanvas composites scrolling while the GPUs sleep, and input latency is a budget line the Thread Director refuses to cut — at 0.5W or 2,000W."
  - "GPU/NPU Escalation · … escalates to Arc E1080, Druid, 2D Kanvas, HNPU, or LPNPU — without a driver round-trip."
- **Hub, Display Engine:** "The Eventide Display Engine unifies all display output from every GPU tier — Elementalist, Druid, and 2DKR — through a single centralised controller tile. No GPU-to-GPU frame copies, no MUX switch, no awkward GPU ownership per display. Any GPU handles any display simultaneously: Wallpaper Engine on LPiGPU, desktop UI on 2DKR, and a game on HPiGPU — all concurrently, with zero contention." The SKU pages say the same: "Any GPU tile (Elementalist, Druid, 2DKanvas) can drive any output".
- **Hub, nodes:** "Tiles built on 14A-E · MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic". Cost role: "Most cost-efficient node on package; reduces BOM on non-critical tiles". SKU: "Intel 14A-E · MFX, IPU, 2DKR, I/O, Klangkerne, PSM, Killer S1, Display, GNA".
- **LPNPU:** "Running on the same LP Island as the LPE cores and 2DKR tile". This conflicts with 14A-E everywhere else.
- **ZAM:** "every byte of ZAM and DDR6 is accessible by every tile — CPU compute tile, GPU Xe5 tiles, GPU Xe4E tile, NPU (HNPU), 2DKR, and all ancillary tiles — through a single coherent address space."
- **Elementalist:** "2DKR offload 1.04×" · "2DKR Contribution · Minor, Honest Multiplier · The 2D Kanvas Renderer pulls UI, HUD and overlay compositing out of the 3D pipeline entirely. That is worth a real but small +3–5% effective 3D throughput — the 1.04× term above. It is listed as its own line precisely because it should not be folded into the larger multipliers to inflate them."
- **Display tile:** "Discrete GPU renders content while Integrated powers desktop UI" (VR stereo case).

### 1.9 Lineage

V1 names one lineage only: "a direct descendant of the blitter hardware that powered every PC from the IBM PC/AT onward". No NewGen partner company is named for 2DKR.

---

## 2. Where the V2 work missed or contradicted V1

Each item gives the V1 words and what V2 did with them.

### A. Contradicted the point of the tile

**A1. Scanline machine → tiles.**
- V1: "Where GPUs tile-rasterize triangles in parallel, the 2DKR processes rectangles scanline-by-scanline … This isn't a compromise; it's an optimization."
- V2 K1 recomposes "changed 64 × 64 tiles" with CRC skip, and V2 beam racing works per tile. V2 rebuilt the core model around tiles, which is what V1 says GPUs do. V2 never framed this as scanline work.

**A2. Rectangles → vector paths.**
- V1: "Desktop windows are axis-aligned rectangles", "zero triangle setup overhead", Stage 2 "Rectangle decomposition".
- V2 K2 adds a sparse-strip vector engine (flattener, tiler, analytic coverage) at 1.2 mm² per engine. It is a non-rectangle rasteriser that V1's pipeline doesn't have, and V2 never placed it against the 6 stages.

**A3. Display out.**
- V1 Stage 6: "Direct scanout to panel". Routing: "Display scanout → 2DKR (final output compositing)". "The display controller reads directly from the overlay compositor's output buffer."
- V2 K6 hands composed bands to the Display tile "which owns scan-out". The project ruling is "Display owns scan-out (Francis, Dec 15)". V1's 2DKR page still says otherwise, and V2 never quoted V1's stage-6 wording beside its change.

**A4. Baseline.** V1 compares 2DKR against "GPU-based desktop composition on competing platforms" (a discrete GPU at 5–12 W in desktop idle). Every V2 headline ratio (4.1×–9.8×, scroll 4.5×, video 1.1×) is instead against Eventide's own Druid composing. V1 TD already says Druid "stays dark" for 2D frames and that "2D Kanvas composites scrolling while the GPUs sleep". V2 measured against a set-up V1 never runs, and dropped V1's own comparison (−85% / −92% / 0 W).

### B. Exceeded V1's limits without saying so

**B1. Power.** V1: "<1W (full desktop load)", "Peak (all 16 layers, 8K, HDR) ~0.8W", "120Hz scroll smoothing <0.5W", "Idle <0.1W". V2 worst cases: 11.7 W (16K1200, every frame new), 1.05 W (8K480), 0.98 W (Atom 5K240). V2 is over V1's "<1W" headline and labels it only as "HWTD caps full redraws".

**B2. Resolution.** V1 2DKR: "Max resolution 8K60 per output". V2 sized cores and figures to 16K @ 1,200 Hz and 8K @ 480 Hz, taken from the Display tile and the generated SKU pages, and replaced V1's 8K60 instead of stating it.

**B3. Area.** V1 "~4 mm²". V2 has 16 / 19 / 26 / 66 mm². Francis allows tile growth, but V2 put 16 mm² on a phone package and moved the figure without quoting V1's 4 mm² beside it in the decks.

### C. Re-proposed V1 content as new

**C1. K8 cadence telemetry to HWTD.** V1 TD already has "Frame Classification · Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark" and "GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns · Frame-end detection, display tile redirect".

**C2. K10 API routing.** V1 already has the routing table and "hardware-level API routing". V2 only adds APIs, but it listed K10 as one of ten proposals.

**C3. K7 Kanvas Motion and scrolling as "a 2D Kanvas feature".** V1 already has "each independently scrollable" layers, "Scrolling is a vertical shift", "120Hz scroll smoothing", and TD's "composites scrolling while the GPUs sleep". V2 then moved scroll origin work into Display planes (D41/D42), which takes V1's own scroll role partly away from 2DKR.

**C4. Layer composition without a rebuild.** V1 has "Layer switching is instantaneous (no framebuffer rebuild)" and no copy-to-framebuffer. V2's "inline composition on scan-out" (K6) and "static layers pre-flattened" (L3) overlap this, and V2 did not credit V1.

### D. Missed V1 facts

**D1. Atom "2DKanvas frame-level routing".** This is V1's own phrase for Atom (Atom fam.). V2 never quoted it, defined it, or built on it. The TD's Druid ↔ 2D Kanvas path swap is the likely meaning.

**D2. Core 500 "2DKanvas compositor" and Atom "2DKR-first efficiency"** (hub). Neither was quoted.

**D3. Core Ultra 500 and Xeon 500 don't list 2DKR** on their family pages or in the hub family table. Only the generated SKU pages, the TD's "Every SKU — including the biggest Xeon 9" and the gaming text on the 2DKR page imply that they have it. V2 gave them 4 and 16 Kanvas Cores without flagging that their family pages are silent.

**D4. i500 F-suffix.** Hub: "F-suffix: no GPU at all". The SKU I3-536F still carries the 2DKR block. V2 assumed F keeps 2DKR, which follows the generated SKU page over the hub. This is still open.

**D5. Atom "0.05W Idle floor"** (whole SoC). V2 Atom 2DKR always-on is 0.56 mW, which is inside the floor. V2 never checked against it.

**D6. Elementalist's "honest" 1.04× (+3–5%).** V2 never quoted it or used it for the gaming case.

**D7. V1's own comparison stats** (−85% desktop idle W, −92% UI frame latency, 100% GPU freed, 0 W overlay GPU cost) and "<0.3ms Frame Latency". V2 reports its own ratios but never put V1's beside them.

**D8. "gamma-correct sub-pixel anti-aliasing"** and "Modernised hardware blend/scale/composite pipeline" (SKU). V2's six-channel subpixel coverage builds on these but doesn't cite them. V2 also never covered "scale".

**D9. Node conflict.** The LPNPU page puts 2DKR on the LP Island (06E); the hub, 2DKR page and SKU pages put it on 14A-E. V2 raised this as Q5 but then proposed moving parts to 06E, against the hub's 14A-E row.

### E. Overruled V1 wording

**E1. Lineage.** V2 (v1-conflicts.md R1, report Q6) states that "The PC/AT had no blitter" and puts forward the Amiga (1985) and IBM 8514/A (1987) instead. This is a correction of V1's lineage line, made in V2 docs.

**E2. Earlier, now withdrawn.**
- Per-family Kache sizes and display maxima came from the generated SKU pages (round 22).
- ZAM was assumed on Atom (original report).
- "Druid awake" baselines (rounds 1–11).
- All three were corrected before this audit and are listed here so they are not reused.

---

## 3. Every V1 technology, and what V2 does with it

Francis (cmsg_011cwNwQFsdCEqjf38967pPq4ShKFHEz1u71NbpBEGF8tv): every V2 doc must include all V1 technologies unless one is superseded, and then must name what replaces it. Nodes and core architectures are included. V2 items are all **REJECTED** for now, so the "V2" column says what the rejected work did, not what stands.

| V1 technology (V1 words) | Status for V2 docs | If superseded: by what (rejected V2 item) |
|---|---|---|
| Intel 14A-E process ("Intel efficiency node", "~4 mm²") | **Carries** | — (Q5 06E move rejected) |
| Modernised Blitter Engine ("Modernised hardware blend/scale/composite pipeline") | **Carries** | — |
| Scanline-based 2D pipeline, 6 stages (CMD FETCH, RECT DISPATCH, SCANLINE RAST, ALPHA BLEND, OVERLAY COMP, DISPLAY OUT) | **Carries** | V2 replaced the core model with 64 × 64 tile damage (K1); rejected |
| Command ring buffer read (Stage 1) | **Carries** | — |
| Rectangle decomposition (Stage 2) | **Carries** | V2 added a vector engine (K2); rejected |
| 8 parallel alpha blend units | **Carries** | V2 kept them as one Kanvas Core (K5); rejected |
| 16 hardware overlay layers, "each independently scrollable, alpha-blendable, and addressable" | **Carries** | — |
| Instant layer switching, no framebuffer rebuild; display reads the compositor output buffer | **Carries** | — |
| Direct scanout to panel (Stage 6) | **Superseded by a Francis ruling** | Display tile owns scan-out (Francis, Dec 15); 2DKR hands composed output to Display |
| Hardware alpha blending, gamma-correct sub-pixel anti-aliasing | **Carries** | — |
| 8K HDR composition; Max resolution 8K60 per output | **Carries** (V1 limit) | V2's 16K1200 / 8K480 targets rejected |
| Zero 3D ALUs / shaders / Z-buffer | **Carries** | — |
| <1W active, <0.1W idle, 120 Hz scroll <0.5W, peak ~0.8W, 0W GPU overhead | **Carries** | — |
| <0.3 ms frame latency; sub-ms UI latency | **Carries** | — |
| Hardware-level API routing (DirectComposition/DWM, DXGI overlays, Windows.UI.Composition → 2DKR) | **Carries** | K10 additions rejected |
| Game header split (2D overlays to 2DKR, 3D to Arc) | **Carries** | — |
| Frame-level routing (Atom) / GPU path swap Druid ↔ 2D Kanvas 100–500 ns (TD) | **Carries** | — |
| Frame classification, 2D Kanvas pre-warm (TD) | **Carries** | K8 rejected |
| Unified Display Engine: any GPU tile drives any output | **Carries** | — |
| ZAM / DDR6 unified address space incl. 2DKR | **Carries** where the family has ZAM (Atom: LPDDR6X) | — |
| 2DKR offload 1.04× on Elementalist | **Carries** | — |

The V1 items in this table were missing from the rejected V2 docs, which mostly described V2 additions. The following V1 items appeared there only in passing or not at all: the six named stages, command ring, rectangle decomposition, gamma-correct sub-pixel AA, blend/scale, game header split, 8K60, the power table rows, −85% / −92%, frame-level routing, and the 1.04× line.
