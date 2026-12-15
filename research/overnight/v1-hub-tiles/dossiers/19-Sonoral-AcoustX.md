# Dossier 19 — Sonoral™ (Intel's SoRT implementation) + AcoustX (open API)

Source: `main` @ e240fba. `Technology_Sonoral.txt`, `Technology_AcoustX.txt`, hub feature cards (`HUB.txt:369-372`), Klangkerne dossier 12.

## 1. What they are
- **AcoustX v1.2**: open, royalty-free acoustic ray-tracing specification (`acx.dll` / `libacx.so`; headers `acoustx/listener.h` native listener-out, `acoustx/compat.h` Steam-Audio-era source-out shim). "AcoustX Working Group".
- **Sonoral™**: Intel's first conformant implementation — SoRT silicon + firmware + driver; 1–4 SoRT clusters by tier.
Analogy V1 uses for both: "DXR is the spec; RTX is the machine."

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Sonoral eyebrow | "Intel Technology · Acoustic Compute" |
| Sonoral lede | "Sonoral is Intel's implementation of AcoustX — the silicon, firmware and driver stack behind hardware acoustic ray tracing on Eventide. The relationship is exactly the one you already know: AcoustX is the open specification, Sonoral is the vendor implementation. DXR is the spec; RTX is the machine. Same architecture of trust, applied to sound." |
| Sonoral badges | "SoRT · Sound Ray Tracing" · "AcoustX Conformant" · "Intel 04A · 7.2 mm²" · "Foveros 2.0 on Klangkerne" · "Core 500 · Laptop · Xeon 500" |
| Sonoral stats | "96M ray-steps/s — Traversal Engine, per cluster" · "2.67 ms Audio-block deadline · 128 smp @ 48 kHz" · "1–4 clusters — Feature-uniform · quantity-scaled" · "118 mW Benchmark scene, audio workload" |
| Sonoral headlines | "Five blocks. One deadline." · "Seven resolvers. Zero shaders." · "One cache. One exception." · "The full table, on the record." · "What it can't do. Written down." |
| Key lines | "every block exists because a closed-form acoustic quantity wanted silicon" · "That determinism is the point." · "Counterargument, kept on record" · "SoRT does not pretend to trace where rays are not physics." |
| AcoustX eyebrow/title | "Open Industry Specification · v1.2" / "AcoustX" / "The open, royalty-free API for hardware acoustic ray tracing." |
| AcoustX lede | "AcoustX defines what acoustic propagation hardware must do — not how any vendor builds it. Titles link one binary, target one header pair, and run on any conformant implementation. Intel's Sonoral™ is the first; the specification exists so it will not be the last." |
| AcoustX headlines | "Two headers. One contract." · "The same engine sound, both ways." · "Recompile first. Believe later." · "Compat vs. native, measured." |
| AcoustX key lines | "Absence of a caller is the power switch." · "the shim isn't a degraded mode, it's the same output for a twentieth of the power" · "+9% power over compat — the entire physical acoustics feature set for nine percent." |
| Hub cards | "Sonoral™ — Intel's implementation of AcoustX: SoRT acoustic ray-tracing silicon stacked on the Klangkerne tile. Hardware BVH traversal, UTD diffraction and binaural rendering at 0.0% frame cost — 118mW for what costs a CPU 1.8W." / "AcoustX — The open, royalty-free acoustic ray-tracing API (acx.dll / libacx.so). listener.h for native listener-out rendering; compat.h recompiles Steam-Audio-era titles at 94% lower power. Sonoral is the first conformant implementation." |
| Footers | "Intel · Eventide · Sonoral™ Acoustic Compute" / "AcoustX Working Group · Specification v1.2" / both "NewGen Conglomerate · 2026" + "Not a real product · All specifications are fictional" |

