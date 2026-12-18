# Camera-to-display latency (IPU, BionzXR, MFX, Display) · round 3 · PROPOSED

> **REJECTED (Francis, Dec 18 2026, 11:03Z): every unapproved proposal in this file is rejected.** Francis's own decisions still stand (the IPU's move from 14A-E to 06E, Dec 15). No new rounds. See `V1-AUDIT.md` for the verbatim V1 audit and the list of places this work missed or contradicted V1.

Status: PROPOSED. Cross-tile budget. Uses V1 figures and earlier PROPOSED items; each line says which.

## Anchor

- Measured glass-to-glass latency on a TI AM62A camera system: **60 ms** ("The displayed stopwatch lagged the actual stopwatch by 60 ms"; 57 ms estimated without the deep-learning block). TI SPRADC4, June 2023.

## V1 figures used

- IPU: "<85 ms (24 MP)", "Sub-40 ms video pipeline latency".
- VRV2: "Encode latency: <6ms @ 1080p120" (BionzXR).
- Display tunnels: "Any display refresh cycle gets guaranteed latency <100 μs" (Tile/IO).

## Case 1: live tethered preview, 4K60 capture, 60 Hz panel

| Stage | Time | Basis |
|---|---|---|
| Sensor readout (camera side) | 16.7 ms | One frame at 60 fps (rolling readout) |
| Fibre-dock transport, 24 MP at 16 bits | 1.9 ms | 384 Mb ÷ 200 Gb/s (IP-8) |
| IPU preview lane, 1/4 scale (6 MP) | 10.0 ms | 6 MP ÷ 0.6 Gpx/s (IP-1, IP-4) |
| Display tunnel | 0.1 ms | V1 IO, < 100 µs |
| Panel scanout, average | 8.3 ms | Half a frame at 60 Hz |
| **Total** | **37 ms** | Fits IP-4 (≤ 40 ms) and V1 "Sub-40 ms" |

## Case 2: 4K120 capture, 120 Hz panel, preview on two lanes

| Stage | Time | Basis |
|---|---|---|
| Sensor readout | 8.3 ms | One frame at 120 fps |
| Fibre-dock transport | 1.9 ms | As case 1 |
| IPU preview lane, two lanes | 5.0 ms | 6 MP ÷ 1.2 Gpx/s |
| Display tunnel | 0.1 ms | V1 IO |
| Panel scanout, average | 4.2 ms | Half a frame at 120 Hz |
| **Total** | **19.5 ms** | About 3× below the 60 ms anchor |

## Case 3: encoded monitoring (camera → BionzXR encode → MFX decode → display), 120 fps

| Stage | Time | Basis |
|---|---|---|
| Case 2 chain | 19.5 ms | Above |
| VRV2 encode | 2 ms (BX-2) / 6 ms (V1) | BX-2 is PROPOSED; V1 is < 6 ms |
| MFX decode | 8.3 ms | ≤ one frame at 120 fps (MX-7) |
| Network | not included | Depends on the link |
| **Total** | **29.8 ms (BX-2) / 33.8 ms (V1 VRV2)** | Network excluded |

## Notes

- The sensor readout line is camera-side and usually the largest. A faster-readout sensor cuts it directly.
- Scanout uses the half-frame average; a top-of-frame pixel sees close to zero and a bottom-of-frame pixel a full frame.
- The scene AI (LPNPU) is off the critical path in all three cases: it sets ISP parameters for the following frames.

## Source

- TI SPRADC4 (AM62A): https://ti.com/document-viewer/lit/html/SPRADC4/GUID-1E737811-E017-4FE8-AB3E-03E4B50C9B67

## Round 4: row streaming into the ISP and Quick Scan on the display (PROPOSED)

The largest line in rounds 1–3 was the whole-frame sensor readout (8.3 ms at 120 fps). Round 4 removes it from the per-row path: sensor rows stream into the IPU stripe by stripe, and the display shows each stripe as soon as the scan reaches it (Quick Scan, XS3, riding D15 Event Scan; see `docs/v2/intel/eventide/new-pages/PITCHES.md`). The frame readout then only sets the frame cadence.

### Inputs

| Item | Figure | Basis |
|---|---|---|
| Sensor | 24 MP, 6,000 × 4,000 (3:2), 120 fps | Sony α9 III stacked global-shutter sensor reaches 120 fps stills (dpreview review); readout therefore fits inside 8.33 ms. No faster readout figure was found. |
| Row time | 8.33 ms ÷ 4,000 rows = 2.08 µs | Derived |
| Stripe | 256 rows = 0.53 ms of readout | IP-5 stripe size |
| Transport per stripe | 6,000 × 256 × 16 bit = 24.6 Mb ÷ 200 Gb/s = 0.12 ms | IP-8 lane |
| ISP front end (stage 1, full rate) | 2.88 Gpx/s raw in; 2×2 bin for preview | 24 MP × 120 fps; 20 pJ/px → 58 mW |
| ISP preview, two lanes | Binned stripe 384 kpx ÷ 1.2 Gpx/s = 0.32 ms | IP-1, IP-4 |
| Lens warp look-ahead | 2% distortion on 4,000 rows = 80 rows = 0.17 ms | Assumption: 2% |
| Display tunnel | 0.1 ms | V1 IO, "<100 μs" |
| Quick Scan wait at 1,200 Hz | Average 0.42 ms, worst 0.83 ms; band 5.6–6.5 µs | PITCHES.md XS3 / D15 |
| Panel response | 0.1 ms | Druid round 5 value (assumed there) |

### Result: 4K120 camera-to-display, per row

| Case | Average | Worst | Notes |
|---|---|---|---|
| **Rolling stacked readout, row streaming, Quick Scan 1,200 Hz panel** | **1.8 ms** | **2.2 ms** | Sum: 0.53 + 0.12 + 0.32 + 0.17 + 0.1 + 0.42 + 0.006 + 0.1 |
| Same, 120 Hz panel phase-locked to the sensor readout | 1.3 ms | 1.3 ms | Beam follows the sensor at a fixed offset; needs lock between camera and display |
| Same, 120 Hz panel, not phase-locked | 5.6 ms | 9.8 ms | Scan wait averages half of 8.33 ms |
| Global-shutter readout, row streaming, Quick Scan | 6.0 ms | 10.5 ms | All rows expose together; a row waits for its turn in the 8.33 ms readout (average 4.2 ms) |

Add half the exposure time to every case (0.5 ms at 1/1,000 s).

- Against round 3 case 2 (19.5 ms) and the 60 ms TI AM62A anchor, the rolling-readout Quick Scan case is about **11× and 33× lower**.
- Rolling readout beats global shutter for per-row latency, because each row's exposure is staggered with its readout. Global shutter keeps the no-skew image. A faster global readout would close the gap; no figure for one was found.

### What row streaming leaves out of the preview path

- Multi-frame HDR (stage 3) needs every exposure for a row. In the preview path it is off, or uses row-interleaved exposures with a sub-frame delay.
- Global statistics (white balance, tone curve) come from the previous frame. One frame late, which the scene AI already is.
- The full-quality path keeps whole-frame processing and V1's "<85 ms (24 MP)".

### Open items

1. A sourced stacked-sensor readout time below 8.33 ms (it would cut the global-shutter case).
2. The 2% lens distortion and the 0.1 ms panel response are assumptions.
3. Phase lock between camera and display is needed for the 1.3 ms case; not designed here.
