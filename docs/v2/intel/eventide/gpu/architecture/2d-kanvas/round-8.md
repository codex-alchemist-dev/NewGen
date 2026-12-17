# 2D Kanvas V2 round 8: V1 framing beside V2 claims, input-to-photon latency

> **File status (round 18 audit, Dec 17):** The latency table still holds. Typing at 1,000 Hz is now 0.14 ms with speculative echo and Event Scan (rounds 13–14). Druid is power-cut whenever no 3D work is queued; its wake (under 1 µs) is in the 'Druid dark' note.

Status: everything here is **Proposed**. Nothing is Kept until Francis decides. Script: `round-8-calc.py`.

## 1. V1 framing, quoted verbatim, beside each V2 claim

Rule for this table: V2 keeps every V1 identity line as written. Each V2 claim either adds detail under a V1 line or raises a V1 number. None of them changes what the tile is for.

| V1, verbatim (source) | V2 claim (proposed) | Relation |
|---|---|---|
| "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers." (2DKanvas lede, hub card, SKU pages) | Unchanged. No K-item adds a shader, a 3D ALU or a Z-buffer. K2 (paths) and K3 (blur) are fixed-function 2D units. | Keeps |
| "Every transistor dedicated to one mission: rendering the desktop at sub-millisecond latency while consuming less than a watt." (lede) | Under 1 W in every desktop case. Measured strict worst 0.85 W (1 GB Kache, 4 full-screen layers, every tile changing, 16384 × 9600, 96-bit). Noise floor 3.3:1 lossless (round 6). | Keeps, adds proof |
| "<0.3ms Frame Latency — Desktop composition" (hero stat) | Composition runs inline with scan-out, 7–31 µs ahead of the beam (round 2). Chip-side input-to-photon added in §2. | Raises |
| "Modernised Blitter Engine" · "direct descendant of the blitter hardware" (badge, pipeline section) | Blitter kept as the core. Lineage line corrected to the 8514/A (1987) and Amiga (1985), since the IBM PC/AT had no blitter (v1-conflicts R1). | Keeps, fixes a fact |
| "Scanline-based 2D pipeline" · six stages CMD FETCH → DISPLAY OUT (pipeline section) | Same six stages. K1 skips unchanged tiles, K4 carries six channels end to end, K7 adds motion playback before RECT DISPATCH. | Adds detail |
| "Alpha blend units: 8 parallel" · "16 hardware layers" (spec table) | Per Kanvas Core: 8 blend units kept. 16 layer pipes kept; 4 of them (desktop, cursor, taskbar, notifications) can sit on the 06E LP Island under Q5. | Keeps, scales with cores |
| "Max resolution 8K60 per output" (spec table) | K6: 16K60, 8K240, 4K 1,000 Hz on X9-class parts; 8K120 / 4K 480 Hz on one-core parts. Matches the V1 Display tile's "16K@1200Hz" iDP. | Raises |
| "Active power <1W (full desktop load)" · "Idle power <0.1W (static desktop)" (spec table) | Kept as the ceiling and floor. Desktop day: 0.68 Wh at 4K, 1.39 Wh at 16K; 0.28 / 0.87 Wh with the Q5 split (round 7). | Keeps, adds a day budget |
| "Peak (all 16 layers, 8K, HDR) ~0.8W" (power table) | Strict worst at 16K and 96-bit: 0.85 W (1 GB Kache), 0.63 W (2 GB). | Extends to V1's 16K |
| "Die area ~4 mm² (Intel 14A-E)" (spec table) | V1-equivalent at V2 detail: 10.8 mm²; 1 / 2 / 8 / 16 Kanvas Cores ≈ 16 / 19 / 39 / 66 mm² (round 2–3). Conflict with V1 drawing size logged (A4). | Open, for Francis |
| "the desktop is completely invisible to the 3D GPU" · "No context switches. No shader preemption. No stolen cycles." (philosophy) | Kept. Dynamic 2DKR 0.06 W vs Druid 0.57 W vs Elementalist 0.65 W at 4K120 × 4 layers (round 7); whole-day comparison with every unit gated per frame in round 12. | Keeps, adds proof |
| "Desktop idle W −85% · UI frame latency −92% · GPU freed for 3D 100% · Overlay GPU cost 0W" (comparison strip) | Kept. −92% is the composition step: V2's 31 µs lead against a ~0.5 ms GPU compose is −94%. Full-chain numbers in §2. | Keeps |
| "2D Kanvas keeps scrolling silky while GPUs sleep" (hub AFFINITY) · "120Hz scroll smoothing <0.5W" (power table) | K7 Kanvas Motion: scroll and drag read input over the direct path and move the layer offset in hardware, CPU and GPUs asleep. | Adds detail |
| "input latency is a budget line the Thread Director refuses to cut — at 0.5W or 2,000W" (TD page) | §2 gives that budget line in numbers. K8 sends cadence telemetry to HWTD. | Adds detail |
| "Display scanout → 2DKR (final output compositing)" · "STAGE 6 DISPLAY OUT Direct scanout to panel" | The Display tile owns scan-out (Francis, Dec 15). 2DKR composes inline into it. Wording conflict logged (A1). | Open, logged |
| "DirectComposition / DWM → 2DKR … Windows.UI.Composition → 2DKR" (routing table) | K10 extends the table (Direct2D/DirectWrite, GDI, legacy 2D, Skia/Viz, Wayland). | Adds rows |
| "Hardware Thread Director … GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns" (TD page) | Unchanged. HWTD schedules every unit on its own (V1 day-1 behaviour). | Keeps |
| "Elementalist … 2DKR offload 1.04×" · "Minor, Honest Multiplier" (Elementalist page) | Unchanged. V2 does not inflate it. | Keeps |

