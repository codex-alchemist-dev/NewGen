# IPU round 9: global shutter under 5 ms, 18-stop sensor figures, call hours on the hub ledger (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03Z): every unapproved proposal in this file is rejected.** Francis's own decisions still stand (the IPU's move from 14A-E to 06E, Dec 15). No new rounds. See `V1-AUDIT.md` for the verbatim V1 audit and the list of places this work missed or contradicted V1.

Status: PROPOSED. Dec 18 2026. Docs only, product voice, no page plans, no V1 change. `round9_calc.py` (same folder) prints every number here. Tags: `[S]` sourced, `[D]` derived from sourced figures, `[A]` estimate made here.

## 1. Which sensor the XR 3.39 ms assumes

XR 3.39 ms (REPORT §4) assumes a **stacked rolling-shutter 9 MP sensor per eye**:
- 3,000 rows read in 8.33 ms (2.78 µs per row);
- 64-row bands;
- a 120 Hz panel whose scan is phase-locked to the sensor, so each row waits the same time.

The 1.3 ms camera-to-display figure assumes the same sensor class at 24 MP (256-row stripes, 2.08 µs per row).

## 2. A global-shutter path that still makes ≤ 5 ms

**Why the plain global shutter misses.** A global shutter ends every row's exposure at once. A column-ADC global shutter then reads rows out one by one over the frame time, and a 120 Hz panel scans them over another 8.33 ms. That gives the 6.0 / 10.5 ms in REPORT §4.

**The route.** It needs three changes, none of which touches V1:

1. **Pixel-parallel ADC sensor `[S]`.** It has one ADC per pixel (or per pixel pair) on a stacked logic die, so every pixel converts at the same moment. Shipping precedent: Sony's two-wafer stacked **25.2 MP** global-shutter sensor:
   - 5.94 µm pitch;
   - pixel-parallel 14-bit single-slope ADCs;
   - 3 µm Cu–Cu hybrid bonds (50.4 million);
   - **120 fps**;
   - 2.66 e⁻ rms random noise;
   - 75.5 dB dynamic range;
   - 1,545 mW.
   
   Sources: ISSCC 2025, JSSC 2025, and IISW 2025 paper P12 (Sakakibara). Sony's 2018 ISSCC part had 1.46 MP and 1.46 million ADCs.
2. **Stripe streaming from the logic die.** The converted frame sits in the logic die's counters. It streams out in 256-row stripes at the camera link rate (200 Gb/s, 16 bit/px), so a 24 MP frame takes 1.92 ms and a 9 MP frame takes 0.72 ms. **The IPU starts on the first stripe** and does not wait for the frame.
3. **A panel that scans the whole frame in ≤ 0.83 ms.** Display's Quick Scan at 1,200 Hz does this. A 120 Hz scan would put back the 8.33 ms skew.

**Conversion time is the open figure.** The paper gives none. It says only that conversion time grows with the +12 dB analog gain. 120 fps bounds conversion plus readout at 8.33 ms. Below, 1.0 ms is used `[A]`, and 0.5 ms and 2.0 ms show how sensitive the result is.

**4K120 camera-to-display, 24 MP global shutter, last row (the worst row):**

| Stage | ms |
|---|---|
| Pixel-parallel conversion `[A]` | 1.00 |
| Whole frame streamed, 384 Mb at 200 Gb/s (the IPU is already working on earlier stripes) | 1.92 |
| ISP, last stripe, two lanes | 0.32 |
| Display tunnel (V1 "<100 μs") + band and panel | 0.21 |
| Quick Scan wait: phase-locked / average / worst | 0 / 0.42 / 0.83 |
| **Total** | **3.45 / 3.87 / 4.28** |
| + half of a 1/1,000 s exposure | **3.95 / 4.37 / 4.78** |

Sensitivity: with 0.5 ms conversion the totals are 2.95 / 3.37 / 3.78 ms (corrected in the per-tile V2 pass; `v2/ipu_v2_calc.py`). With 2.0 ms conversion the worst case reaches 5.78 ms, so **conversion must stay ≤ ~1.2 ms for a sub-5 ms worst case**.

**XR, 9 MP per eye, global shutter, 4 ms indoor exposure:**

| Stage | ms |
|---|---|
| Half the exposure | 2.00 |
| Conversion `[A]` | 1.00 |
| Frame streamed, 144 Mb | 0.72 |
| ISP, last stripe, 4 lanes | 0.16 |
| Tunnel + panel | 0.20 |
| Fast-scan wait: phase-locked / average / worst | 0 / 0.42 / 0.83 |
| **Total** | **4.08 / 4.50 / 4.91** |

With a 2 ms bright-room exposure the totals are 3.08 / 3.50 / 3.91 ms. The 300-row warp look-ahead drops out, because the whole frame has arrived by the time the last row is warped.

**What the global shutter costs:**
- **Dynamic range.** 75.5 dB at 2.66 e⁻ implies about 15,800 e⁻ full well `[D]`, which is **12.5 stops per frame against 14**.
- **Sensor power.** 1,545 mW at 25 MP and 120 fps, which is a camera-module line, not a chip line. Calls are unaffected because they use the 2 MP OV02C.
- **Latency.** The rolling-shutter path stays faster: 1.3 ms against 3.95 ms at 4K120, and 3.39 ms against 4.08 ms in XR, both phase-locked.

