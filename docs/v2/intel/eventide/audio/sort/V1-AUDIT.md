# SoRT V1 audit (verbatim) — Dec 18 2026

> **Status.** Francis rejected every V2 proposal on Dec 18 2026 (11:03 UTC): *"imma reject ALL of your proposals for now. this does not inspire confidence that ANY of your threads ever even analyzed their V1s"*. Every SoRT proposal (S1–S13, T1–T9, R1–R4, D1–D2, A1–A7, C1–C2, K4, K8, L48, P-items, the round-10 LUT layout) is **REJECTED**. No new rounds. This file is the re-read of V1.
>
> **Still standing (Francis's own picks):** the Material LUT is **8 KB, as V1 states** (Dec 18 card; the layout inside it is not decided); **N2** (X9: four SoRT dies as two 2-high stacks); **N3** (the SoRT–Klangkerne bond is plain copper Foveros; FOveros 2.0 is the photonic fabric only); the Dec 17 **"Go to ~85×"** card (a target; the route it named, S4 lanes + S5 cache, is a rejected proposal and contradicts V1, see M1); the Dec 17 rule *follow V1, more detail, improve; never change a tile's point*; Atom and Atom Ultra use LPDDR6X with no ZAM and no Kache Kore; family pages win over SKU pages; Kache Kore sizes come from Francis's Dec 17 card.

Source: `origin/main` at `e240fba5`. Every quote below is copied from the rendered text of the page named. "§" gives the section heading on that page.

---

## 1. Pages read

| Page | What it says about SoRT |
|---|---|
| `Intel/Eventide/Tile/Klangkerne/` | The tile SoRT is stacked on. Die stack, power, signal path, Tiefton, asset pipeline, Hallraum, benchmarks, latency, full spec table |
| `Intel/Eventide/Technology/Sonoral/` | SoRT microarchitecture, tiers, resolvers, memory hierarchy, benchmark table, methodology, debts |
| `Intel/Eventide/Technology/AcoustX/` | The API that binds what SoRT must do |
| `Intel/Eventide/index.html` (hub) | Sonoral and AcoustX cards; Klangkerne and GNA sections; ZAM/Kache section |
| `Intel/Eventide/assets/tile-catalog.js` | `klangkerne` and `sort` entries; glossary |
| `scripts/eventide-glossary.js`, `scripts/eventide-sku-model.js`, `scripts/generate-eventide-skus.js` | Glossary; per-tier cluster count; the SoRT section on all 107 SKU pages |
| SKU pages A3-533U (Atom), P3-533H (Atom Ultra), C3-533U, X7-577HX | Generated SoRT and memory rows |
| `Family/Atom500`, `AtomUltra500`, `Core500`, `CoreI500`, `CoreUltra500`, `CoreXeon500` | No mention of audio, Klangkerne or SoRT. Atom memory and tile composition |
| `GPU/Elementalist`, `Technology/ThreadDirector`, `Tile/GNA`, `Tile/IO` | One-line references (§2.7) |
| Partner lineage | Intel × Bang & Olufsen (Klangkerne page); Ford; Sony, B&O, OPPO, Asus transducer profiles; Dolby, DTS |

---

## 2. V1 facts, word for word

### 2.1 Identity and stack (Tile/Klangkerne)

- Hero eyebrow: "Audio Engine · Intel × Bang & Olufsen · Intel 14A-E + 04A". Tagline: **"Ray traced. In silicon."**
- "The world's first fully vertically integrated audio stack on a consumer APU — now carrying SoRT, a dedicated sound-ray-tracing die, stacked directly on top. Co-engineered between Intel's silicon teams and Bang & Olufsen's acoustic engineering groups in Copenhagen."
- Badges: "Intel × Bang & Olufsen", "SoRT — Sound Ray Tracing", "Foveros 2.0 · ASSI 2.0", "Dolby Atmos", "DTS:X", "B&O Beosonic", "Hallraum Output Stage", "Tiefton Modal Correction", "AcoustX Native", "No External Codec".
- Stat strip: "18 mm² Base die · Intel 14A-E", "7.2 mm² SoRT die · Intel 04A", "+38 µm Stack height · Foveros 2.0", "412 mW Peak combined power", "31 mW Raw mode", "1.8 mW Idle leakage".
- § Architecture Overview, headline **"One tile. Two dies. Four power domains."**: "An 18 mm² Klangkerne base die on Intel 14A-E, and a 7.2 mm² SoRT ray-tracing die on Intel 04A, joined by a Foveros 2.0 hybrid bond at 0.4 µm pitch. Total height added to the package: thirty-eight microns."
- "Klangkerne began as the codec that ended codecs … The second generation stacks a dedicated acoustic ray tracer directly above it. **SoRT walks the same BVH the GPU uses for light, carries an 8-octave-band payload per ray, and hands a parametric impulse response across the hybrid bond into Klangkerne's FDN and convolution engines.**"
- "Every subsystem sits in one of four independently gated power domains. Nothing shares a rail it doesn't need, and nothing wakes unless it is addressed."
- Die-stack caption: "Foveros 2.0 hybrid bond, ASSI 2.0 signalling, 0.4 µm pitch. The SoRT die (bronze) carries the Traversal Engine, Diffraction Unit, Binaural Divergence Unit and IR Assembler; the base die carries the mixer/DSP grid, Tiefton resonator bank and the Hallraum output stage."
- Power states: "Full acoustic — 412 mW", "Raw mode — 31 mW", "Idle — 1.8 mW"; "All four domains ungated. Full ray-traced acoustics, binaural divergence, and Hallraum output."
- Spec table: "Power domains 4 — mixer/DSP · TE+DU · BDU+IRA · Hallraum"; "Base die 18 mm² · Intel 14A-E 2.1B transistors"; "Bond Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm pitch".

### 2.2 SoRT blocks and figures (Klangkerne spec table; Sonoral § SoRT Microarchitecture)

- Sonoral badges: "SoRT · Sound Ray Tracing", "AcoustX Conformant", "Intel 04A · 7.2 mm²", "Foveros 2.0 on Klangkerne", **"Core 500 · Laptop · Xeon 500"**.
- Sonoral stats: "96M ray-steps/s Traversal Engine, per cluster", "2.67 ms Audio-block deadline · 128 smp @ 48 kHz", **"1–4 clusters Feature-uniform · quantity-scaled"**, **"118 mW Benchmark scene, audio workload"**.
- § headline **"Five blocks. One deadline."**: "Each SoRT cluster is a short, deep pipeline of fixed-function blocks built around a single scheduling truth: an impulse-response update is due every 2.67 ms, and it is never allowed to be late. **No shader cores, no occupancy games — every block exists because a closed-form acoustic quantity wanted silicon.**"
- Block table:
  - "Traversal Engine TE — BVH walk, ray-box / ray-tri intersect, 8-octave-band payload per ray, high-precision path length (the delay tap is the geometry) — 96M ray-steps/s @ 210 mW peak"
  - "Diffraction Unit DU — UTD edge-diffraction coefficients per band; edges flagged at bake, evaluated only where flagged — 2.4M edge evaluations/s"
  - "Binaural Divergence Unit BDU — Woodworth ITD, frequency-dependent ILD head shadow, creeping-wave LF shelf; **forks direct + first-order early reflections only**; head radius is a runtime parameter — 512 paths/frame forked · 1.08× ray overhead"
  - "IR Assembler IRA — Delay-tap + per-band gain collection; temporal accumulation with exponential decay; dirty-flag flush on TLAS refit — 8-frame history · 2,048-tap staging buffer"
  - "Material LUT LUT — Local SRAM — **the only non-centralized data in the design** — 64 × 8 bands × 16-bit = 8 KB · 1-cycle"
- Tier table: "Core 500 ×1 6,144 ray-paths 64"; "Laptop-class ×2 12,288 ray-paths 128"; "Xeon 500 ×4 24,576 ray-paths 256" (clusters, ray budget per audio block, max concurrent sources).
- "Scaling is feature-uniform and quantity-scaled: a handheld gets the same UTD diffraction and the same binaural math as a Xeon workstation — just fewer rays. A title tuned against one tier behaves identically on every other. That determinism is the point."
- Pipeline caption: "Cyan is SoRT's domain; the line turns amber at the hybrid-bond handoff — from there on, the parametric IR belongs to Klangkerne's FDN/convolution engines and the Hallraum output stage. That color seam is the architecture boundary."
- Klangkerne spec rows: "Ray budget (Core 500) 6,144 ray-paths per 128-sample block 2.67 ms deadline"; "Motion-to-ear latency 6.5 ms full-RT · 2.9 ms raw"; "Tiefton 48 biquad resonators · 0.9 mW crossover 180 Hz".

### 2.3 Fixed resolvers (Sonoral § "Seven resolvers. Zero shaders.")

- "Graphics needed programmable shading because surface appearance is open-ended. Acoustic propagation is not: every quantity below is closed-form or low-dimensional, which is precisely the argument for casting it as fixed-function silicon. Per core, per ray, per block — these run in lockstep with traversal."
- Distance Attenuation: "Spherical spreading (1/r) plus ISO 9613 per-band atmospheric absorption, held in ROM. Two table lookups and a multiply — there is nothing to program, so nothing programmable was built."
- Doppler: "The TE already computes high-precision path length per frame; Doppler is its time derivative mapped to a resample ratio. One subtraction, one divide…"
- Material Coefficient Fetch: "**6-bit material index into the local 8 KB LUT: 8 absorption bands × 16-bit, single-cycle.** Sits inside the innermost intersection loop, which is why it is the one deliberately local memory in the design."
- UTD Edge Diffraction: "…a textbook fixed-function candidate, and the feature software ray tracers habitually fake."
- Woodworth ITD / Head-Shadow ILD: "…plus a creeping-wave LF shelf. Head radius is a runtime parameter, not a bake constant. Feeds the BDU's per-ear fork."
- Source Directivity: "Spherical-harmonic cardioid-family polar patterns evaluated per band."
- Ambisonic / HOA Encode: "Direction to spherical-harmonic weights: a fixed matrix multiply. Emits scene-agnostic soundfield components for downstream mixers and the codec bridge without a render-to-channels detour."

### 2.4 Memory (Sonoral § "One cache. One exception.")

- **"SoRT owns almost no memory. The acoustic BLAS lives in shared bLLC (Kache Kore) beside the graphics BVH it was decimated from; HRTF sets, transducer profiles and IR history ride the central memory controller and ZAM bandwidth. The design duplicates nothing — except one 8 KB table, on purpose."**
- "The Material Coefficient LUT is the single deliberately local structure: it sits inside the intersection loop, where a 9 ns bLLC round-trip would cost ~22 potential ray-steps per fetch at TE rates. **Latency merit earned its 8 KB of SRAM; nothing else made that case.**"
- Ladder: "Acoustic BLAS 14–60 MB/scene — versus 400 MB–1.2 GB for the graphics BLAS of the same scene (typical decimation 2.1M tris → 8,400-tri proxy, 250:1)"; "bLLC (Kache Kore) Shared with CPU/GPU; up to 4 GB on top-spec Core x9 · round-trip from SoRT 9 ns"; "Material LUT Local SRAM · 0.4 ns (1-cycle) · 64 entries × 8 bands × 16-bit = 8 KB"; "HRTF set 720 directions × 2 ears × 256-tap FIR @ 24-bit ≈ 1.1 MB/profile · ZAM load <0.2 ms"; "Transducer profiles 64–256 KB, signed, loaded on device handshake".
- Hub § ZAM: "All tiles — CPU, GPU, NPU, audio, display — share this unified memory space via the photonic fabric, with the 4 GB Kache Kore™ bLLC acting as L4 cache to mask ZAM latency."

### 2.5 Asset pipeline (Klangkerne § "2.1 million triangles in. 8,400 out.")

- "Sound doesn't need the geometry light needs. The NewGen bake tool decimates the graphics mesh 250:1 into an acoustic proxy, flags every diffracting edge, and encodes materials the way a wavefront actually meets them."
- "The bake emits .ablx — an acoustic BLAS the Traversal Engine walks directly. Each surface carries a **6-bit material index**, per-band absorption α as **eight 8-bit values**, an 8-bit scattering coefficient, and a diffraction-edge flag … A standard library ships **48 material presets** — concrete, glass, carpet, foliage, the human body — **extendable to 64**. A full scene lands at 14–60 MB, against 400 MB–1.2 GB for its graphics counterpart, and lives in shared bLLC beside it."
- Tiefton (§ "Rays above. Waves below."): "Geometric acoustics fails below roughly 200 Hz in small rooms … So Klangkerne doesn't trace there." Bake-time FEM per reverb zone, "up to 48 modes … 288 bytes per zone. About four seconds of bake per zone on a Core 500 development machine." "The crossover to geometric ray tracing sits at 180 Hz, blended at 24 dB/oct across the 140–220 Hz region."

### 2.6 Benchmarks, scheduling, debts (Sonoral; Klangkerne § Measured, § Latency Budget)

- Reference scene: **"64 sources × 32 rays × 3 bounces, 48 kHz / 128-sample blocks"**.
- Table (CPU software / GPU compute / GPU RTU-shared / SoRT): power "1,840 / 1,120 / 640 / **118 mW**"; motion-to-ear "62 / 41 / 18 / 6.4 ms"; frame impact "−4.1% / −7.8% / −11.2% / 0.0%"; diffraction "none / faked, none, none, full UTD"; max sources "24 / 48 / 96 / 64 / 128 / 256 by tier".
- Methodology: "**SoRT is a single Core 500 cluster.** Power figures are the marginal draw attributable to the audio workload, measured at the package rails over a 10-minute traversal-heavy loop."
- Klangkerne headline: "Four ways to trace a room. One draws 118 milliwatts."
- "SoRT's impact is 0.0% because it never touches the render path: its scheduling domain is the 2.67 ms audio-block deadline, not the frame."
- "Zero watts. By absence. A title that never links AcoustX never addresses the Traversal Engine. Its power domain never ungates — not switched off, simply never woken. There is no mode. Unaddressed silicon draws nothing but leakage: 1.8 mW."
- Latency: "6.5 milliseconds, accounted for." "The hybrid-bond handoff — the entire cost of moving the parametric IR from the SoRT die to the Klangkerne base die — is 0.02 ms."
- Scheduling: "**SoRT never arbitrates: its scheduling domain is the audio block, alone, always.**"
- Counterargument kept on record: dual-GPU RTU4 offload "We ran it; it works. It ships nowhere." Reasons: determinism across tiers; iGPU clock-domain mismatch. "The dedicated block is smaller, always present, and always the same."
- § **"What it can't do. Written down."** Debt 01 "Geometric acoustics fails below ~200 Hz … SoRT does not pretend to trace where rays are not physics." Debt 02 "The acoustic BLAS is a bake-time cost … Fully dynamic geometry (destruction beyond TLAS refit granularity) inherits stale acoustic proxies until the next bake. Runtime refit covers transforms and visibility; it does not re-decimate." Debt 03 "The HRTF individualization ceiling".

### 2.7 Other pages

- Hub Sonoral card: "Intel's implementation of AcoustX: SoRT acoustic ray-tracing silicon stacked on the Klangkerne tile. Hardware BVH traversal, UTD diffraction and binaural rendering at 0.0% frame cost — 118mW for what costs a CPU 1.8W."
- Hub AcoustX card: "compat.h recompiles Steam-Audio-era titles at 94% lower power."
- tile-catalog `sort`: tagline "Real acoustic ray tracing, hybrid-bonded onto Klangkerne, for 0.0% frame cost."; short "…the world's first shipping consumer sound-ray-tracing silicon."; "Every acoustic block is computed at a hard 2.67ms real-time deadline (the Sonoral™ runtime's scheduling contract) for roughly 118mW typical"; "Programmed by the Sonoral™ runtime and marketed under the AcoustX™ platform brand alongside Klangkerne."
- tile-catalog `klangkerne`: "SoRT — a separate sound-ray-tracing die — is hybrid-bonded directly on top of Klangkerne via Foveros 2.0; the two are physically stacked but function as independent tiles with independent specs." Klangkerne "hosts the codec bridge and transducer inversion stage, applying measured-transfer-function DSP to whichever acoustic field it receives — from SoRT, from software, or from a static preset."
- Glossary: "Sonoral": "Intel's audio ray-tracing platform brand — the software/driver layer that programs the SoRT die." (Sonoral page line 1 says "the silicon, firmware and driver stack"; Francis's Dec 18 scope ruling follows the glossary.)
- AcoustX: "AcoustX defines what acoustic propagation hardware must do — not how any vendor builds it." Capability matrix: "Hardware BVH traversal TE — 8-band ray payloads, path-length delay taps"; "Material coefficient fetch .ablx 48-preset library". Code: `.bands = ACX_BANDS_OCTAVE_8`. "IR lands within one audio block". "Absence of a caller is the power switch."
- Elementalist § Fixed-Resolver Additions: "The same design principle the platform already applies to fixed-function acoustic compute — closed-form geometric terms evaluated in dedicated silicon rather than shader code — applied here to graphics."
- ThreadDirector: "audio on Klangkerne"; "Klangkerne owns audio." GNA: "The intelligence backbone of the Klangkerne audio stack". IO: "Audio Streams (Klangkerne Protocol)".
- SKU generator (`eventide-sku-model.js`): "\"Core 500\" tiers run 1 cluster, \"Laptop-class\" (Core i-/Ultra-) run 2, \"Xeon 500\" runs 4" — code `tier.line === "C" ? 1 : tier.line === "X" ? 4 : 2`, so Atom and Atom Ultra fall to 2 by default. SKU SoRT rows: "SoRT Clusters ×N · fixed-function pipeline, no shader cores — feature-uniform across tiers, ray budget quantity-scaled"; every per-block row is "(per cluster)"; "Typical Power ~118 mW".
- Atom SKU pages (A3-533U, P3-533H): "Atom is the LPDDR6X-primary tier — with no Kache Kore bLLC to mask ZAM's higher raw latency, on-package Z-Angle Memory loses its usual advantage at phone scale, so this line runs conventional LPDDR6X directly instead." "LPDDR6X (on-package, soldered) — no ZAM, no Kache Kore on this line".
- Atom 500 family: "Product Family · Phone · Mainstream"; "The Eventide architecture in a phone SoC — LP Island, Arc Druid, 2DKanvas, Thread Director — with no Compute Tile, no Elementalist, and no Kache Kore."; "No HNPU — the 04A-node NPU complex has no home on this die"; "LPDDR6X primary memory — no ZAM, no DDR6". **No family page lists Klangkerne or SoRT for any family.**

---

## 3. V1 technology inventory (what the V2 docs must carry)

With every V2 proposal rejected, each V1 technology below **stands as V1 wrote it** unless the right column names a Francis decision that replaces it.

| V1 technology | V1 figure | V2 status |
|---|---|---|
| Process: SoRT die | Intel 04A, 7.2 mm² | Stands (node locked) |
| Process: Klangkerne base die | Intel 14A-E, 18 mm², 2.1B transistors | Stands (node locked) |
| Bond | "Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm pitch", +38 µm | **Superseded by N3 (Francis, Dec 16):** plain copper Foveros; FOveros 2.0 is the photonic fabric only. What happens to "ASSI 2.0" signalling is not stated anywhere: open for Francis |
| Handoff | 0.02 ms parametric IR across the bond | Stands |
| Clusters per tier | 1–4; Core 500 ×1, Laptop ×2, Xeon ×4 | Stands. N2 adds four dies on X9; how dies map to clusters is open (M3) |
| Traversal Engine | BVH walk, ray-box/ray-tri, 8-octave-band payload, path-length delay taps; 96M ray-steps/s @ 210 mW peak per cluster | Stands |
| Diffraction Unit | UTD per band, bake-flagged edges; 2.4M evals/s | Stands |
| Binaural Divergence Unit | Woodworth ITD, head-shadow ILD, creeping-wave LF shelf; direct + first-order only; 512 paths/frame, 1.08× | Stands |
| IR Assembler | delay-tap + per-band gain; exponential decay; dirty-flag flush on TLAS refit; 8-frame history, 2,048-tap buffer | Stands |
| Material LUT | 64 × 8 bands × 16-bit, "= 8 KB", 1-cycle, 6-bit index; the only local memory | **8 KB confirmed by Francis (Dec 18).** Layout open: V1's own fields (64 entries, 8 bands, 16-bit) total 1 KB |
| Seven resolvers | distance + ISO 9613 ROM; Doppler; material fetch; UTD; Woodworth/ILD; SH directivity; HOA encode | Stands |
| Memory model | "SoRT owns almost no memory"; BLAS in bLLC (Kache Kore); HRTF, profiles, IR history over ZAM | Stands. Kache sizes per Francis's Dec 17 card (replaces V1's "up to 4 GB") |
| .ablx acoustic BLAS | 250:1 decimation, 8,400 tris; 6-bit material, 8 × 8-bit α, 8-bit scattering, edge flag; 48 presets → 64; 14–60 MB | Stands |
| Tiefton handover | rays above 180 Hz, blend 140–220 Hz | Stands (Klangkerne's block) |
| Power | 412 mW peak combined; 118 mW benchmark/typical; 31 mW raw; 1.8 mW idle | Stands |
| Power domains | 4: mixer/DSP · TE+DU · BDU+IRA · Hallraum | Stands |
| Deadline | 2.67 ms, 128 samples @ 48 kHz, never late | Stands |
| Latency | 6.5 ms full-RT (Sonoral table 6.4 ms) · 2.9 ms raw | Stands (V1's two figures differ) |
| Scheduling | never arbitrates; 0.0% frame impact | Stands |
| Power by absence | no AcoustX caller, domain never ungates | Stands |
| Sources | 64 / 128 / 256 by tier | Stands |
| Benchmark | 64 × 32 × 3 scene; 4-way table; dual-GPU counterargument | Stands |
| Design debts 01–03 | written plainly | Stand |
| Partners | Intel × Bang & Olufsen (Copenhagen); Ford triangle; Sony/B&O/OPPO/Asus signed transducer profiles; Dolby Atmos, DTS:X codec bridge "directly from SoRT's parametric domain" | Stand |
| Atom memory | LPDDR6X, no ZAM, no Kache Kore | Stands (Francis, Dec 18) |

---

## 4. Where the V2 work missed or contradicted V1

**M1. Memory identity broken (the worst one).** V1: "SoRT owns almost no memory … The design duplicates nothing — except one 8 KB table, on purpose" and "Latency merit earned its 8 KB of SRAM; nothing else made that case." V2 proposed S5 (4 MB treelet cache), T6 (64 KB L0 per lane, 36 lanes), A3 ray state and A7 zone tables: about 6.3 MB of on-die SRAM. I quoted both V1 lines in v1-framing.md on Dec 17, and V2-REPORT §6.1 even wrote "changes 'One cache. One exception.'", then kept building on it. That breaks Francis's Dec 17 rule "never change a tile's point".

**M2. Five-block pipeline rewritten.** V1: "Each SoRT cluster is a short, deep pipeline of fixed-function blocks", "Five blocks. One deadline.", TE "96M ray-steps/s @ 210 mW peak". V2 S4 replaced it with 36 "sound-core lanes", each holding DU/BDU/IRA slices, and claimed ~9.4 G steps/s per die (~98× the V1 TE).

**M3. Clusters read as dies.** V1 has one 7.2 mm² die and "1–4 clusters". V1 never says a cluster is a die. V2 decided "one cluster = one die" (Atom, Atom Ultra, i500, Ultra = 2 dies; Xeon = 4) and built on N2, which itself came from reading clusters as dies. That call belongs to Francis.

**M4. V1's measured power overwritten.** V1: "118 mW Benchmark scene, audio workload", "Typical Power ~118 mW", "412 mW Peak combined". V2 claimed ~3.8 mW (Kache tiers) and ~4.2 mW (Atom) for the whole die on the same scene, replaced the per-SKU 118 mW with per-tier figures (346 mW per die; 412/758/1,450 mW), and called Atom "no longer the expensive tier". That rewrites V1's headline benchmark ("One draws 118 milliwatts").

**M5. Wrong baseline for every "×" figure (corrected in §6).** V2's "91.1 nJ per path" is the TE's **210 mW peak** ÷ (6,144 paths / 2.67 ms). V1's reference scene (64 × 32 × 3 = 6,144 paths) is **measured at 118 mW for the whole SoRT**, traversal included. So every V2 multiple (85×, 121×, 135×, 195×) was set against a V1 number about 1.8× too high.

**M6. Material LUT layout changed past V1.** V1: "6-bit material index", "64 × 8 bands × 16-bit", "48 material presets … extendable to 64", ".ablx … eight 8-bit values", the TE's "8-octave-band payload per ray", and the API's `ACX_BANDS_OCTAVE_8`. Francis chose only the size (8 KB). Round 10 also changed the index (7-bit), the entries (128), the bands (16 half-octave), the width (32-bit) and the count ("9 copies per die"). That breaks the 8-band payload, the .ablx format, the AcoustX band constant and "one 8 KB table".

**M7. Source cap changed.** V1: "Max concurrent sources 64 / 128 / 256 by tier". V2 S6 took 1,024 sources and clustered them into ~256 voices.

**M8. Bounce model changed.** V1's scene is "32 rays × 3 bounces", and the BDU "forks direct + first-order early reflections only". V2 S7 added 32-bounce geometric late reverb. That overlaps the late field V1 gives to "Klangkerne's FDN and convolution engines" across the seam V1 calls "the architecture boundary".

**M9. The acoustic BLAS format changed.** V1: ".ablx — an acoustic BLAS the Traversal Engine walks directly", 250:1, 14–60 MB. V2 added T3 (a second, 4× coarser proxy, +25% BLAS memory), T7 (SAH rebuild) and T9 (48 B treelet nodes, 6-bit child planes). V1 states the format; V2 rewrote it.

**M10. Atom built on an unverified premise.** Sonoral's tier badge is "Core 500 · Laptop · Xeon 500" and names no phone tier. No family page lists Klangkerne or SoRT for any family. Atom's ×2 comes only from the SKU generator's default branch (`: 2`), and the SKU pages are generated. Rounds 9–13 designed a whole Atom memory path, power and accuracy story without first asking whether V1 gives Atom SoRT, or at what cluster count. Francis's call. (Atom 500 family: "the 04A-node NPU complex has no home on this die". That is about HNPU, but it bears on any 04A die on Atom.)

**M11. Atom memory: two errors in a row.** Revs 1–2 priced Atom misses as ZAM, against the Atom SKU text "no ZAM, no Kache Kore on this line". Rev 3 then fixed it with S5, which is M1 again.

**M12. Full-scene tracing became a bounded trace.** V1 sells "Real acoustic ray tracing … not a shader approximation". A1 stopped every ray at a 15-zone neighbourhood and estimated the rest (the Horizon Tail, then A6 probes and A7). It needed probes and 85 ms averaging to stay inside JND. That changes what V1 says SoRT does.

**M13. Debts removed instead of kept.** V1 writes its debts down on purpose ("What it can't do. Written down."). For Debt 02 it says "Runtime refit covers transforms and visibility; it does not re-decimate". V2 S9 (runtime re-decimation), R1/R2 (portal toggles) and D1 (carve boxes) set out to erase it.

**M14. Partner lineage never carried.** The SoRT V2 docs never mention Bang & Olufsen, Copenhagen, the Ford × B&O × Intel triangle, Dolby Atmos or DTS:X. That includes V1's codec bridge, which "encodes Dolby Atmos and DTS:X objects directly from SoRT's parametric domain". The 48-preset library was never carried either.

**M15. V1 items mentioned only in passing or missing.** The creeping-wave LF shelf, BDU "512 paths/frame · 1.08×", the dual-GPU counterargument, the 9 ns bLLC round-trip reasoning ("~22 potential ray-steps per fetch"), ASSI 2.0 signalling, +38 µm and the 0.02 ms handoff appear only in v1-framing.md. The working docs never carry them as SoRT technologies.

**M16. Scheduling domain stretched.** V1: "SoRT never arbitrates". V2 K8 (Room Fit tracing when idle), S10 (multi-listener queries) and S8 (64-sample blocks) all add work to that domain. They were later fenced inside the block, but each was first proposed without checking this line.

**M17. Bond and node detail.** The docs record N3 (plain copper Foveros) but never say what replaces V1's "ASSI 2.0 signalling, 0.4 µm pitch" and "+38 µm". The node facts (04A and 14A-E, 2.1B transistors) live only in inherited.md, not in the design notes.

**M18. Process failure behind all of this.** v1-framing.md and v1-conflicts.md were written on Dec 17. Instead of guarding the V1 lines, they listed V1 "conflicts" to resolve: rounds 1–13 treated V1 constraints as problems to engineer around, not as the product. Rejected rev 1 and rev 2 already showed this.

---

## 5. V1-vs-V1 conflicts still open for Francis (no V2 answer proposed)

1. Clusters vs one die (M3).
2. "64 × 8 bands × 16-bit = 8 KB" works out to 1 KB. Size confirmed at 8 KB; the layout is open (M6).
3. Motion-to-ear latency: 6.5 ms (Klangkerne) vs 6.4 ms (Sonoral table).
4. "SoRT walks the same BVH the GPU uses for light" vs the separate decimated .ablx BLAS.
5. Sonoral = "silicon, firmware and driver stack" (Sonoral page) vs "the software/driver layer" (glossary). Francis's Dec 18 scope follows the glossary.
6. bLLC "up to 4 GB on top-spec Core x9" (Sonoral) and "4 GB Kache Kore" (hub) vs Francis's Dec 17 Kache card.
7. Whether Atom and Atom Ultra carry SoRT at all, and with how many clusters (M10).
8. "412 mW Peak combined" alongside one cluster's 210 mW TE peak at ×2 and ×4 tiers.

Full V1 conflict notes from Dec 17: [v1-conflicts.md](v1-conflicts.md). That file lists conflicts. It is not a set of approved resolutions.

## 6. Every multiple rebased on V1's measured 118 mW

V2 set its multiples against **91.1 nJ per path**: the TE's 210 mW *peak* over 6,144 paths per 2.67 ms block. V1's measured figure for that same reference scene (64 × 32 × 3 = 6,144 paths, "a single Core 500 cluster") is **118 mW** for the whole SoRT, which is **51.3 nJ per path**. Rebased, every multiple shrinks by 118/210 = **0.562**. The V2 energy-per-path values are unchanged; only the V1 baseline is corrected. Absolute figures in mW are not affected. All rows are rejected proposals, kept for the record.

| Figure | As published (210 mW basis) | Rebased (118 mW, measured) |
|---|---|---|
| Dec 17 card target (round 2, R4) | ~85× | **~48×** |
| Round 3, rooms only | ~94× | **~53×** |
| Round 4, worst scene, T7 SAH tree | 125× | **70×** |
| Round 5, worst of five with T7 + T8 | 121× | **68×** |
| Round 8, T9, worst of five (Kache tiers) | 195× | **110×** |
| Round 8, any source count | ≥139× | **≥78×** |
| Round 8, 256 voices, forest | 164× | **92×** |
| Atom rev 2 (rejected ZAM basis) | 60× | **34×** |
| Atom rev 3, worst of five at 5 pJ/bit | 135× | **76×** |
| Atom rev 3, at 3.75 / 10 pJ/bit | 155× / 89× | **87× / 50×** |
| Atom after A6 + A7 | ~133× | **~75×** |
| Atom at 5× scale (museum) | ~105× | **~59×** |
| Rooms / museum / urban / office / forest, T9 | 251× / 231× / 213× / 273× / 195× | **141× / 130× / 120× / 153× / 110×** |

## 7. V1 memory model restored

The SoRT design of record is V1's again: **"SoRT owns almost no memory. The acoustic BLAS lives in shared bLLC (Kache Kore) beside the graphics BVH it was decimated from; HRTF sets, transducer profiles and IR history ride the central memory controller and ZAM bandwidth. The design duplicates nothing — except one 8 KB table, on purpose."** (Technology/Sonoral § Memory Hierarchy). S5, the 64 KB L0 per lane, the A3 ray state, the A7 zone tables, the 9 LUT copies and the Atom node store are all withdrawn with the rest of the rejected proposals. The only on-die memory is the one 8 KB Material LUT, at the size Francis confirmed.

## 8. Francis's four calls (V1 text only, no recommendation)

**1. Is a cluster a separate die?**
- Klangkerne § Architecture Overview: "a 7.2 mm² SoRT ray-tracing die on Intel 04A"; "One tile. Two dies."
- Sonoral stats: "1–4 clusters Feature-uniform · quantity-scaled"; "96M ray-steps/s Traversal Engine, per cluster".
- Sonoral § SoRT Microarchitecture: "Each SoRT cluster is a short, deep pipeline of fixed-function blocks"; tiers "Core 500 ×1", "Laptop-class ×2", "Xeon 500 ×4".
- Sonoral § Methodology: "SoRT is a single Core 500 cluster."
- SKU pages: "SoRT Clusters ×N"; "Die Size 7.2 mm²"; block rows "(per cluster)".
- Decided elsewhere: N2 (Francis, Dec 16), four SoRT dies on X9 as two 2-high stacks.

**2. How is the 8 KB Material LUT laid out?**
- Sonoral block table: "64 × 8 bands × 16-bit = 8 KB · 1-cycle" (these fields multiply to 1 KB).
- Sonoral § resolvers: "6-bit material index into the local 8 KB LUT: 8 absorption bands × 16-bit, single-cycle."
- Klangkerne § Acoustic Asset Pipeline: "a 6-bit material index, per-band absorption α as eight 8-bit values, an 8-bit scattering coefficient … 48 material presets … extendable to 64."
- Klangkerne and Sonoral: "8-octave-band payload per ray". AcoustX: `.bands = ACX_BANDS_OCTAVE_8`; ".ablx 48-preset library".
- Decided: 8 KB, as V1 states (Francis, Dec 18 card).

**3. Does Atom carry SoRT, and with how many clusters?**
- Sonoral badge: "Core 500 · Laptop · Xeon 500". Tier table rows: Core 500, Laptop-class, Xeon 500.
- Sonoral: "a handheld gets the same UTD diffraction and the same binaural math as a Xeon workstation — just fewer rays."
- Atom 500 family: "The Eventide architecture in a phone SoC — LP Island, Arc Druid, 2DKanvas, Thread Director — with no Compute Tile, no Elementalist, and no Kache Kore."; "No HNPU — the 04A-node NPU complex has no home on this die". No family page lists Klangkerne or SoRT.
- SKU generator: `tier.line === "C" ? 1 : tier.line === "X" ? 4 : 2`; Atom SKU pages show "SoRT Clusters ×2", "12,288 ray-paths", "128" sources.
- Atom SKU pages: "LPDDR6X (on-package, soldered) — no ZAM, no Kache Kore on this line". Sonoral: "The acoustic BLAS lives in shared bLLC (Kache Kore)".

**4. Motion-to-ear latency: 6.5 or 6.4 ms?**
- Klangkerne § Latency Budget: "6.5 milliseconds, accounted for."; spec row "Motion-to-ear latency 6.5 ms full-RT · 2.9 ms raw".
- Sonoral § Deep Benchmarks table: "Motion-to-ear latency … SoRT 6.4 ms".
