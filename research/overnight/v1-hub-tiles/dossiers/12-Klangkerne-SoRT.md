# Dossier 12 — Klangkerne™ audio tile + SoRT sound-ray-tracing die

Source: `main` @ e240fba. `Tile_Klangkerne.txt` (largest tile page, 170 KB HTML), `HUB.txt:1135-1166`, catalog `klangkerne` + `sort`, glossary `SoRT`/`Sonoral`/`Smart Sound Technology`. Sonoral™ and AcoustX™ technology pages get their own dossier.

## 1. What it is
Intel × Bang & Olufsen audio tile. **Two dies, four power domains**: an 18 mm² Klangkerne base die on **14A-E** (mixer/DSP grid, Tiefton modal resonator bank, Hallraum output stage, codec bridge, analog out) and a 7.2 mm² **SoRT** acoustic ray-tracing die on **04A** hybrid-bonded on top (Traversal Engine, Diffraction Unit, Binaural Divergence Unit, IR Assembler). Replaces the external Realtek/Cirrus codec chain; programmed via the Sonica™ runtime, AcoustX™ API, Sonoral™ implementation.

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Eyebrow | "Audio Engine · Intel × Bang & Olufsen · Intel 14A-E + 04A" |
| Title/headline | "Klangkerne™" / "Ray traced. In silicon." |
| Lede | "The world's first fully vertically integrated audio stack on a consumer APU — now carrying SoRT, a dedicated sound-ray-tracing die, stacked directly on top. Co-engineered between Intel's silicon teams and Bang & Olufsen's acoustic engineering groups in Copenhagen." |
| Badges | "Intel × Bang & Olufsen" · "SoRT — Sound Ray Tracing" · "Foveros 2.0 · ASSI 2.0" · "Dolby Atmos" · "DTS:X" · "B&O Beosonic" · "Hallraum Output Stage" · "Tiefton Modal Correction" · "AcoustX Native" · "No External Codec" |
| Stat strip | "18 mm² Base die · Intel 14A-E" · "7.2 mm² SoRT die · Intel 04A" · "+38 µm Stack height · Foveros 2.0" · "412 mW Peak combined power" · "31 mW Raw mode" · "1.8 mW Idle leakage" |
| Section headlines | "One tile. Two dies. Four power domains." · "The shortest distance between app and ear." · "Copenhagen tuning. Silicon fidelity." · "The Ford × Bang & Olufsen × Intel Triangle" · "Rays above. Waves below." (Tiefton) · "2.1 million triangles in. 8,400 out." · "Dolby Atmos & DTS:X. Rendered, not routed." · "The field is computed. Hallraum makes it true." · "Hardware-direct. By design." (Sonica) · "Four ways to trace a room. One draws 118 milliwatts." · "Zero watts. By absence." · "6.5 milliseconds, accounted for." · "Two deep dives from here." · "Every number justified." · "Where it matters." |
| Memorable lines | "Klangkerne began as the codec that ended codecs" · "a debt, promoted to a subsystem" · "There is no mode. Unaddressed silicon draws nothing but leakage: 1.8 mW." · "The honest limit: a non-individualized HRTF is the realism ceiling." |
| Footer | "Intel × Bang & Olufsen · Klangkerne™ · Eventide" / "NewGen Conglomerate · 2026" / "Not a real product · All specifications are fictional" |
| Hub (`HUB.txt:1136-1150`) | "Audio Engine · Intel × Bang & Olufsen · 14A-E" / "Intel® Klangkerne™ Audio Engine · Intel 14A-E · Co-developed with Bang & Olufsen" / "The first fully vertically integrated audio stack on a consumer APU. Where every prior PC audio solution stacked Intel silicon → Realtek codec → WinAPI/DirectSound with multiplying latency at each handoff, the Klangkerne collapses that chain to a single in-package tile… implements the **Intel × B&O Sound API**…" |
| Hub chips | "INTEL × BANG & OLUFSEN" · "BEOSONIC TUNING" · "DOLBY ATMOS" · "DTS:X"; Key Design Goals "Latency · Efficiency · Sound Excellence" |
| Hub feature cards | "Sonoral™ — Intel's implementation of AcoustX: SoRT acoustic ray-tracing silicon stacked on the Klangkerne tile… at 0.0% frame cost — 118mW for what costs a CPU 1.8W." · "AcoustX — The open, royalty-free acoustic ray-tracing API (acx.dll / libacx.so)… compat.h recompiles Steam-Audio-era titles at 94% lower power." |
| Catalog | Klangkerne tagline "The base of Eventide's audio stack — DSP first, ray tracing bonded on top."; SoRT tagline "Real acoustic ray tracing, hybrid-bonded onto Klangkerne, for 0.0% frame cost."; "the world's first shipping consumer sound-ray-tracing silicon" |

