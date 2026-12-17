# I/O tile V2: round 4 (Echo Lane: key-down straight to 2D Kanvas)

Status: round 4, every item PROPOSED. Nothing here is decided; Francis decides. V1 points are kept: the I/O tile is the system's input and connectivity hub, HWTD gates and power-cuts it, and V1's "display tunnels under 100 µs" stands.
Figure key: GIVEN = V1 or a decided V2 doc. CALC = derived here (inputs stated). EST = engineering estimate, not synthesised or measured.

Inputs used:
- 2D Kanvas round 13 (PR 554), `gpu/architecture/2d-kanvas/cross-tile-dependencies.md` row X3c: "Key-down also goes straight to 2DKR (35 µs); the OS registers the focused field (caret, font run, layout table, field type)." Echo path ~0.14 ms. 2D Kanvas owns the echo and the confirm/correct protocol. This doc sizes only the I/O side.
- IO-7 ruling (coordinator, Dec 17): the input budget runs from receipt at the I/O tile; the device poll is outside it. IO-7 options A (≤30 µs) and B (SPI/I3C, ≤40 µs) are in `NOTES.md`.
- X3b (round 3): key events reach an LPE core in ≈19 µs (gated core) or ≈9 µs (awake core).
- Display tile V2 (`tiles/display/README.md`): idle to first scan line ≈40 µs Hot, ≈115 µs Deep; the wake starts when the key reaches the I/O tile.
- FOveros 2.0: low-latency control paths stay on copper; photonic links can be dark while only the LP Island and 2DKR are awake.

---

## 1. What the Echo Lane is

A key-down takes two paths at once from the I/O tile:
1. **The normal path (X3b):** to an LPE core, then to the OS, then to the app. That path decides what the key really does.
2. **The Echo Lane (X3c, new):** a copy of the key event goes straight to 2DKR as a 16-byte record. No CPU core wakes for it. 2DKR draws the glyph at the caret speculatively and later confirms or corrects it against the app's real frame.

The I/O tile does not know glyphs, fonts or layouts. Its job is to deliver a clean, timestamped, ordered event to 2DKR as fast as it can, and to keep secret fields out of the lane.

## 2. Event record (16 bytes)

| Field | Bits | Notes |
|---|---|---|
| HID usage code | 16 | Raw HID usage; 2DKR maps it through the OS-registered layout table |
| Modifier state | 8 | Shift, Ctrl, Alt, AltGr, Meta, Caps, Num, Fn |
| Event type | 4 | Down, up, repeat |
| Device id | 8 | Which keyboard (built-in, USB, Bluetooth via Killer S1) |
| Sequence number | 20 | Per-device, wraps after ~1M events |
| HWTD timestamp | 48 | Same timebase HWTD uses; ~1 ns resolution |
| Field token | 16 | Copy of the focused-field token the OS registered (§4) |
| CRC / spare | 8 | |
| **Total** | **128** | 16 B (CALC) |

2DKR uses the sequence number and timestamp to match the speculative glyph to the later confirmed input. A gap in sequence numbers tells 2DKR it missed an event, so it falls back to the normal path for that field until the next confirm.

## 3. Latency on the I/O side (CALC from EST steps)

Measured from the last bit of the report arriving at the I/O tile, as in the IO-7 ruling.

| Step | Time |
|---|---|
| Report decode, timestamp stamp, record build | ≤0.5 µs (EST, fixed-function) |
| Echo gate check (field token valid and not secure) | ≤0.05 µs (EST, one register compare) |
| Copper control hop I/O tile → GPU-side 2DKR (FOveros 2.0 copper path, works with photonics dark) | ≤0.1 µs (EST) |
| Doorbell write into 2DKR's private event ring | ≤0.1 µs (EST) |
| **I/O side total** | **≤0.75 µs, budgeted as ≤1 µs** (CALC) |

Bus time before receipt (outside the ruling, shown for the full picture, from IO-7 option B): SPI 16 B report 6.4 µs, I3C ~13 µs.

Against X3c's 35 µs to 2DKR, the I/O tile uses ≤1 µs and leaves **≥34 µs** to 2DKR for waking and drawing. If the bus time is counted too, I3C still leaves ≥21 µs.

In parallel, the same decode fires the Display tile's wake pulse, so the panel starts waking (40 µs Hot, 115 µs Deep) while 2DKR draws. The Echo Lane never waits on the normal path.

## 4. Focused-field registration (I/O side only)

The OS text-input service registers the focused field with 2DKR (caret, font run, layout table, field type). The I/O tile only needs a short **field token** and a **secure flag**:
- When focus moves, the OS writes a 16-bit token and the field type into a small register file on the I/O tile (8 entries, EST ≤64 B of flops).
- **Secure fields get no echo.** If the field type is password, PIN or any secure-input field, the I/O tile leaves the Echo Lane closed for that token and the key goes only by the normal path.
- **The PSM can force the lane closed.** On the secure desktop (sign-in, UAC-style prompts, credential entry), the PSM tile sets a lane-kill bit that the OS cannot clear. The lane stays closed until the PSM releases it.
- The echo copy goes only into 2DKR's private ring, never into shared memory and never to another tile.

## 5. Cost (EST)

| Item | Figure |
|---|---|
| Peak event rate | A fast typist at ~15 keys/s makes ~30 events/s; a gaming keyboard at 8 kHz scan with full N-key rollover is the worst case: 8,000 × 10 keys × 128 b ≈ **10 Mb/s** (CALC). Typical is ~1.3 Mb/s at 1 kHz polling. |
| Area | ≤0.01 mm² on 14A-E (decode, record build, 8-entry field-token file, ring pointer) |
| Power | ≤0.1 mW while typing; zero when the lane is power-cut by HWTD |
| Wires | Rides the existing FOveros copper control path; no new link |

## 6. Wake order on a keypress from idle (I/O view)

1. Key report arrives at the I/O tile (t = 0).
2. At ≤1 µs: the record is in 2DKR's ring, the Display wake pulse has fired, and the X3b event is on its way to an LPE core.
3. 2DKR wakes and draws the glyph (2D Kanvas budget, ≤35 µs to 2DKR).
4. Display: first line at ≈40 µs Hot or ≈115 µs Deep.
5. LPE core restored at ≈71 µs, key accepted by the OS handler at ≈80 µs (PSM round 4 resume chart). The app's confirmed frame follows. 2DKR confirms or corrects.

## 7. Open for Francis (not settled here)

- The Echo Lane adds a second consumer of keystrokes. With secure fields excluded and the PSM kill bit, no keystroke leaves the I/O tile except to 2DKR's private ring. Francis decides whether that is enough or whether echo should be opt-in per app.
