# SoRT V1 framing (verbatim)

Read from `origin/main` on Dec 17 2026. SoRT has no page of its own in V1. It lives on three pages plus the catalog, glossary and SKU generator. Quotes are copied as written, including V1's spelling "Foveros 2.0" for the copper bond (renamed plain copper Foveros by Francis on Dec 16, FOveros-2 DECISIONS N3).

## Identity and taglines

- Klangkerne hero: "Ray traced. In silicon." (`Intel/Eventide/Tile/Klangkerne/index.html`)
- Klangkerne lede: "The world's first fully vertically integrated audio stack on a consumer APU — now carrying SoRT, a dedicated sound-ray-tracing die, stacked directly on top."
- Catalog tagline: "Real acoustic ray tracing, hybrid-bonded onto Klangkerne, for 0.0% frame cost." (`Intel/Eventide/assets/tile-catalog.js`)
- Catalog short: "A 7.2mm² dedicated sound-ray-tracing die, stacked on Klangkerne via a 0.4µm-pitch Foveros 2.0 hybrid bond — the world's first shipping consumer sound-ray-tracing silicon."
- SKU intro: "SoRT (Sound Ray Tracing) is a dedicated 7.2mm² die hybrid-bonded onto Klangkerne via Foveros 2.0 — the world's first shipping consumer sound-ray-tracing silicon, computing real acoustic reflection and diffraction fields in hardware." (`scripts/generate-eventide-skus.js`)
- Glossary: "Sound Ray Tracing — a dedicated die stacked on the Klangkerne audio tile via Foveros 2.0, computing hardware-accelerated acoustic reflection and diffraction."
- Hub (Technology card): "Intel's implementation of AcoustX: SoRT acoustic ray-tracing silicon stacked on the Klangkerne tile. Hardware BVH traversal, UTD diffraction and binaural rendering at 0.0% frame cost — 118mW for what costs a CPU 1.8W." (`Intel/Eventide/index.html`)
- Sonoral badges: "SoRT · Sound Ray Tracing", "AcoustX Conformant", "Intel 04A · 7.2 mm²", "Foveros 2.0 on Klangkerne", "Core 500 · Laptop · Xeon 500".
- Sonoral relationship line: "AcoustX is the open specification, Sonoral is the vendor implementation. DXR is the spec; RTX is the machine. Same architecture of trust, applied to sound."

## Section headlines (exact words)

- Sonoral: "Five blocks. One deadline." / "Seven resolvers. Zero shaders." / "One cache. One exception." / "The full table, on the record." / "What it can't do. Written down."
- Klangkerne: "One tile. Two dies. Four power domains." / "Four ways to trace a room. One draws 118 milliwatts." / "Zero watts. By absence." / "6.5 milliseconds, accounted for." / "Rays above. Waves below." (Tiefton) / "2.1 million triangles in. 8,400 out."
- AcoustX: "Two headers. One contract." / "Recompile first. Believe later."

## Architecture lines

- "Each SoRT cluster is a short, deep pipeline of fixed-function blocks built around a single scheduling truth: an impulse-response update is due every 2.67 ms, and it is never allowed to be late. No shader cores, no occupancy games — every block exists because a closed-form acoustic quantity wanted silicon."
- "SoRT walks the same BVH the GPU uses for light, carries an 8-octave-band payload per ray, and hands a parametric impulse response across the hybrid bond into Klangkerne's FDN and convolution engines."
- Blocks (Sonoral table): Traversal Engine "96M ray-steps/s @ 210 mW peak"; Diffraction Unit "2.4M edge evaluations/s"; Binaural Divergence Unit "512 paths/frame forked · 1.08× ray overhead", "forks direct + first-order early reflections only; head radius is a runtime parameter"; IR Assembler "8-frame history · 2,048-tap staging buffer", "temporal accumulation with exponential decay; dirty-flag flush on TLAS refit"; Material LUT "64 × 8 bands × 16-bit = 8 KB · 1-cycle".
- Seven fixed resolvers: Distance Attenuation (1/r + ISO 9613 in ROM), Doppler, Material Coefficient Fetch, UTD Edge Diffraction, Woodworth ITD / Head-Shadow ILD, Source Directivity (SH cardioid family), Ambisonic / HOA Encode.
- Tiers: Core 500 ×1 cluster, 6,144 ray-paths, 64 sources; Laptop-class ×2, 12,288, 128; Xeon 500 ×4, 24,576, 256.
- "Scaling is feature-uniform and quantity-scaled: a handheld gets the same UTD diffraction and the same binaural math as a Xeon workstation — just fewer rays. A title tuned against one tier behaves identically on every other. That determinism is the point."
- Memory: "SoRT owns almost no memory. The acoustic BLAS lives in shared bLLC (Kache Kore) beside the graphics BVH it was decimated from; HRTF sets, transducer profiles and IR history ride the central memory controller and ZAM bandwidth. The design duplicates nothing — except one 8 KB table, on purpose." bLLC round-trip from SoRT 9 ns; LUT 0.4 ns.
- Scheduling domain: "SoRT never arbitrates: its scheduling domain is the audio block, alone, always. That is why its frame impact is exactly 0.0% and why its latency has no long tail."
- Counterargument kept on record: idle Druid RTU4 on dual-GPU systems "works. It ships nowhere." (determinism across tiers; iGPU clock ramps not tuned for a 2.67 ms heartbeat).
- Power by absence: "A title that never links AcoustX never addresses the Traversal Engine. Its power domain never ungates — not switched off, simply never woken. There is no mode." AcoustX: "Absence of a caller is the power switch."

## Stack and power (Klangkerne page)

- "18 mm² Base die · Intel 14A-E"; "7.2 mm² SoRT die · Intel 04A"; "+38 µm Stack height"; "Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm pitch".
- "412 mW Peak combined power"; "31 mW Raw mode"; "1.8 mW Idle leakage".
- Four power domains: "mixer/DSP · TE+DU · BDU+IRA · Hallraum".
- Latency: "6.5 ms full-RT · 2.9 ms raw" motion-to-ear; hybrid-bond handoff "0.02 ms".

## Benchmark (Sonoral, 64 sources × 32 rays × 3 bounces, 48 kHz / 128-sample blocks)

| | CPU software | GPU compute | GPU RTU-shared | SoRT |
|---|---|---|---|---|
| Power | 1,840 mW | 1,120 mW | 640 mW | 118 mW |
| Motion-to-ear | 62 ms | 41 ms | 18 ms | 6.4 ms |
| Frame impact | −4.1% | −7.8% | −11.2% | 0.0% |
| Diffraction | none / faked | none | none | full UTD |
| Max sources | 24 | 48 | 96 | 64 / 128 / 256 |

## Design debts V1 states itself (Sonoral)

1. "Geometric acoustics fails below ~200 Hz" (answered by Tiefton on Klangkerne, crossover 180 Hz).
2. "The acoustic BLAS is a bake-time cost" — "Fully dynamic geometry (destruction beyond TLAS refit granularity) inherits stale acoustic proxies until the next bake."
3. "The HRTF individualization ceiling" (Hallraum's individualized slot is the mitigation).

## AcoustX (API) lines that bind SoRT

- listener.h (listener-out) vs compat.h (source-out). Listener-only features: UTD, BDU, codec bridge, occlusion query callbacks, parametric reverb-zone hints.
- "Identical audible output to the software path at 94% lower power"; native "+9% power over compat".
