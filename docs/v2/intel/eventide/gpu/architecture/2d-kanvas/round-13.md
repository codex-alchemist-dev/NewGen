# 2D Kanvas V2 round 13: speculative echo, Event Scan, ≤ 1 mW retained, page load > 10×, burst leakage

> **File status (round 18 audit, Dec 17):** Speculative echo misses are now 0 measured once context-sensitive pairs are flagged (round 14 §4). Office at 4K is 11× in round 17's model (13× here). Ratios in this file are compositor only.

Status: everything here is **Proposed**. Scripts: `round-13-calc.py`, `round-13-echo.py` (HarfBuzz measurement).

## 1. Speculative keystroke echo (app-side fast path)

**How it works.**
1. The OS text-input service (TSF on Windows, text-input on Wayland) registers the focused text field with 2DKR. It passes the caret position, the font run (font, size, colour), the line box, the clip rect, the field type and the active keyboard layout table.
2. On key-down, the I/O tile sends the key to 2DKR over the direct input path, in parallel with the normal path to the CPU.
3. 2DKR maps the key to a character, draws the glyph from its cache at the caret, and composes it straight away (Event Scan, §2).
4. When the app commits its real glyph run, 2DKR reconciles. If the result matches, nothing changes. If it differs, 2DKR replaces it in the next block update.

**When echo is off** (the OS flags the field and 2DKR waits for the app):
- IME composition.
- Complex scripts (Arabic, Indic and others that need full shaping).
- Non-text fields.
- Fields where the app transforms input.

**Password fields** echo the mask glyph only. 2DKR sees keys only for the registered focused field, with the same trust as the compositor.

**Correctness, measured.** 4,000 random keystrokes per case. Each echo is compared with HarfBuzz shaping of the line so far plus the new character. It counts as a miss if the glyph differs, its position is off by ¼ device px or more, or any earlier glyph on the line changes.

