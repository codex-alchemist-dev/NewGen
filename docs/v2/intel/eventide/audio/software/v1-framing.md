# V1 framing (read Dec 18 2026, verbatim)

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `../sort/round-10-lut.md`). V1 audit: `../software/V1-AUDIT.md`.


Sources: `Intel/Eventide/Technology/Sonoral/index.html`, `Technology/AcoustX/index.html`, `Tile/Klangkerne/index.html`, `scripts/eventide-glossary.js`, `assets/tile-catalog.js`, the Atom family pages `Family/Atom500`, `Family/AtomUltra500`, and the Atom SKU page `SKU/A3-533U`. Where a generated SKU page and its family page disagree, the family page wins (Francis, Dec 18).

## Sonoral page

- Eyebrow: "Intel Technology · Acoustic Compute"
- Identity: "Sonoral is Intel's implementation of AcoustX — the silicon, firmware and driver stack behind hardware acoustic ray tracing on Eventide. The relationship is exactly the one you already know: AcoustX is the open specification, Sonoral is the vendor implementation."
- "DXR is the spec; RTX is the machine." · "Same architecture of trust, applied to sound."
- Badges: "SoRT · Sound Ray Tracing", "AcoustX Conformant", "Intel 04A · 7.2 mm²", "Foveros 2.0 on Klangkerne", "Core 500 · Laptop · Xeon 500"
- Section heads: "Five blocks. One deadline." · "Seven resolvers. Zero shaders." · "One cache. One exception." · "The full table, on the record." · "What it can't do. Written down."
- "an impulse-response update is due every 2.67 ms, and it is never allowed to be late."
- "Scaling is feature-uniform and quantity-scaled: a handheld gets the same UTD diffraction and the same binaural math as a Xeon workstation — just fewer rays. A title tuned against one tier behaves identically on every other. That determinism is the point."
- "SoRT never arbitrates: its scheduling domain is the audio block, alone, always."
- Resolvers: Distance Attenuation, Doppler, Material Coefficient Fetch, UTD Edge Diffraction, Woodworth ITD / Head-Shadow ILD, Source Directivity, Ambisonic / HOA Encode. "every quantity below is closed-form or low-dimensional".
- Design debts: "01 Geometric acoustics fails below ~200 Hz" (Tiefton owns < 180 Hz) · "02 The acoustic BLAS is a bake-time cost" ("Fully dynamic geometry ... inherits stale acoustic proxies until the next bake") · "03 The HRTF individualization ceiling" ("Photogrammetry personalization (a delta layer over the base set, first-party tier) is the mitigation, not a cure").
- Methodology: "All four paths consume the same .ablx acoustic BLAS and the same source set."
- Counterargument: the idle-iGPU route "works. It ships nowhere": "deterministic cross-tier behavior" and "clock-domain mismatch".

## AcoustX page

- "Open Industry Specification · v1.2" · "The open, royalty-free API for hardware acoustic ray tracing."
- "AcoustX defines what acoustic propagation hardware must do — not how any vendor builds it. Titles link one binary, target one header pair, and run on any conformant implementation. Intel's Sonoral™ is the first; the specification exists so it will not be the last."
- Files: "acx.dll / libacx.so", "Royalty-free", "acoustx/listener.h", "acoustx/compat.h".
- "Two headers. One contract." · "listener.h ... listener-out" · "compat.h is the migration shim: source-out semantics matching the Steam-Audio-era model".
- "The split is principled, not promotional: everything listener-only exists downstream of the impulse response".
- Migration: "Recompile first. Believe later." 01 Recompile against compat.h · 02 Ship it ("Identical audible output to the software path at 94% lower power") · 03 Adopt listener.h per feature · 04 Full native ("+9% power over compat").
- "Zero watts, from the API's side of the fence" · "There is no 'AcoustX off' setting, because none is needed" · "Absence of a caller is the power switch."
- "the shim isn't a degraded mode, it's the same output for a twentieth of the power."
- Footer: "AcoustX Working Group · Specification v1.2".