## 3. Specs (tile "Full Specifications")
**Silicon**: base 18 mm² 14A-E, 2.1 B transistors; SoRT 7.2 mm² 04A; Foveros 2.0 hybrid bond, ASSI 2.0, 0.4 µm pitch; +38 µm; 4 power domains (mixer/DSP · TE+DU · BDU+IRA · Hallraum); 412 mW peak, 31 mW raw, 1.8 mW idle.
**SoRT**: Traversal Engine 96 M ray-steps/s, 210 mW peak; Diffraction Unit 2.4 M UTD edge evals/s; BDU 512 paths/frame forked, 1.08× ray overhead; IR Assembler 8-frame history, 2,048-tap staging; ray budget (Core 500) 6,144 ray-paths per 128-sample block, 2.67 ms deadline; motion-to-ear 6.5 ms full-RT, 2.9 ms raw; 8-octave-band payload per ray; hybrid-bond handoff 0.02 ms; typical 118 mW (catalog/hub).
**Tiefton**: 48 biquad resonators, 0.9 mW, crossover 180 Hz, 24 dB/oct blend 140–220 Hz; offline FEM bake per reverb zone → modal LUT up to 48 modes, 288 bytes/zone, ~4 s bake/zone on a Core 500 dev machine.
**Asset pipeline**: .ablx acoustic BLAS; 250:1 decimation (2.1 M → 8,400 tris); 6-bit material index, 8×8-bit band absorption, 8-bit scattering, diffraction-edge flag; 48 presets (extendable to 64); scene 14–60 MB vs 400 MB–1.2 GB graphics; lives in shared bLLC.
**Base audio**: PCM 44.1–384 kHz up to 32-bit; Atmos up to 7.1.4; DTS:X up to 32 objects; codecs PCM, AAC, FLAC, ALAC, LDAC, aptX Lossless, Opus, Vorbis, MP3; SNR >125 dB(A); THD+N <0.005 %; DR 125 dB; E2E <10 ms (Alloy OS); output <100 Ω line; headphone 200 mW @ 32 Ω; Beosonic axes Warm/Energetic/Bright/Relaxed + custom; APIs Sonica native · AcoustX · WASAPI/DirectSound adapter.
**Hallraum tiers**: first-party full (Sony/B&O/OPPO/Asus signed; 1,024-tap FIR + phase + individualized HRTF slot) 1.9 ms · first-party legacy 256-tap 1.1 ms · third-party known (Harman curve) 0.8 ms · unknown (diffuse-field) 0.6 ms. HRTF 720 directions × 2 ears × 256-tap @24-bit ≈ 1.1 MB/profile; bilinear 4-nearest; photogrammetry delta layer; profiles loaded "from ZAM in under 0.2 ms".
**Sonica™ API features**: Device Enumeration · Spatial Renderer Control · DSP Parameter Injection (<1 ms) · Low-Latency PCM · Compressed Audio · Beosonic Parameter API · Hardware Attenuation (0.1 dB) · Multi-Zone Routing; Windows "Sonica Adapter Driver" (WASAPI, DirectSound, MME).
**Legacy comparison**: legacy 3–5 hops, OS layer ~30–80 ms, "audio latency hits 100ms+"; Atmos software 50–150 ms vs <10 ms.

## 4. Connections
GNA 5.0 (hub: "tight coupling" — **but the Klangkerne page never mentions GNA**), Thread Director/AFFINITY, Kache Kore (.ablx in shared bLLC), ZAM (HRTF profiles), Elementalist/Druid BVH ("walks the same BVH the GPU uses for light"), Killer S1 ("OPPO networking tile's BT/USB negotiation"), I/O (Need Technologies audio tier 2), Sonoral/AcoustX tech pages, Ford & B&O (NewGen members).

## 5. Lineage
"Klangkerne began as the codec that ended codecs… The second generation stacks a dedicated acoustic ray tracer" (so V1 itself already treats SoRT as a gen-2 addition). "The Ford × Bang & Olufsen × Intel Triangle": B&O ships Beosonic tuning in Ford (Mustang Mach-E, F-150). Steam Audio as the software precedent.