| Corpus / font | Naive echo (character → glyph, no kerning) | **Pair-aware echo** (2DKR also holds the font's pair adjustments) |
|---|---|---|
| English prose (V2 docs) / Inter, with kern, liga and calt | 14.6% miss | **1.9%** |
| English prose / DejaVu Sans, with kern | 6.8% | **0.2%** |
| Code (2 repo files) / JetBrains Mono, calt ligatures | 0.9% | **0.8%** |

- **Pair-aware echo is right 98–99.8% of the time.** About 860–990 distinct character pairs per corpus, so the pair table is a few KB per font.
- **The remaining misses** are contextual forms longer than a pair, such as `===` in code ligatures and Inter's contextual alternates. Each shows the wrong glyph or a ¼–1 px offset until the app's commit replaces it, about 0.15 ms later with Event Scan. That is under one 1,000 Hz frame, so no one should see it.

## 2. Typing at 1,000 Hz with Display's Event Scan and Priority Band Insert

The Display tile (round 3, PR 548) offers a keypress update from Hot standby (D14) in about 0.25 ms. This uses **D25 Priority Band Insert**: one band written out of order, ahead of the regular top-to-bottom scan.

**2D Kanvas agrees** to relax X2's top-to-bottom rule for single bands. The conditions:
- A damage group that fits in one band (a glyph, the caret, a small widget) may use Priority Band Insert.
- A group spanning several bands keeps the round-9 beam-racing rule, so nothing tears.

**2DKR render time for a keypress is about 10 µs:**
- glyph from the cache: 1 µs
- commit: 2 µs
- compose lead: 7.4 µs

That is well inside the 100 µs Display assumed, so the 100 µs figure is confirmed with about 90 µs to spare.

Waterfalls (µs), with Event Scan block update taken as 30 (range 10–50):

| Step | Round 12 (app + beam racing) | App + Event Scan | **Echo + Event Scan** |
|---|---|---|---|
| HID 8 kHz poll | 62.5 | 62.5 | 62.5 |
| Input path | 35 (to LPE) | 35 (to LPE) | 35 (straight to 2DKR) |
| App handles the key | 150 | 150 | — (it runs in parallel, reconciles later) |
| Glyph (+ keymap) | 1 | 1 | 1 |
| Commit | 2 | 2 | 2 |
| Compose lead | 7.4 | 7.4 | 7.4 |
| Beam / Event Scan block | 500 (mean T/2) | 30 | 30 |
| **Total** | **758** | **288** (268–308) | **138** (118–158) |

- **App path with Event Scan: about 0.29 ms**, which matches Display's 0.25 ms.
- **Speculative echo with Event Scan: about 0.14 ms.** What's left is mostly the USB poll (62.5 µs) and the input path (35 µs).

**Panel requirements** (Display / XCD-LED):
- **Event Scan:** a single band updated within 10–50 µs of request.
- **D14 Hot standby:** no wake penalty from 0 Hz.
- **D25:** out-of-order single-band write.
- **In-Pixel Hold:** keeps every other row lit, so replay is free and **2DKR drops its 16K replay buffer** (X4's late-band repeat is now handled by the panel). The 3 MB of beam-racing spare tiles (round 9) stays; it serves atomic swap, not replay.

## 3. Retained power ≤ 1 mW, so office mode is no longer close

Nothing is offloaded. 2DKR keeps less state and keeps it on cheaper cells.

| Retained item | Power |
|---|---|
| Damage table, layer descriptors, ring pointers: ~16 KB at 4K (~170 KB at 16K) in 06E 0.2 V retention cells | 0.002 mW (0.025 at 16K) |
| Always-on micro-core at 0.2 V (wake FSM, HWTD and scan-counter listener), ~0.02 mm² | 0.05 mW |
| Config registers in retention flops (~4 KB) | 0.01 mW |
| FOveros 2.0 links dark between bands (V1: dark links leak nothing) | 0 |
| On-tile glyph cache (0.7 MB): written back to its Kache tier on cut, refilled on demand | 0 |
| Line buffers: not retained; the first band refills from Kache (a normal read) | 0 |
| Retained-rail regulator and clock-gate overhead | 0.2 mW |
| **Total** | **0.26 mW at 4K, 0.28 mW at 16K** (was ≈ 5 mW) |

**Office at 4K: 2DKR 0.46 mW vs Druid cut per frame 6 mW, so 13× (was 1.2×).** The retained part now needs the always-on micro-core on the 06E rail, which is Q5's split option in its smallest form. It is the clearest case yet for Q5.

## 4. Page load past 10×

Mean page in mJ, first byte to final pixel, display work only:

| Component | Druid cut per paint | Druid with L3 too | 2DKR round 12 | **2DKR round 13** |
|---|---|---|---|---|
| Fills and paths | 3.30 | 3.30 | 0.14 | 0.14 |
| Images | 0.25 | 0.25 | 0.015 | 0.015 |
| Text | 0.10 | 0.10 | 0.01 | 0.01 |
| Composition | 18.8 (4 layers) | 9.4 (2 layers) | 1.99 (4 layers, 15 pJ) | **0.37** (L5 5.6 pJ, L3 → 2 layers) |
| Wake + shader warm (8 paints) | 0.02 | 0.02 | — | — |
| Leakage while composing | — | — | 1.06 (whole tile) | **0.13** (one core active, rest gated) |
| Always-on part over 1.5 s | 5.55 (3.7 mW residual) | 5.55 | 7.5 (5 mW) | **0.39** (0.26 mW) |
| **Total** | **28.0** | **18.6** | 10.7 | **1.06** |

- **26× against Druid cut per paint, and 18× even when Druid gets the same L3 pre-flatten.** Round 12 had 2.6×.
- Three changes do it:
  - Retained power falls from 5 to 0.26 mW (§3).
  - Leakage is gated per core inside each paint, so only the one active core leaks.
  - L5 plus L3 pre-flatten: static layers such as the page background and chrome are merged once, so each paint blends 2 layers, not 4.
- Batching paints into fewer passes adds little here, because 8 paints in 1.5 s rarely fall in one frame. Gating and retention are what matter.

## 5. Vector bursts: the leakage term and finer gating

**Shader warm, now measured.** The Druid thread measured it with GPGPU-Sim and AccelWattch (Druid PR 565): **≈ 39 nJ per core (28–59)**, so **≈ 0.79 µJ for all 20 cores** (V2 Druid, D10 "Go wide"). That replaces my 98 nJ derivation.
- Under Druid D14, a cut Druid wakes **at least 4 cores** (one per layer). So even the smallest burst pays 0.5 µJ wake + 0.16 µJ warm + 4 cores' hold. The hold is the D15 break-even, scaled to the cores woken: 0.1 µJ for 4.

**Full-screen 4K leakage term:** 0.08 W × 0.82 ms = **65.7 µJ**, which was two-thirds of 2DKR's 98.9 µJ. With **finer gating during the burst**, only one vector engine, one Kanvas Core, the front end and one layer pipe are powered (4.9 mm² of ~16), so leakage drops to **20.1 µJ**.

| Shape | Druid (wake + warm + hold + dynamic) | 2DKR, whole tile awake | Ratio | **2DKR, fine-gated** | **Ratio** |
|---|---|---|---|---|---|
| Icon 48 px (Druid wakes 4 cores) | 0.94 µJ | 0.039 | 24× | 0.033 | **29×** |
| Button 400 × 96 (4 cores) | 4.60 µJ | 0.464 | 10× | 0.273 | **17×** |
| Card 1200 × 800 (20 cores) | 97.8 µJ | 11.5 | 8× | 6.27 | **16×** |
| Full-screen 4K SVG (20 cores) | 831 µJ | 98.9 | 8× | 53.3 | **16×** |

- With the measured warm, Druid's fixed cost per burst is 0.76 µJ at 4 cores and 1.8 µJ at 20. That matters only for small shapes; large shapes are set by per-pixel energy.
- **Finer gating lifts large shapes from 8× to 16×.** The icon ratio falls from round 12's 106× to 29×, because Druid's warm is now measured (0.16 µJ for 4 cores, not 3 µJ).
- With 4 engines the time quarters but the active area quadruples, so leakage energy does not change.
