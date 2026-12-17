# Camera-to-display latency (IPU, BionzXR, MFX, Display) · round 3 · PROPOSED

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