## 2. Input-to-photon: typing, scroll, drag

**What is counted.** Chip side only: from the HID report reaching the chip to the changed row lighting on the panel. The keyboard's own scan and debounce (often 15–60 ms on real keyboards, per Dan Luu's measurements) and the panel's pixel response are the same for every path and left out.

**Paths.**
- **Druid composition.** V1 SKU pages list Druid as "desktop composition fallback". Modelled as a normal compositor: wait for the compositor tick, compose, present at the next vblank, scan out. Composed (non-independent-flip) presentation adds a frame; that is Microsoft's own reason to recommend flip model. Latency assumes Druid is already powered when the frame starts, its best case; HWTD cuts it between frames (energy in round 12).
- **V1 2DKR.** Same app path. Composition within V1's "<0.3ms", then the next vblank and scan-out.
- **V2 2DKR.** Typing: the app still decides the text, then the glyph comes from the cache (< 10 µs) and is composed one lead (≤ 31 µs) ahead of the beam. The panel idles at 0 Hz (V1 Refresh On Demand), so a scan starts on demand. Scroll and drag: K7 reads the delta over the direct input path (budgeted at 0.1 ms, the same bound V1's I/O tile gives its display tunnels: "guaranteed latency <100 μs"), moves the layer offset, and latches it at the next scan start so the frame never tears.

**Assumptions** (same for every path): 1 kHz USB poll (0.5 ms average), OS input stack 0.3 ms, app handling 1.0 ms, Druid compose 0.5 ms at 4K × 4 layers, target row mid-screen.

Results in ms (lower is better):

| Task | Path | 60 Hz | 120 Hz | 240 Hz | 1,000 Hz |
|---|---|---|---|---|---|
| **Typing** | Druid composition | 35.1 | 18.5 | 10.1 | 3.80 |
| | V1 2DKR | 18.8 | 10.4 | 6.27 | 3.10 |
| | **V2 2DKR** | **10.2** | **6.01** | **3.92** | **2.34** |
| **Scroll / drag** (continuous) | Druid composition | 35.1 | 18.5 | 10.1 | 3.80 |
| | V1 2DKR | 18.8 | 10.4 | 6.27 | 3.10 |
| | **V2 2DKR** | **17.3** | **8.96** | **4.80** | **1.63** |
| **Cursor plane** | V2 2DKR | 8.96 | 4.80 | 2.71 | 1.13 |

What the table says:
- At 120 Hz, typing on V2 2DKR is **3.1× faster than Druid composition** (6.0 vs 18.5 ms) and 1.7× faster than V1 2DKR. Scroll and drag are 2.1× faster than Druid.
- The gain comes from removing the compositor frame and the vblank wait, not from faster drawing. 2DKR's own share is under 0.05 ms on every V2 row. The rest is the input poll, the OS, the app and the scan itself.
- Scroll and drag on V2 latch at the next scan start to stay tear-free. The first step of a scroll from an idle (0 Hz) panel skips that wait and is T/2 faster (e.g. 4.8 ms at 120 Hz). Latching mid-scan instead would cut a further T/2 but tears, so it is not proposed.
- At 1,000 Hz scroll and drag reach **1.63 ms**, of which 0.5 ms is the USB poll. An 8 kHz poll removes 0.44 ms from every row: 1.19 ms.
- The cursor plane updates only its own region, so it pays no frame wait at all.

**What must come true.** The panel accepts a scan start on demand (V1 Refresh On Demand, Panel Replay). The direct input path delivers pointer and wheel deltas to 2DKR within 0.1 ms. V1 states that bound only for display tunnels, so carrying it to input is part of K7. Apps pre-render a margin beyond the viewport (as Chromium already does), so a K7 scroll reveals content that already exists; otherwise the revealed strip waits one app pass.

**Druid dark.** If Druid is power-cut, as in V1 Supersaver ("2DKR Sole display renderer"), its rows above also pay its wake time. V1 states "<1 µs" for tile power-gating, so wake itself is not the issue; staying awake to compose is (3 W).

Sources: Microsoft, "For best performance, use DXGI flip model" (https://learn.microsoft.com/en-us/windows/win32/direct3ddxgi/for-best-performance--use-dxgi-flip-model); Dan Luu, "Keyboard latency" (https://danluu.com/keyboard-latency/).
