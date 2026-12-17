# 2D Kanvas V1 conflicts and real-world checks (for the coordinator)

Every item was checked against the V1 source on main (paths in v1-framing.md), a V2 decision file on `v2-docs`, or a web source listed below. None of these is decided. They go to the coordinator, who brings any Francis question to him.

## A. V1 against V1

| # | Topic | 2DKanvas page / hub | Elsewhere in V1 | Note |
|---|---|---|---|---|
| A1 | Who scans out | Page stage 6: "DISPLAY OUT Direct scanout to panel"; routing row "Display scanout → 2DKR (final output compositing)"; "the display controller reads directly from the overlay compositor's output buffer" | Hub: the Eventide Display Engine unifies output "from every GPU tier — Elementalist, Druid, and 2DKR — through a single centralised controller tile" | The page reads as if 2DKR owns scan-out; the hub gives it to the Display tile. See C1: V2 already decided the Display tile owns it. |
| A2 | Max resolution and rate | "Max resolution 8K60 per output"; "smooth 120Hz scrolling" | Display Engine: iDP 1.0 "16K at 1200Hz on a single cable"; Display tile "No upper refresh cap" | If 2DKR "handles every pixel you see when you're not gaming", 8K60 caps the desktop on a 16K or high-refresh iDP panel. |
| A3 | Colour depth | "8K HDR composition" (no channel count) | Display Engine: "iDP Color Depth Up to 96-bit (RGB+MCY)"; Display page: "MCY channels … primary color transport planes" | V1 never says whether 2DKR composites MCY. A 3-channel compositor would drop MCY for the whole desktop. |
| A4 | F-suffix | Hub: "Three GPU architectures" (2DKR is one) | Hub Core i500: "F-suffix: no GPU at all"; generator: "F-suffix = no iGPU at all"; yet every F-suffix SKU page (e.g. I3-536F) carries the full "Graphics — 2DKanvas (2D)" section | Either F parts keep 2DKR (so "no GPU at all" means no 3D GPU) or the section should drop. |
| A5 | Desktop owner: 2DKR or Druid | Page/hub: 2DKR handles "every pixel you see when you're not gaming" | SKU Druid row: "Always-on low-power 3D + desktop composition fallback"; TD: "GPU path swap (Druid ↔ 2D Kanvas) 100–500 ns", "Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark" | Not a conflict (HWTD rule, Dec 17): HWTD places desktop work on either unit whenever the OS needs it. |
| A6 | Supersaver active silicon | AFFINITY Supersaver: "2DKR Sole display renderer" | Same column: "Active silicon LPE cores only", "All other tiles Full power-cut" | 2DKR (and the Display tile) must be on for the screen to show anything. Wording only. |
| A7 | Area | "~4 mm² (Intel 14A-E)" (page and hub) | `tile-sizes.js` draws a 5.6 × 6.6 mm box (drawing size) | Drawing box is not a spec. The real open item is C2. |
| A8 | "Single clock cycle per line" | "processes these operations in a single clock cycle per line" | Same page: "Alpha blend units 8 parallel" | An 8K line is 7,680 pixels. One line per clock needs ~7,680 pixels per clock; 8 blend units give 8. Workable reading: one command per line, pixels streamed through the 16 layer pipes. Wording question only. |
| A9 | Elementalist credit | Page: "GPU freed for 3D 100%" | Elementalist page: "2DKR offload 1.04×", "+3–5% effective 3D throughput" | Not a contradiction (100% = no 3D shader time spent on UI; 1.04× = what that buys). Elementalist V2 carries 1.04× unchanged (v1-reconcile.md item 7). |

| A10 | 16K size | — | Display page 16384×9600; SKU generator 15360×9600 | Both carried in rounds 3–4. Recorded Dec 17. |
| A11 | Channels | — | Display page: RGB + C + Y, "5-channel"; XCD-LED page: 6-primary RGBMCY | Affects K4 channel count. The Display page's "32-bit precision" per R, G and B also does not add up to its own 96-bit total. Recorded Dec 17. |
| A12 | UI animation | Routing: Windows.UI.Composition → 2DKR | Druid page: "Windows animation effects", "UI compositing in light games" on Druid; Display page VR case: "Integrated powers desktop UI" | Not a conflict (HWTD rule): each unit runs this work whenever HWTD places it there. |