## 6. Inconsistencies & errors
1. **API name**: hub "Intel × B&O Sound API"; tile "Sonica™". Three audio software brands in play (Sonica runtime, Sonoral implementation, AcoustX spec).
2. **Node**: hub says Klangkerne is 14A-E only; tile says "14A-E + 04A". Hub 04A tile list omits SoRT.
3. **FOveros spelling**: this page, ZAM, Killer and the catalog write "Foveros 2.0"; the hub uses "FOveros 2.0" (= FiberOptic-VEROS, Francis's canonical name). Also: the hub says FOveros 2.0 is *photonic*, but the SoRT bond is a 0.4 µm **hybrid bond** (ASSI 2.0) — a copper bond carrying the FOveros name.
4. **"Walks the same BVH the GPU uses for light"** vs the separate .ablx acoustic BLAS at 250:1 decimation. Contradiction inside the page.
5. **GNA absent** from the Klangkerne page despite hub's "tight coupling".
6. **Year/disclaimer**: footer "NewGen Conglomerate · 2026" vs hub 2028; "Not a real product · All specifications are fictional" breaks Francis's page-tone rule (only for the V2 page, noted here as a V1 fact).
7. **"Alloy OS"** naming (vs Eventide OS / NewGen OS); "On Windows installations of Alloy OS" reads as if Windows is a mode of Alloy OS.
8. **Real-world check needed**: B&O-branded audio in Ford (Mach-E, F-150) is a Harman-licensed system; "Beosonic" is B&O's headphone-app EQ, not the Ford tuning name. Verify before reusing.
9. **"Handshaken over the OPPO networking tile's BT/USB negotiation"** — USB is the I/O tile's job; typo "negotiiation".
10. **HRTF loaded "from ZAM"** — Atom phones (LPDDR6X) and maybe Core 500 have no ZAM.
11. **Power**: 412 mW peak vs TE 210 mW + "118 mW typical"; fine but the 118 vs 412 relationship is never stated.
12. **Analog**: >125 dB SNR and 200 mW headphone drive from an in-package die is aggressive for noise; the "No External Codec" stance means amp/DAC live in a noisy SoC package.

## 7. Derived
- 64 src × 32 rays × 3 bounces = 6,144 paths/block ✓; ÷ 2.67 ms = 2.30 M paths/s; 96 M steps/s ⇒ ~42 traversal steps/path.
- 2.1 B transistors / 18 mm² = 117 MTr/mm² on 14A-E (real N3-class is ~150–200 logic-only; plausible for mixed analog).
- HRTF 720×2×256×3 B = 1.106 MB ✓.
- Catalog render box 5.2×4.2×1.96 = 42.8 mm² vs stated 18 mm² (tile-sizes calls it a "legible floor").

## 8. Open questions
1. One API brand (Sonica vs "Intel × B&O Sound API")?
2. Where does GNA physically live relative to Klangkerne?
3. Does SoRT share the GPU BVH or use its own .ablx BLAS (or both: .ablx built from the GPU BLAS)?
4. Keep in-package analog output (DAC/amp) or move analog to a companion?
5. Rename the SoRT bond (ASSI 2.0 hybrid bond) vs FOveros 2.0 photonic?


## Web-check addendum (Dec 15 night), with a correction to §6.8
- **B&O in Ford is Harman-licensed** (confirmed). Harman bought B&O's automotive business in 2015 and paid "for an exclusive licence for Harman to use the Bang & Olufsen and B&O Play brands" ([What Hi-Fi](https://www.whathifi.com/news/ford-and-harman-team-bo-play-in-car-sound-systems)).
- **Correction: "Beosonic" IS a Ford feature.** Ford's media centre describes it as a feature of the B&O Sound System in Ford cars that "enables drivers and passengers to adjust the sound exactly as they want with one touch", with Bright/Energetic/Relaxed/Warm moods, on EcoSport, Fiesta, Focus, Kuga and Puma ([Ford Media Center, 2021](https://media.ford.com/content/fordmedia/feu/en/news/2021/04/07/ford-and-b-o-beosonic-put-perfect-sound-at-your-fingertips-.html)). V1's use of the name in a Ford context is backed. My earlier note that it was only a headphone-app EQ was wrong.
