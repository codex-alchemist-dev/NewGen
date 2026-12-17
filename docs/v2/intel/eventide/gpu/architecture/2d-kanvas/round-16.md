# 2D Kanvas V2 round 16: the panel scrolls its own rows

> **File status (round 18 audit, Dec 17):** §0 and §2 cover link and compositor only. §5 is the whole display path on Display's agreed drive basis (PR 643), and it is the current figure.

All items are PROPOSED. Arithmetic: `round-16-calc.py` (run with `python3 -I`). Display inputs are taken from the Display tile README on v2-docs (plane blend at 5.6 pJ per pixel-plane: Display PR 624 confirmed D3's 0.5 pJ is blend-only, so 2DKR's 5.6 pJ is like-for-like):
- panel drive: 1 pJ per subpixel drive, 6 per pixel (D1);
- electrical panel link: 4 pJ/bit after coding (D27);
- iDP-Light: 0.5 pJ/bit (D17);
- iDP-Pack: 60-bit panel-native pixels, coded 6:1, so 10 bits per pixel on the wire (D27);
- In-Pixel Hold: one IGZO 2T0C gain cell per subpixel (D13).

## 0. Correction first: the panel link was never in 2DKR's figures

Rounds 12–15 used 9.7 fJ/bit for "the link". That is the on-package hop from 2DKR to the Display tile over FOveros 2.0, and it is right for that hop. The **panel link** (Display tile to panel) and the **panel drive** were never in 2DKR's figures. They are the same in every path, so the ratios between paths in those rounds were for the compositor's own energy, not the whole display path.

At system level they matter.
- A full 4K frame costs 332 µJ on the electrical panel link and 41 µJ on iDP-Light. The panel drive adds 373 µJ for SDR on Display's agreed basis (§5; this section first used a retired 50 µJ figure).
- Round 14's scroll at 1,000 Hz, with the electrical link and SDR drive added, is 2DKR 865 µJ vs Druid 2,920 µJ per frame. That is **3.4×, not 14×**.
- 14× remains the right figure for the compositor alone.
- Round 14's wording is corrected to say this.

That is why the panel link is worth attacking. With the electrical link it is the largest single cost of a scroll.

## 1. Option A: shift rows inside the pixel array (IGZO In-Pixel Hold)

| Variant | How | Result |
|---|---|---|
| A1: analog copy from row to row | Each gain cell takes its neighbour's charge | **Rejected.** A value passes through up to 2,160 copies in one full-screen scroll. 10-bit needs each copy accurate to 0.45 ppm, and charge-sharing copies can't do that. |
| A2: read back and rewrite | Each subpixel is read through its read TFT into a column ADC (10-bit), then rewritten k rows up | Needs 23,040 column ADCs at 2.16 MS/s each at 1,000 Hz. Readback costs ~6.1 pJ per subpixel (5 fJ/step SAR plus the read line), **305 µJ per 4K frame**, on top of the drive. That is about what the electrical link costs and 7× what iDP-Light costs. **Not worth it.** |
| A3: SRAM-in-pixel (phones, D13) | Digital copy, exact, over a 60-bit bus between neighbouring pixels | About 50 fJ per bit moved: **7.8 µJ per frame on a 1080 × 2400 phone**. Works for small panels with SRAM in the pixel. Large panels use IGZO, so it doesn't apply to them. |

The IGZO pixel memory is a good place to *hold* an image and a poor place to *move* one.

## 2. Option B: Panel Scroll Store in the TCON (recommended)

**How it works.**
- **Lineage.** This is hardware scrolling as the VGA start-address register and the Amiga's scroll registers did it, plus a modern panel-side frame store like the one PSR2-class panels already keep. It is part of the blitter revival.
- **Store.** The panel's TCON keeps the scroll surface in a store, coded the same way as on the wire.
- **Strip only.** The Display tile sends only the new strip plus a new **origin**. The TCON drives each row from its store at that origin.
- **New link command.** iDP gains a "Scroll Region" command: a rectangle, an origin and the new strip. Several regions are allowed, so nested scrollers work.
- **Overlays.** The sticky header, fixed elements and cursor are composed by the Display tile, which has the content underneath them in Kache. They are sent as **override blocks** that replace the stored content for those blocks. Translucent overlays work because Display has already composed them.
- **Timing and wake.** The origin latches per frame, or per band, as in round 15. 2DKR still rasterises only the strip (round 15). Between strips the link parks (D6).

**Per frame and per screen scrolled (4K, 4,320 px/s, overlays cover 8% of the screen).** The panel drive is the same in every option and is left out here; §5 adds it.

| Rate | Panel link | Store read cost | Round 15 + panel link | **Panel Scroll** | Gain |
|---|---|---|---|---|---|
| 1,000 Hz | electrical, 4 pJ/bit | 0.4 pJ/bit | 472 µJ (236 mJ/screen) | **73 µJ (36.7 mJ/screen)** | **6.4×** |
| 1,000 Hz | electrical | 1.0 pJ/bit | 472 | 119 (59.6) | 4.0× |
| 1,000 Hz | iDP-Light, 0.5 pJ/bit | 0.4 pJ/bit | 182 (90.9) | **50 (24.8)** | **3.7×** |
| 1,000 Hz | iDP-Light | 1.0 pJ/bit | 182 | 95 (47.7) | 1.9× |
| 120 Hz | electrical | 0.4 pJ/bit | 475 (28.5) | **81 (4.9)** | 5.9× |
| 120 Hz | iDP-Light | 0.4 pJ/bit | 184 (11.1) | **53 (3.2)** | 3.5× |