| A13 | Which node | Every page: 2DKR on 14A-E | LPNPU page: "Running on the same LP Island as the LPE cores and 2DKR tile" (LP Island = 06E) | Q5 reopened (round 6 §4). |

## B. V1 against V2 decisions already made

| # | V1 | V2 decision | Source |
|---|---|---|---|
| C1 | 2DKR "Direct scanout to panel" (A1) | "Elementalist and Druid have NO display engine. The display engine is its own Eventide tile, shared by all three graphics units (Elementalist, Druid, 2DKR). Scan-out-side hardware below lives on that tile" (Francis, Dec 15). Kept on the Display tile: hardware flip metering, late-warp engine, beam-raced slice warp, direct input path, hardware XeLL, direct-scanout overlay planes. Floorplan round 6: "There is no scan-out stage, because V2 puts scan-out on the Display tile." | elementalist/api-feature-audit.md §54–61; packaging/floorplan-x9.md §13 |
| C2 | "Die area ~4 mm²" | Floorplan sizes 2DKR from V1 parts: 9.6 mm², later 10.8 mm² at 14A-E 14.0× (3.3 × 3.3 mm): command fetch + rect dispatch + DMA/MMU 0.9 · scanline rasteriser + blitter 1.1 · 8 alpha-blend units FP16 0.9 · 16 overlay layer pipes (fetch, decompress, scaler, HDR) 4.5 · glyph/subpixel-AA 0.6 · FB compression enc/dec 0.6 · line buffers 0.6 · glyph/tile cache 0.2. Status: **Open**, "V1's ~4 mm² stays as the record until then" (14A-E README §17.1). | nodes/14A-E/README.md; eventide-floorplan/out/round12/areas.md |
| C3 | 16 overlay layers in 2DKR | Display tile keeps "direct-scanout overlay planes … so games skip the compositor" (Kept, Dec 15) | Two layer stacks now exist (2DKR's 16 and the Display tile's planes). Split of duties is Q2. |
| C4 | Node 14A-E | 14A-E LOCKED; 2DKR is on its tile list (14A-E README scope). 06E DECISIONS: "No 2DKR row is added to 06E, since V1 places 2DKR on 14A-E." | nodes/14A-E, nodes/06E/DECISIONS.md |

## C. V1 against the real world (web-checked Dec 17 2026)

| # | V1 claim | Real world | Source |
|---|---|---|---|
| R1 | "a direct descendant of the blitter hardware that powered every PC from the IBM PC/AT onward" | The PC/AT had no blitter. On IBM PCs, drawing was done "via software" through the mid-1990s. First IBM PC-family BitBLT hardware: the 8514/A (April 1987, with the PS/2). Blitter lineage proper: Amiga (1985), Atari ST (1987). | Wikipedia "Blitter"; Wikipedia "IBM 8514/A" |
| R2 | "the Eventide APU achieves something no competitor can: the desktop is completely invisible to the 3D GPU" | Display controllers already compose overlay planes without the 3D GPU: Lunar Lake's display engine has "six planes per pipeline for advanced color conversions and compositions"; Android's Hardware Composer and Qualcomm's DPU compose layers in display hardware (Qualcomm reports 1–32% power savings from solid-fill planes alone). What none of them do is render and composite the *whole desktop* (windows, text, rects, blends) on a separate 2D engine with the 3D GPU powered off. The claim can stand if worded as "whole desktop", not "overlays". | AnandTech Lunar Lake deep dive p.6; source.android.com HWC; Qualcomm developer blog (solid-fill planes) |
| R3 | "a discrete GPU in desktop idle still draws 5–12 watts" | Plausible range for current dGPUs; not re-measured here. | — (not web-checked) |
| R4 | Routing table lists DWM, DirectComposition, DXGI overlays, Windows.UI.Composition | It omits Direct2D / DirectWrite (Windows' own 2D and text APIs) and GDI. Chromium (Skia) and Linux (Wayland/KMS) compositors are also not named. Gap, not an error. | — |

Sources:
- https://en.wikipedia.org/wiki/Blitter
- https://en.wikipedia.org/wiki/IBM_8514/A
- https://at-web1.www.anandtech.com/show/21425/intel-lunar-lake-architecture-deep-dive-lion-cove-xe2-and-npu4/6
- https://source.android.com/docs/core/graphics/hwc
- https://www.qualcomm.com/developer/blog/2023/10/how-reduce-power-consumption-qualcomm-displays-using-solid-fill-planes
