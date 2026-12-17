# 2D Kanvas V2 round 9: tear-free beam racing per tile

> **File status (round 18 audit, Dec 17):** Per-tile beam racing still holds. With Display's Event Scan (D25), single-band keypresses skip the beam wait (round 13).

Status: **Proposed** (refines K1 + inline composition). Script: `round-9-calc.py` (analytic result checked by Monte Carlo).

## The rule
A **damage group** is one app commit. Examples: a typed glyph plus the caret, or a cursor move. When it reaches 2DKR:
- If the group's **top row is more than one inline-compose lead below the beam**, it joins **this** scan. The beam has not reached any of its tiles yet, so nothing tears.
- Otherwise, including when the beam is already inside the group, the **whole group waits for the next scan**. A group never splits across two scans, so a word can't show half old and half new.

The scan position comes from the Display tile's scan counter. The Kept beam-raced slice warp already uses that same counter.

## Why it saves half a frame
Let d be the distance from the beam down to the group's top, as a fraction of a frame. A random keystroke makes d uniform on [0, 1).
- The group lights after d·T, or after (d + 1)·T if it falls inside the lead window l.
- So the mean wait is **E = T·(½ + l) = T/2 + t_lead**.

Round 8's latch-at-scan-start rule averaged **T + t_lead** on a panel that is already scanning. Racing removes T/2.

Note on round 8: its typing figures already assumed the panel was idle at 0 Hz (V1 Refresh On Demand), with a scan started on demand. Racing makes those same figures hold when the panel is **already scanning**, for example during video, a scroll, or on a fixed-rate external monitor. Before racing, that case cost an extra half frame.

## Results (4K, 2,160 lines; same assumptions as round 8: 1 kHz poll, OS 0.3 ms, app 1.0 ms, lead 31 µs)

| Rate | Frame | Wait, latch at scan start | **Wait, per-tile race** | Lead-window miss | **Typing total, racing** | Typing total, latching |
|---|---|---|---|---|---|---|
| 60 Hz | 16.67 ms | 16.70 | 8.36 | 0.19% | 10.17 | 18.51 |
| **120 Hz** | 8.33 ms | 8.36 | **4.20** | 0.37% | **6.01 ms** | 10.17 |
| 240 Hz | 4.17 ms | 4.20 | 2.11 | 0.74% | 3.92 | 6.01 |
| **1,000 Hz** | 1.00 ms | 1.03 | **0.53** | 3.10% | **2.34 ms** | 2.84 |

- At **120 Hz**, typing comes to **6.0 ms** whatever the panel is doing (it was 10.2 ms while scanning), against 18.5 ms on Druid composition.
- At **1,000 Hz**, typing comes to **2.34 ms** (it was 2.84 ms). 1.8 ms of that is poll + OS + app. With an 8 kHz poll it is 1.90 ms.
- The cursor plane and a small dragged object (where the group spans both the old and new position) gain the same half frame. **Scroll does not**: it moves the whole layer, so its group always contains the beam, and it keeps round 8's latch.

## The price of the race window
- **Misses.** A group whose top is inside the lead window (31 µs ahead of the beam) slips one frame. How often that happens is t_lead / T: **0.37% at 120 Hz, 3.1% at 1,000 Hz**. The cost is already included in the mean above. The worst single keystroke is T + t_lead (8.4 ms at 120 Hz), the same as without racing.
- **Atomic swap.** New tile contents go to spare tiles in Kache. A **64-entry pending-swap table** (tile id → new pointer, about 400 B plus comparators) is checked as each band is composed. The whole group's entries flip together on one compare against the scan counter. Spare pool: 64 tiles × 48 KB (64 × 64 px × 96-bit) ≈ **3 MB of Kache**. Area **< 0.01 mm²**. Energy: one table lookup per tile fetch while entries are pending, in the microwatt range.
- **What must come true.** The panel scans top to bottom in a known order, and the Display tile exposes its scan counter to 2DKR with jitter well under the lead (31 µs). A group must be fully composed into spare tiles before the compare, which takes less than 10 µs for a glyph (round 7).