## Klangkerne page (neighbour)

- "Sonica™ is Intel and Bang & Olufsen's hardware-direct audio runtime ... Spatial acoustics — ray-traced propagation, occlusion, binaural divergence — enters through AcoustX, which Sonica hosts natively."
- "Driver APIs: Sonica™ native · AcoustX · WASAPI / DirectSound adapter"
- "Sonoral™ · Intel's implementation" · "AcoustX · The open specification" · "The API the industry can keep".

## Glossary and tile catalog (neighbours)

- Glossary: **"Sonoral": "Intel's audio ray-tracing platform brand — the software/driver layer that programs the SoRT die."**
- Tile catalog (SoRT): "a hard 2.67ms real-time deadline (the Sonoral™ runtime's scheduling contract)" · **"Programmed by the Sonoral™ runtime and marketed under the AcoustX™ platform brand alongside Klangkerne."**

## Atom family pages (these win over SKU pages)

- Atom 500: "No Compute Tile, no Elementalist GPU, no Kache Kore" · "LPDDR6X primary memory — no ZAM, no DDR6"
- Atom Ultra 500: "No Compute Tile, no Elementalist GPU, no Kache Kore" · "LPDDR6X primary memory, higher capacity than Atom 500"
- Neither family page mentions Sonoral, AcoustX or SoRT. The family facts the software relies on (LPDDR6X, no ZAM, no Kache Kore) match the SKU page.

## Atom SKU page (A3-533U), generated; family page wins on conflict

- "LPDDR6X (on-package, soldered) — no ZAM, no Kache Kore on this line"
- SoRT Clusters "×2", "feature-uniform across tiers, ray budget quantity-scaled", 128 sources.

## What V1 says Sonoral is: the disagreement, and how V2 reads it

| V1 source | Says Sonoral is |
|---|---|
| Sonoral page, line 1 | "the silicon, firmware and driver stack" |
| Glossary | "the software/driver layer that programs the SoRT die" |
| Tile catalog | "the Sonoral™ runtime" that programs SoRT |
| Francis, Dec 18 | "the open sourced model" (software). SoRT is the hardware |

**Both sides, quoted, for Francis to decide (no recommendation):**
- V1 Sonoral page: "Sonoral is Intel's implementation of AcoustX — the silicon, firmware and driver stack behind hardware acoustic ray tracing on Eventide. … AcoustX is the open specification, Sonoral is the vendor implementation."
- V1 AcoustX page: "The open, royalty-free API for hardware acoustic ray tracing." · "Open Industry Specification · v1.2" · "AcoustX Working Group · Specification v1.2"
- Francis, Dec 18: "Sonoral and AcoustX can be a combined thread, but that's because they're just the open sourced model and intel-prioprietary (but open sourced) drivers for sound rt"

## Lineage (V1)

- Klangkerne, the tile Sonoral runs on, is "Intel × Bang & Olufsen": "Co-engineered between Intel's silicon teams and Bang & Olufsen's acoustic engineering groups in Copenhagen."
- B&O Beosonic 2D Sound Space (Warm, Energetic, Bright, Relaxed), B&O's Spatial Audio Engine (crosstalk correction) and B&O acoustic tuning; "The Ford × Bang & Olufsen × Intel Triangle".
- Driver stack: "Intel × B&O Sound API (native OS)" (hub) and Sonica, "Intel and Bang & Olufsen's hardware-direct audio runtime", which hosts AcoustX natively on Alloy OS.
- Signed transducer profiles from first-party devices: "Sony, Bang & Olufsen, OPPO, Asus".
- Framing lineage: "DXR is the spec; RTX is the machine." compat.h follows "the Steam-Audio-era model".

Full verbatim audit: [V1-AUDIT.md](V1-AUDIT.md).
