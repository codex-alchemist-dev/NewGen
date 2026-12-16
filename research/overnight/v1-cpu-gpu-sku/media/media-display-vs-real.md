# Media, camera and display per SKU vs real 2026 parts

This is research only, not V2. It builds on `media/media-ipu.md` (the ladders and MD-1..4) and `gpu/06-display-io.md` (DI-1..5) and doesn't repeat them. Real specs were web-checked on Dec 16 2026 (R38).

## V1 per family (generator output, all 107)

| Family | IPU max camera input | BionzXR cores | Max encode (printed) | Displays / iDP max |
|---|---|---|---|---|
| Atom 500 | 48–128 MP | 0 (MFX only) | — (none printed) | 2 / 5,120×2,880 @ 240 |
| Atom Ultra 500 | 64–160 MP | 1 | 8K120 ProRes; 8K240 AV1; 4K480 AV2 | 2 / 5K @ 240 |
| Core 500 | none (no IPU) | 0 | — | 2 / 5K @ 240 |
| Core i500 | 32–64 MP | 0 | — | 2 / 5K @ 240 |
| Core Ultra 500 | 64–160 MP | 2–4 | same as Atom Ultra | 2 / 5K @ 240; HX: 4 / 7,680×4,320 @ 480 |
| Core Xeon 500 | 201 MP | 8 | same as Atom Ultra | 4 / 8K @ 480; 4-tile: 6 / 15,360×9,600 @ 1,200 |

## Real 2026 references (R38)

| Part | Camera / video | Encode engines | Displays |
|---|---|---|---|
| Snapdragon 8 Elite Gen 5 (2025) | Triple 20-bit ISPs; first mobile APV recording | — | — |
| Snapdragon 8 Elite Extreme Gen 6 (Sep 2026) | ISP "320-megapixel image capture"; 108 MP single at zero shutter lag; **8Kp60 video, "a first for smartphones"**; 4Kp240 | — | — |
| Apple M5 Max (Mar 2026) | — | 2 video encode, 1 decode, 2 ProRes, 1 AV1 decode | 4 × 6K60 (or 4K165) + 1 × 5K60 |
| Apple M5 Ultra (Aug 2026) | — | 4 encode, 2 decode, 4 ProRes, 1 AV1 decode; "33 streams of 8K ProRes 422 at 30 fps" (playback) | 8 × 6K60; with 4 displays 8K60 / 5K120 / 4K240 |
| RTX 5090 | — | 3 × 9th-gen NVENC, 2 × 6th-gen NVDEC, AV1 encode/decode | 4K @ 480 Hz, 8K @ 165 Hz with DSC |

## Findings

- **MV-1 (L): the printed max encode is the same whatever the BionzXR core count.** "8K120 ProRes; 8K240 AV1; 4K480 AV2" is printed identically on Atom Ultra (1 core), Core Ultra (2–4) and Xeon (8). Real Apple scales engines with the chip (M5 Max 2 encode + 2 ProRes, M5 Ultra 4 + 4).
  - *Reading (Backed with a reading):* the line is the per-stream ceiling of one BionzXR core, and more cores add streams rather than resolution. V1 doesn't print a stream count, so the core ladder has no visible payoff on the SKU sheet. That's an Extend: print "N × 8K120 ProRes streams" scaled by cores.
- **MV-2 (Strength): phone video beats the 2026 real field on paper.** V1 phones (Atom Ultra, 1 BionzXR core) print 8K120 ProRes and 8K240 AV1. The first real phone 8Kp60 arrived in Sep 2026 (Snapdragon 8 Elite Extreme Gen 6), so V1 is 2–4× the frame rate at 8K in its 2028 slot. **Backed** as a lead, with the frame-rate step stated.
- **MV-3 (L): V1's camera ceiling is below a real 2026 phone ISP.** The highest IPU input is 160 MP on phones and Core Ultra, and 201 MP on Xeon. Snapdragon 8 Elite Extreme Gen 6 advertises 320 MP image capture.
  - *Reading:* V1's figure may be a native-sensor ingest number ("native USB-C / Thunderbolt sensor ingestion") rather than ISP capture, while 200 MP sensors already ship in phones. Either way the headline is below the 2026 real one. Extend: 320 MP+ on P9/U9/X9.
- **MV-4 (pointer, real comparison for DI-1).** Every non-Elementalist SKU is capped at 2 displays at 5K @ 240 Hz. That includes the Core i500 HX/HK laptops and the Druid-only Core Ultra U/H/V. Real 2026: M5 Max drives 5, and RTX 5090 drives 4K @ 480 Hz. DI-1 already logs the cause: the generator ties the display ladder to Elementalist tiles, while V1 puts display on its own tile ("any GPU handles any display").
- **MV-5 (data).** 8K @ 480 Hz (U HX, X) and 15,360×9,600 @ 1,200 Hz (X 4-tile) are far above RTX 5090's 8K @ 165 Hz with DSC. DI-2 already covers the link arithmetic (VRV compression is required).

## Extend openings

- **E-MV-a.** Print a stream count scaled by BionzXR cores (e.g. Xeon 8 cores = 8 × 8K120 ProRes), so the core ladder shows a payoff (MV-1).
- **E-MV-b.** "8K120 on a phone, two years after the first 8K60 phone" (MV-2).
- **E-MV-c.** Raise the IPU ceiling to ≥320 MP on the flagships (MV-3).