## 3. Specs
**SoRT blocks**: TE (BVH walk, ray-box/tri, 8-octave payload, path-length delay) 96 M ray-steps/s @210 mW peak · DU (UTD per band, bake-flagged edges) 2.4 M evals/s · BDU (Woodworth ITD, ILD, creeping-wave LF shelf; direct + first-order only; head radius runtime) 512 paths/frame, 1.08× overhead · IRA (delay-tap + band gain; 8-frame history; 2,048-tap staging; dirty-flag flush on TLAS refit) · Material LUT 64×8×16-bit = 8 KB, 1-cycle (0.4 ns).
**Resolvers (7)**: Distance Attenuation (1/r + ISO 9613 ROM) · Doppler · Material Coefficient Fetch · UTD Edge Diffraction · Woodworth ITD / Head-Shadow ILD · Source Directivity (SH cardioid family) · Ambisonic/HOA Encode.
**Tiers**: Core 500 ×1 cluster 6,144 paths/64 sources · Laptop-class ×2 12,288/128 · Xeon 500 ×4 24,576/256.
**Memory**: acoustic BLAS 14–60 MB in Kache "beside the graphics BVH it was decimated from"; bLLC "up to 4 GB on top-spec Core x9 · round-trip from SoRT 9 ns"; HRTF 1.1 MB/profile, ZAM load <0.2 ms; transducer profiles 64–256 KB.
**Benchmark (64 src × 32 rays × 3 bounces, 48 kHz/128)**: power CPU 1,840 / GPU compute 1,120 / RTU-shared (Druid RTU4) 640 / SoRT 118 mW; motion-to-ear 62 / 41 / 18 / 6.4 ms; frame impact −4.1 / −7.8 / −11.2 / 0.0 %; diffraction none-faked / none / none / full UTD; max sources 24 / 48 / 96 / 64-128-256.
**AcoustX feature matrix**: both headers — HW BVH traversal, distance/air/Doppler, material fetch (.ablx 48 presets); listener.h only — UTD diffraction, binaural divergence, codec bridge, occlusion callbacks, reverb-zone hints.
**AcoustX benchmark (Sonoral, Core 500)**: compat −94 % vs software; native +9 % over compat.
**Design debts**: <200 Hz (→ Tiefton) · bake-time BLAS · HRTF individualization ceiling.

## 4. Connections
Klangkerne (host tile, Hallraum, Tiefton), Kache (BLAS), ZAM (HRTF), Druid RTU4 (comparison), Elementalist TLAS (`ACX_SCENE_FROM_TLAS`), Thread Director (none stated), Steam Audio (migration source).

## 5. Lineage
DXR → RTX analogy; Steam Audio era; ISO 9613; Woodworth model; UTD (Kouyoumjian–Pathak).

## 6. Inconsistencies
1. **Motion-to-ear**: 6.4 ms (Sonoral) vs 6.5 ms (Klangkerne).
2. **bLLC latency**: 9 ns (Sonoral) vs ~8 ns (ZAM, Elementalist, TD).
3. **"Up to 4 GB on top-spec Core x9"** — implies Kache scales (matches skus.json) while the hub says flat 4 GB.
4. **SoRT 7.2 mm² fixed** (Klangkerne, Sonoral badge) but 1–4 clusters by tier → die area must scale (or 7.2 mm² is the 1-cluster die).
5. **"A twentieth of the power"** vs −94 % (= ~1/16.7).
6. **"Laptop-class" tier** is not an Eventide family name (Core Ultra?); hub families are Core 500/i500/Ultra/Xeon/Atom.
7. **BLAS provenance**: Sonoral "decimated from" the graphics BVH reconciles Klangkerne's "walks the same BVH the GPU uses for light" only partly (it's a decimated copy).
8. **Footers 2026 + "Not a real product"** (same as Klangkerne).
9. Atom phones: do they get SoRT? Not stated (Atom has Klangkerne?). Family cards never mention audio.

## 7. Derived
- 1,840/118 = 15.6× ⇒ −93.6 % ✓ (hub "118mW for what costs a CPU 1.8W").
- 9 ns bLLC at TE rate 96 M steps/s (10.4 ns/step) ≈ 0.87 steps per fetch, not "~22 potential ray-steps" — the 22 only holds if the TE issues ~2.4 steps/ns (i.e. ~24 parallel lanes). V1 doesn't state lane count.

## 8. Open questions
1. Name the "Laptop-class" tier (Core Ultra 500?) and SoRT cluster counts per family incl. Core i500 and Atom.
2. One bLLC latency number (8 or 9 ns).
3. SoRT die per cluster count.