- **Link traffic** while scrolling at 1,000 Hz falls from 82.9 to 6.8 Gbit/s, 12× less. The rest is the overlays.
- **The store's read energy decides the result.** At 0.4 pJ/bit, the cost of an SRAM read like Kache's, Panel Scroll wins on both links. At 1 pJ/bit it still wins: 4.0× on the electrical link and 1.9× on iDP-Light.
- **Store size at 4K.**

  | Store holds | At 6:1 | At the measured 52.7:1 median |
  |---|---|---|
  | 1.1 screens (visible + strip margin) | 10.9 MB | 1.2 MB |
  | 2 screens | 19.8 MB | 2.3 MB |
  | 3 screens | 29.7 MB | 3.4 MB |

  - 16K at 6:1 needs 188 MB per screen. So at 16K the store must be lossless-coded (UI pages measure 52.7:1 median; round 6), or limited to the scroll regions.
  - Photo- or noise-heavy pages fall back to the round 15 plane path.

**What must come true.**
- The panel maker fits a coded frame store in the TCON: ~2–11 MB at 4K, SRAM-class, with reads at or below ~0.5 pJ/bit. Today's PSR panels have a store but not that read energy.
- iDP gains the Scroll Region command and override blocks (Display thread).
- The OS hands scroll offsets to 2DKR through K7, as in round 15.

## 3. What this does to the scroll story

| Path, 4K at 1,000 Hz, electrical link, per screen scrolled | mJ |
|---|---|
| Druid composes the screen (round 14 + panel link) | 1,274 |
| 2DKR composes the screen (round 14 + panel link) | 246 |
| 2DKR + Display plane (round 15 + panel link) | 236 |
| **2DKR + Panel Scroll Store** (this round) | **37** |

Panel drive is in none of these rows; §5 adds it (187 mJ per screen for SDR). The plane path (round 15) helps the SoC. The Panel Scroll Store is what removes the full-screen link cost.

## 4. Round 15 restated on one blend figure (X7 settled)

Display PR 624 confirms that D3's 0.5 pJ is blend-only. 2DKR's 5.6 pJ per layer-px (fetch, decompress, format, blend) is the like-for-like figure, so round 15's plane gains are restated on 5.6 pJ. Display accepted the asks as D41 (origin curve) and D42 (MIP scaler, 0.15 mm²).

| Case | Rate | At 5:1 | At the measured 52.7:1 |
|---|---|---|---|
| Scroll, per 4K screen | 1,000 Hz | 80.0 → 70.1 mJ (**1.1×**) | 45.4 → 35.5 mJ (**1.3×**) |
| Scroll | 120 Hz | 9.6 → 8.6 mJ (1.1×) | 5.5 → 4.4 mJ (1.2×) |
| Exposé, 8 windows | 1,000 Hz | 71.3 → 55.9 mJ (**1.3×**) | 46.8 → 26.3 mJ (**1.8×**) |
| Exposé | 120 Hz | 9.0 → 6.8 mJ (1.3×) | 6.0 → 3.2 mJ (1.9×) |
| Snap | 1,000 Hz | 40.5 → 39.8 mJ (**1.0×**) | 23.2 → 18.2 mJ (**1.3×**) |
| Snap | 120 Hz | 4.9 → 4.8 mJ (1.0×) | 2.8 → 2.2 mJ (1.3×) |

On its own, the plane path is a small gain: 1.0–1.9×, most of it from 2DKR staying power-cut rather than from cheaper blending. 2DKR's own scroll power stays 0.35 mW at 1,000 Hz. The large gain comes from the Panel Scroll Store (§2), which removes the full-screen panel link.

## 5. Reconciled with Display (PR 635 D45, PR 643): the whole display path

**The agreed basis (Display PR 643).** Panel drive is 15 pJ per subpixel write × damaged pixels × 3 writes for SDR, or 6 for wide-gamut and HDR. A scroll counts as a full frame. A 4K SDR frame therefore costs **373 µJ**. This round's §0 used round 2's retired 1 pJ per write (50 µJ per frame), which is replaced here.

The store does not change the drive, because every pixel is still rewritten each frame.

| Whole display path, per 4K screen at 1,000 Hz, electrical link | SDR (3 writes) | Wide-gamut/HDR (6 writes) |
|---|---|---|
| Druid composes (round 14) | 1,460 mJ | 1,647 mJ |
| 2DKR composes (round 14) | 433 | 619 |
| 2DKR + Display plane (round 15) | 423 | 609 |
| **2DKR + Panel Scroll Store** (round 16) | **223 (1.9× vs plane)** | **410 (1.5×)** |

- **Display's figure on its own basis** (3840 × 2400, compositor not counted, store reads at 0.5 pJ/bit): 747 → 483 mW, **1.55×** for the display path. This table uses 3840 × 2160 and counts the compositor, whose plane reads also go away, so SDR comes out at 1.9×. Both say the same thing.
- **The 6.4× in §2 covers the link and compositor only.** On the whole path the store gains 1.5–1.9×. Scrolling is bound by panel drive.
- **Against Druid composing, whole path, SDR:** 2DKR composing is 3.4× lower and 2DKR + store is 6.5× lower.
- **The remaining lever is the refresh rate.** Drive is paid per frame, so a screen scrolled at 120 Hz costs 27 mJ against 223 mJ at 1,000 Hz. K8 lets HWTD pick the rate as cadence telemetry: the full rate while the eye tracks a slow scroll, fewer frames during a fast fling.
- **Desktop day on this basis** (round-17-calc.py, updated): the panel side is 0.055 Wh at 4K and 1.04 Wh at 16K on the electrical link. **System ratios vs Druid: 4.8× at 4K and 4.7× at 16K.** Compositor only: 9.5× and 9.2×.

## 6. Open

- **X9 for the Display tile and the panel maker:** the TCON Panel Scroll Store, the iDP Scroll Region command and override blocks.
