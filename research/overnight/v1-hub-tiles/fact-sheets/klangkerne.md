# Klangkerne + SoRT: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/Klangkerne/`, `Intel/Eventide/Technology/Sonoral/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `klangkerne`, `tile-catalog.js` → `sort`. Dossier: [12-Klangkerne-SoRT](../dossiers/12-Klangkerne-SoRT.md).

## Specs on `Tile/Klangkerne` (verbatim)

**Eyebrow / headline** (Tile/Klangkerne): "Audio Engine · Intel × Bang & Olufsen · Intel 14A-E + 04A" — "Intel Technology · Sonoral™"

| Field | V1 value (verbatim) |
|---|---|
| Base die · Intel 14A-E | 18 mm² |
| SoRT die · Intel 04A | 7.2 mm² |
| Stack height · Foveros 2.0 | +38 µm |
| Peak combined power | 412 mW |
| Raw mode | 31 mW |
| Idle leakage | 1.8 mW |
| Total tile power | 412 mW |
| Azimuth | 45 ° |
| ITD · Woodworth | 312 µs |
| ILD @ 2 kHz | 6.4 dB |

| Tier | Devices | Profile depth | Added latency |
|---|---|---|---|
| First-party full | Sony / B&O / OPPO / Asus signed profiles | Full 1,024-tap FIR inversion + phase correction + individualized HRTF slot | 1.9 ms |
| First-party legacy | Older NewGen-partner devices | Magnitude-only 256-tap correction | 1.1 ms |
| Third-party known | USB/BT-identified, community-measured | Harman target curve fit | 0.8 ms |
| Unknown | Generic fallback | Diffuse-field EQ only | 0.6 ms |

| Base die | 18 mm² · Intel 14A-E 2.1B transistors |
|---|---|
| SoRT die | 7.2 mm² · Intel 04A |
| Bond | Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm pitch |
| Stack height increase | +38 µm |
| Power domains | 4 — mixer/DSP · TE+DU · BDU+IRA · Hallraum |
| Peak combined power | 412 mW |
| Raw-mode power | 31 mW |
| Idle leakage | 1.8 mW |

## Specs on `Technology/Sonoral` (verbatim)

**Eyebrow / headline** (Technology/Sonoral): "Intel Technology · Acoustic Compute" — "Sonoral™"

| Field | V1 value (verbatim) |
|---|---|

| Block | Function | Key metric |
|---|---|---|
| Traversal Engine TE | BVH walk, ray-box / ray-tri intersect, 8-octave-band payload per ray, high-precision path length (the delay tap is the geometry) | 96M ray-steps/s @ 210 mW peak |
| Diffraction Unit DU | UTD edge-diffraction coefficients per band; edges flagged at bake, evaluated only where flagged | 2.4M edge evaluations/s |
| Binaural Divergence Unit BDU | Woodworth ITD, frequency-dependent ILD head shadow, creeping-wave LF shelf; forks direct + first-order early reflections only; head radius is a runtime parameter | 512 paths/frame forked · 1.08× ray overhead |
| IR Assembler IRA | Delay-tap + per-band gain collection; temporal accumulation with exponential decay; dirty-flag flush on TLAS refit | 8-frame history · 2,048-tap staging buffer |
| Material LUT LUT | Local SRAM — the only non-centralized data in the design | 64 × 8 bands × 16-bit = 8 KB · 1-cycle |

| Tier | Clusters | Ray budget / audio block | Max concurrent sources |
|---|---|---|---|
| Core 500 | ×1 | 6,144 ray-paths | 64 |
| Laptop-class | ×2 | 12,288 ray-paths | 128 |
| Xeon 500 | ×4 | 24,576 ray-paths | 256 |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| INTEL × BANG & OLUFSEN | Architecture | Vertically integrated — no external codec |
| INTEL × BANG & OLUFSEN | Process | Intel 14A-E |
| INTEL × BANG & OLUFSEN | Spatial Audio | Dolby Atmos · DTS:X · B&O Beosonic |
| INTEL × BANG & OLUFSEN | Driver Stack | Intel × B&O Sound API (native OS) |
| INTEL × BANG & OLUFSEN | Compat. Headers | WinAPI · DirectSound (Windows mode) |
| INTEL × BANG & OLUFSEN | Key Design Goals | Latency · Efficiency · Sound Excellence |

## Catalog entry `klangkerne` (verbatim)

- **Name:** Klangkerne · **Codename:** Audio DSP Base Die · **Category:** Audio
- **Node:** Intel 14A-E
- **Tagline:** "The base of Eventide's audio stack — DSP first, ray tracing bonded on top."
- **Short:** "An 18mm² audio DSP base die carrying the mixer/DSP grid, the Tiefton resonator bank and the Hallraum output stage, co-engineered with Bang & Olufsen's acoustic engineering group in Copenhagen."
- "Klangkerne owns the full classical audio pipeline: mixing, the Tiefton resonator bank (physical-modeling resonance synthesis), and the Hallraum output stage (final transducer-matched rendering)."
- "SoRT — a separate sound-ray-tracing die — is hybrid-bonded directly on top of Klangkerne via Foveros 2.0; the two are physically stacked but function as independent tiles with independent specs."
- "The hybrid-bond handoff from SoRT's parametric impulse response to Klangkerne's convolution engine costs just 0.02ms — Foveros 2.0 makes the two dies, for scheduling purposes, one."
- "Klangkerne also hosts the codec bridge and transducer inversion stage, applying measured-transfer-function DSP to whichever acoustic field it receives — from SoRT, from software, or from a static preset."

## Catalog entry `sort` (verbatim)

- **Name:** SoRT · **Codename:** Sound Ray Tracing Die · **Category:** Audio · Ray Tracing
- **Node:** Intel 04A
- **Tagline:** "Real acoustic ray tracing, hybrid-bonded onto Klangkerne, for 0.0% frame cost."
- **Short:** "A 7.2mm² dedicated sound-ray-tracing die, stacked on Klangkerne via a 0.4µm-pitch Foveros 2.0 hybrid bond — the world's first shipping consumer sound-ray-tracing silicon."
- "SoRT carries the Traversal Engine, Diffraction Unit, Binaural Divergence Unit and IR Assembler — a fixed-function pipeline computing real acoustic reflection, diffraction and occlusion, not a shader approximation."
- "Every acoustic block is computed at a hard 2.67ms real-time deadline (the Sonoral™ runtime's scheduling contract) for roughly 118mW typical — versus 1.8W+ for a CPU-software approximation of the same field."
- "Because SoRT never touches the GPU's render path, its ray tracing costs 0.0% GPU frame time — unlike time-slicing audio rays on the GPU's own RTU units, which steals ray-tracing hardware from frame rendering at exactly the wrong moments."
- "Adds only 38 microns of package height over Klangkerne's base die, bonded at 0.4µm pitch — for scheduling purposes, Foveros 2.0 makes the two dies effectively one."
- "Programmed by the Sonoral™ runtime and marketed under the AcoustX™ platform brand alongside Klangkerne."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Klangkerne typical"**.
- NUMBERS-TABLE row **"Motion-to-ear"**.
- NUMBERS-TABLE row **"Klangkerne area"**.
- NUMBERS-TABLE row **"Kache latency"**.
- dossier 19 (Sonoral/AcoustX); CATALOG-AUDIT (SoRT "marketed under AcoustX™")
