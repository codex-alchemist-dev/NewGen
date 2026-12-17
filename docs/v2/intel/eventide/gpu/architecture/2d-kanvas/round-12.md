# 2D Kanvas V2 round 12: fair baselines (Druid cut per frame, V1 2DKR), sub-1 ms typing at 1,000 Hz

Status: everything here is **Proposed**. Script: `round-12-calc.py`.

**Rule (Francis, Dec 17, verbatim):** "Also druid does NOT have to stay awake. Again. It can shut off when no 3d acceleration is needed." HWTD power-cuts Druid whenever no 3D work is queued. So every earlier "Druid awake floor" baseline is removed: the 24 Wh desktop day (round 7), the 4.5 J page load (round 11), and the 3 W / ≥ 5 W floors (rounds 6–7). The same rule applies to 2DKR, which HWTD also gates between frames. Its old fixed 0.08 W static is replaced by a small retained part.

## 1. Models (same work for every unit)

| | V2 2DKR | V1 2DKR | Druid, cut and woken per frame |
|---|---|---|---|
| Work per frame | Changed tiles only (K1), 5.6 pJ/layer-px with L5 | Whole frame on any change, ~25 pJ/layer-px (from V1 "~0.8W" peak at 16 layers 8K60) | Changed tiles, ~142 pJ/layer-px (round 6) |
| Awake while working | 0.08 W leakage for compose time at 10 G layer-px/s per core | same | V1 "3W sustained active floor" level for compose time at ~20 G layer-px/s (covers its dynamic) |
| Wake per frame | Rail recharge ≈ 20 nJ (16 mm², 3 nF/mm², 0.65 V); no context restore | same | Rail recharge 14 nJ (23 mm² D390, 0.45 V) + **context restore 5 µs + hold 10 µs at 3 W ≈ 45 µJ** |
| Always-on part | ≈ 5 mW retained (command ring, damage table, scan-counter link) on 14A-E; ≈ 2 mW on 06E (Q5 split) | ≈ 5 mW | none (fully cut) |
| Memory and link | Same for all: layer reads from Kache, Panel Replay of damaged tiles. Druid also writes and reads back its composed output. | | |

Estimates I chose (sensitivity in the script): gated capacitance 1–5 nF/mm², Druid restore 2–20 µs, Druid composition rate 10–40 G layer-px/s, 2DKR retained part 2–10 mW.

## 2. Desktop day, 8 hours (browse 3 h at 120 Hz / 8% damage, office 3 h at 40 Hz / 1%, video 2 h at 48 Hz / 50%)

| | Browse | Office | Video | **Day** | vs V2 |
|---|---|---|---|---|---|
| **4K V2 2DKR** | 13 mW | 5 mW | 21 mW | **0.10 Wh** | — |
| 4K V2 2DKR, Q5 split | 9 mW | 2 mW | 16 mW | **0.07 Wh** | — |
| 4K V1 2DKR | 214 mW | 57 mW | 68 mW | 0.95 Wh | 9.8× |
| 4K Druid, cut per frame | 63 mW | 4 mW | 115 mW | 0.43 Wh | **4.4×** |
| **16K V2 2DKR** | 159 mW | 10 mW | 306 mW | **1.12 Wh** | — |
| 16K V2 2DKR, Q5 split | 137 mW | 6 mW | 268 mW | **0.97 Wh** | — |
| 16K V1 2DKR | 3,964 mW | 996 mW | 1,206 mW | 17.3 Wh | 15.5× |
| 16K Druid, cut per frame | 1,099 mW | 37 mW | 2,137 mW | 7.68 Wh | **6.9×** |

What it says:
- **V2 2DKR is 4.4× (4K) to 6.9× (16K) lower than a Druid that HWTD cuts every frame.** It is 10–15× lower than V1 2DKR, mostly from K1 (changed tiles only) and L5.
- **Office at 4K is the one close case.** Druid at 4 mW vs 2DKR at 5 mW, because 1% damage at 40 Hz is so little work that 2DKR's 5 mW retained part dominates. With the Q5 split (2 mW) 2DKR is lower again. That makes this the strongest argument yet for Q5's always-on 06E part.
- **Where Druid loses most:** browsing and video, where every frame has work. Each frame pays 142 pJ per layer-pixel plus about 45 µJ of context restore.

## 3. Page load, first byte to final pixel (round 11 workload, 13 measured pages)

Every unit is gated per paint (8 paints over 1.5 s).

| | Work + wake | Always-on part over 1.5 s | **Total** | vs V2 |
|---|---|---|---|---|
| **V2 2DKR** | 3.21 mJ | 7.5 mJ | **10.7 mJ** | — |
| V2 2DKR, Q5 split | 1.38 mJ | 3.0 mJ | **4.4 mJ** | — |
| V1 2DKR | 8.92 mJ | 7.5 mJ | 16.4 mJ | 1.5× |
| Druid, cut per paint | 23.9 mJ | 0 | 23.9 mJ | **2.2×** (5.5× vs split) |

- The work itself is **7× cheaper** on 2DKR (3.2 vs 23.9 mJ). Most of 2DKR's total is its retained part over the 1.5 s, which is why the Q5 split matters here too.
- These replace round 11's 122 mJ vs 4,523 mJ (37×), which assumed Druid stayed awake.

## 4. Sub-1 ms chip-side typing at 1,000 Hz (beam racing)

Waterfall for one keystroke, mean case, 4K at 1,000 Hz:

| Step | µs | Running total |
|---|---|---|
| HID report into the I/O tile (8 kHz poll, mean wait) | 62.5 | 62.5 |
| Direct input path to the CPU: I/O tile → HWTD → LPE core, no OS stack (30–40 µs budget) | 35 | 97.5 |
| App handles the key and issues the glyph run (text-editor fast path, **assumed**) | 150 | 247.5 |
| Glyph from the cache (cold raster also ~0.05 µs) + 1 tile blend | 1 | 248.5 |
| Command to 2DKR over FOveros 2.0 + damage-group commit | 2 | 250.5 |
| Compose lead (band ahead of the beam) | 7.4 | 257.9 |
| Beam reaches the caret row: mean T/2 (round 9), lead-window miss 3.1% included in the worst case | 500 | **757.9** |

- **Mean 0.76 ms. Best 0.26 ms** (beam just above the caret row). **Worst 1.27 ms** (lead-window miss, one extra frame).
- **2DKR's own share is about 10 µs** (glyph, commit, lead). The rest is the poll, the input path, the app and the scan.
- **Sub-1 ms mean holds while the app's keystroke handling stays under about 390 µs.** The app time is the one assumption outside the chip's control. It needs a native editor fast path or the OS text-input service.
- Compared with round 8–9 (2.34 ms at 1,000 Hz), the gain comes from the 8 kHz poll (−0.44 ms), the direct input path replacing the 0.3 ms OS stack, and a 150 µs app instead of 1 ms.

**What must come true:**
- The I/O tile delivers key events to an LPE core in 30–40 µs without the OS input stack. That goes to the I/O thread as dependency X3b.
- The app commits one glyph run per key.
- The Display tile scan counter (X1, met) and on-demand scan start (X2) hold.
