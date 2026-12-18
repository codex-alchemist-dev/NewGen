# 2D Kanvas V2 round 20: review challenges (video credit, scroll ownership, external ratio)

> **File status (Dec 18):** current.

All items are PROPOSED. Arithmetic: `round-20-calc.py`.

## 1. Video, credited against a power-cut Druid that also uses Display planes

Round 14's 4.9× compared 2DKR against Druid *composing* the video. That is not the fair baseline. A power-cut Druid would also put the video on a Display plane (MPO) and only draw the controls. In this comparison both paths use the plane:
- the decoded frame is read by the Display plane and scaled there (D42);
- each compositor draws only the controls and captions (12% of the window, ~10 updates/s, shown 20% of the time).

| One hour, 4K60 in a 2560 × 1440 window | 2DKR + plane | Druid (cut) + plane | Ratio |
|---|---|---|---|
| MFX decodes to ZAM: compositor + memory | 15.0 mWh | 18.6 mWh | **1.24×** |
| MFX decodes to a Kache ring: compositor + memory | 4.6 mWh | 8.1 mWh | **1.78×** |
| System (adds the panel link and window drive: 8.8 + 10.0 mW) | 23.4–33.8 mWh | 26.9–37.4 mWh | **1.1–1.15×** |

- **The fair video credit is 1.2–1.8× on compositor and memory, and about 1.1× on the system.** Video is a Display-plane job, and both compositors use the plane.
- **Almost all of Druid's excess is its warm-cut residual:** 3.4 mW against 2DKR's 0.26 mW retained part. Control redraws add 0.12 mW.
- **If HWTD deep-cuts Druid during long playback** (D15 deep, 1.7 mW), 2DKR's margin falls to 1.4 mW.
- Round 14's 4.9× stays in the record as "against Druid composing the video". SUMMARY and the report now lead with this fair figure.

## 2. Panel scroll is a 2D Kanvas feature

The Panel Scroll Store (round 16, Display D45) is **2DKR's feature**. It follows V1's 16 hardware layers, "each independently scrollable".
- **Who does what.** 2DKR owns the scroll: it keeps the surface, rasterises the strips, runs the origin curve (K7), and issues the iDP Scroll Region commands. The Display tile carries them over the link, as it carries every 2DKR band. The TCON holds the store.
- **Subpixel text stays sharp.**
  - 2DKR rasterises each strip with six-channel subpixel coverage for the panel's layout (X5).
  - The origin moves in whole rows of the subpixel pattern, so stored text lands on the same subpixel phase it was drawn for. On XCD-LED's hexagonal layout that pattern repeats every 2 rows.
  - At the end of a fling, 2DKR snaps the final position to the pattern. A slow drag that sits between rows for longer than one frame gets its visible strip re-rasterised at the new phase: one screen of text at 4K is ~1.5 µJ per glyph run, well under a frame.
- **Partial redraw while scrolling.** Content that changes inside the scrolled surface (a caret, an animated image, a live counter) is written into the store as small damage blocks in surface coordinates, under K1's tile rule. Only those blocks cross the link. Overlays on top (sticky header, fixed elements, cursor) stay override blocks.
- **When it falls back.** Photo- or noise-heavy pages that don't fit the store, and scroll regions beyond the store's region count, fall back to the plane path (round 15), still driven by 2DKR.

## 3. External 4K: 5–7× reconciled with the 4.8× basis

The two figures used different boundaries:
- the internal-panel day (4.8×, round 17) counts the panel link and the panel drive;
- the external day (6.4×, round 19) counts only the SoC side, because the monitor runs on mains.

On the internal basis, with the monitor's drive counted at the same 45 pJ per damaged pixel (0.029 Wh per day at 4K):

| 4K day, system | SoC side only | Internal basis (drive counted) |
|---|---|---|
| Internal NewGen panel | — | **4.8×** |
| External, Panel Replay + inline DSC | 6.4× | **4.9×** |
| External, Compressed Hold in Kache | 2.0× | 1.9× |

**On one basis, internal and external Panel Replay agree at about 4.8–4.9×.** The 6.4× (and 6.9× at 8K) is the battery-side figure for an external monitor, and is quoted only with that label.