What it gives back: no rolling skew on fast pans or head turns, and no warp look-ahead.

**Default (proposed):** the stacked rolling shutter stays the reference sensor for every latency figure. The pixel-parallel global shutter is a supported option that also clears 5 ms, provided that:
- conversion stays ≤ ~1.2 ms;
- the panel scans the whole frame in ≤ 0.83 ms;
- the IPU starts on the first stripe.

A second wavelength on the camera link (400 Gb/s) would halve the stream line (1.92 → 0.96 ms at 24 MP) if more margin is wanted. That is a module choice, not a node question.

## 3. The 18 stops: full well and read noise

| Sensor | Full well | Read noise | Per frame | Source |
|---|---|---|---|---|
| IPU reference stacked rolling shutter | **≥ 19,700 e⁻** | **1.2 e⁻ rms** | **14 stops** (V1 "14-stop dynamic range") | Read noise from the Sony 50.1 MP stacked sensor, 1.18 e⁻ rms at 0 dB (ISSCC 2021) `[S]`. Full well = 2¹⁴ × 1.2 `[D]`. |
| Same, merged from 3 brackets at 2 EV (0 / −2 / −4 EV) | 19,700 × 16 equivalent | 1.2 e⁻ | **18.0 stops, 108.4 dB** | `[D]` |
| Sony IMX490, single shot, split pixel | 120,000 e⁻ (combined sub-pixels) | 0.54 e⁻ | 17.8 stops by ratio; LUCID lists 123.6 dB from its scaled 24-bit channels | LUCID EMVA 1288 table `[S]` |
| Sony 25.2 MP global shutter | ≈ 15,800 e⁻ | 2.66 e⁻ rms | 12.5 stops (75.5 dB) | ISSCC/JSSC 2025 `[S]`; full well `[D]` |

Checks:
- **Is a 19,700 e⁻ full well plausible?** Yes. The a1-class 4.16 µm pixel reaches 14.5 EV print-normalised (DxOMark, base ISO). A 24 MP pixel is larger (about 5.9 µm), so it holds more charge.
- **Merge seams.** Switching to the shorter bracket at a quarter of its full well leaves SNR 70 (36.9 dB) at the seam, well above visible banding.
- **Global shutter.** With the same three brackets it reaches 16.5 stops. **18 stops needs a fourth bracket** (18.5 stops) or a dual-gain pixel.
- **Single shot.** IMX490 shows that a split pixel gets about 18 stops in a single shot with no bracket motion. REPORT §4 keeps it as the alternative merge input.

## 4. The call hours, tied to the hub ledger

The families ledger, round 4h ([ACTIVE-LEDGER.md](../../families/ACTIVE-LEDGER.md) §2c), now itemises the whole laptop. Its call row reads **88 h on 16"/70 Wh (800 mW draw)** and **142 h on 14"/99 Wh (695 mW)**. It also gives 101 h on 14"/70 Wh and 124 h on 16"/99 Wh.

**The media lines are identical in both ledgers:**
- call path 19.8 mW;
- MFX 1080p30 decode 11.6 mW;
- OV02C camera module 82 mW.

Media's 85 h (16"/70 Wh) and 120 h (16"/99 Wh) came from the round 4e chip total of 151 mW. The hub's round 4h rebase brings the chip to 131 mW without touching a media line:
- deep idle round 3h;
- Killer wake 60 µJ;
- Klangkerne Trickle 1.25 mW.

**From now on the media reports quote the hub's figures:** 88 h (16"/70 Wh) and 142 h (14"/99 Wh). In the 16"/70 Wh call, the media share of the battery draw is 82 + 19.8 + 11.6 ≈ 113 mW, or 14%. The panel takes 59%.

## Sources
- Sony 25.2 MP pixel-parallel GS: [All About Circuits, ISSCC 2025](https://www.allaboutcircuits.com/news/isscc-2025-sony-pushes-global-shutter-commercial-cameras-new-image-sensor/); [Image Sensors World, JSSC](https://image-sensors-world.blogspot.com/2026/01/sonys-global-shutter-image-sensor-in.html); [IISW 2025 P12, Sakakibara](https://imagesensors.org/Past%20Workshops/2025%20Workshop/2025%20Papers/P12_Sakakibara.pdf)
- Sony 2018 pixel-parallel ADC GS (1.46 MP): [press text](https://www.sonyalpharumors.com/press-text-sony-develops-back-illuminated-cmos-image-sensor-global-shutter/)
- Sony 50.1 MP stacked sensor, 1.18 e⁻ rms, 250 fps readout: [ISSCC 2021 paper](https://ymcinema.com/wp-content/uploads/2021/03/Sony-Alpha-1-sensor-ISSCC-2021-presentation.pdf)
- a1 14.5 EV, a9 III 13 EV: [DxOMark a1](https://www.dxomark.com/sony-a1-sensor-review-speed-and-quality-in-one/), [DxOMark a9 III](https://www.dxomark.com/sony-a9-iii-sensor-test/)
- IMX490 EMVA 1288: [LUCID tech brief](https://thinklucid.com/tech-briefs/sony-imx490-hdr-sensor-and-flicker-mitigation/)
