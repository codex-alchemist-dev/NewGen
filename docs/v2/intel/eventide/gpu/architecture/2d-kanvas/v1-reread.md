# V1 re-read (Dec 17, Francis rule) and V1 check of every proposal

Rule (Francis, Dec 17, relayed): "Make sure V2 threads first thing to ever does is read V1 and surrounding V1." This folder's V1 base is v1-framing.md plus the additions below.

## V1 pages read

**Read in full**

| Page | What 2DKR takes from it |
|---|---|
| `Intel/Eventide/GPU/2DKanvas/` | The tile's own page (v1-framing.md §1–5). It links only to the hub. |
| `Intel/Eventide/Tile/Display/` | Unified Display Engine, iDP 1.0, 96-bit colour, VRR |
| `Intel/Eventide/Technology/ThreadDirector/` | Path swap, frame classification, Refresh On Demand, smoothness-first arbitration, quiescence |
| `Intel/Eventide/GPU/Druid/` | Druid's 3 W floor workloads |

**Read section by section**

| Page | Sections |
|---|---|
| `Intel/Eventide/index.html` (hub) | Package diagram, 14A-E card, graphics section, 2DKR card, Display Engine, families, AFFINITY, XeLL Pro+ |
| `Intel/Eventide/GPU/Elementalist/` | Compounding table and the 2DKR multiplier |

**Scanned for 2DKR, desktop, composition and colour terms**

| Page or file | Coverage |
|---|---|
| Six family pages (`Family/*`) | Each scanned |
| SKU pages | All 108 scanned. The 2DKanvas, Display and LP Island sections were read on X9-599HKX, A3-535UL and I3-536F. |
| `Sony/XCD-LED/` | Colour system |
| `scripts/generate-eventide-skus.js`, `eventide-sku-model.js`, `generate-eventide-family-pages.js` | Scanned |
| `Intel/Eventide/assets/tile-catalog.js`, `tile-sizes.js`, `spec-engine.js` | Scanned |
| `NAVIGATION.md`, `assets/nav.js` | Scanned |

## New V1 lines found on the re-read

- **Display tile:**
  - "A unified display architecture that decouples rendering from presentation."
  - iDP 1.0 "16K (16384×9600) 1200 Hz 96-bit (RGB+MCY)".
  - DP 2.1b also reaches "16K (16384×9600) 480 Hz".
  - "96-bit color: 32-bit RGB foundation plus 16-bit Cyan and 16-bit Yellow MCY correction channels".
  - "On conventional RGB displays (sRGB, DCI-P3), MCY channels are discarded."
  - XCD-LED is called "a 5-channel display".
  - VR use case: "Discrete GPU renders content while Integrated powers desktop UI."
- **XCD-LED page:**
  - "6-PRIMARY RGBMCY COLOR SYSTEM".
  - "The Meridian controller presents these as a unified 6-primary pixel to the ren[derer]".
  - "Each target color is mapped to the nearest pure primaries on the 6-primary gamut hull". The mapping is done by the panel's Meridian controller with a "6-primary gamut LUT".
- **Thread Director:**
  - "Refresh On Demand … The panel simply does not refresh until content changes. A static page costs the display engine nothing at all."
  - "the kernel itself goes fully tickless … with the GNA standing watch. The next input resumes it".
  - "System Quiescence: Coordinates refresh-on-demand (0Hz display) and the tickless OS idle state".
- **Druid:** the 3 W floor covers "UI compositing in light games, hardware video decode overlay, Windows animation effects".
- **Hub XeLL Pro+:** "Reads mouse and controller input at the hardware level, shifts the completed frame in the direction of motion before it reaches the display".

## New V1-vs-V1 conflicts (added to v1-conflicts.md; A12 cleared by the HWTD rule)

- **A10. 16K size.** The Display page says 16384×9600. The SKU generator says 15360×9600. Round 3 now carries both.
- **A11. Channel count.**
  - The Display page describes RGB + C + Y, "a 5-channel display", with A reserved.
  - The XCD-LED page is 6-primary RGBMCY.
  - The Display page's "32-bit precision" per R, G and B does not add up to its own 96-bit total.
- **A12. Who animates and composites UI.**
  - Druid's page lists "Windows animation effects" and "UI compositing in light games" as Druid workloads.
  - 2DKR's routing table sends Windows.UI.Composition (UWP/WinUI animations) to 2DKR.
  - The Display page's VR case has the "Integrated" GPU powering the desktop UI.

## V1 check of every V2 proposal

| Item | Contradicts V1? | Finding |
|---|---|---|
| K1 damage / tile elimination | No | Extends TD Refresh On Demand ("does not refresh until content changes") to partial changes. |
| K2 Vector Engine, K3 Blur | No | Fixed-function only. Keeps "Zero shaders". |
| **K4 six channels** | **Wording fixed** | I wrote "Puretone mapping stays on the Display tile". V1 XCD-LED puts that mapping in the panel's Meridian controller. Corrected: 2DKR carries the channels untouched, and the mapping stays downstream in the panel's Meridian controller. The 5-vs-6-channel V1 conflict (A11) is left to the coordinator. |
| K5 Kanvas Cores | No | V1's "8 parallel" blend units become 8 per core: more detail, same design. |
| K6 targets | No | Raises 2DKR's 8K60 toward the Display tile's 16K, which is still below the Display tile's 1,200 Hz. |
| **Round 2/3 storage at 8 B/px** | **Flag** | V1 transport is 96-bit (12 B/px), and its MCY is 16-bit. 8 B/px is fine for RGB and 10-bit layers. Layers that carry full V1-depth MCY need 12 B/px. At V1 depth the 16K full redraw from Kache is 1.22 W (15360×9600) or 1.30 W (16384×9600), so under 1 W does not hold for a full redraw. At 10% damage with everything in ZAM it is 0.89 W and 0.95 W: it holds, with a thin margin. |
| **Round 2 "full redraw under 1 W at 16K60"** | **Flag** | True only at 15360×8640. At V1's 16384×9600 it is 1.06 W even at 8 B/px. The realistic-damage figures stay under 1 W at every V1 size. |
| K7 Kanvas Motion | No | V1 already reads input at the hardware level (XeLL Pro+), and TD resumes on input. Under the HWTD rule it is not a role change. |
| K8 cadence telemetry | No | Extends TD "Display Refresh-On-Demand Coordination". |
| K9 Secure Top Layer | No | Uses one of V1's 16 layers. |
| K10 routing | No | Extends V1's table. |
| Inline composition (round 2c) | No | V1 already has "the display controller reads directly from the overlay compositor's output buffer"; this goes one step further. |
| Q3 Druid fallback | Withdrawn | HWTD rule: either unit takes desktop work whenever HWTD places it. A12 is not a conflict. |
