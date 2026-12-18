# Big-idea round: Sonoral and AcoustX at their limit (software only)

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `../sort/round-10-lut.md`). V1 audit: `../software/V1-AUDIT.md`.


**Status: Proposed. Francis decides.** Every idea here is software: model, driver, tools or file formats. None of them needs new silicon. Each one runs on SoRT as it is, or on the developer's machine. Each item has: what it is, what it's based on, how it fits V1, what has to come true, and the API item it adds.

## H1. Fit-from-Sweep (X37): real rooms in, materials out
The bake tool can learn a room's materials from a recording. The developer plays a sine sweep in the real space (or a set space), records about 12 impulse responses on a phone or measurement mic, and Sonoral fits per-band absorption, scattering and transmission for every surface. A differentiable mode of `acx-ref` makes this possible: the same model that renders the IR is run backwards to the materials that explain it. The fitted materials land in the 32 custom slots (X12).
- **Based on:** "Hearing Anything Anywhere" (Wang et al., Stanford + Sony AI, CVPR 2024), which fits per-surface reflection responses and source directivity from ~12 RIRs. Also Differentiable Acoustic Radiance Transfer (arXiv 2509.15946, 2025).
- **V1 fit:** this extends the bake ("a bake-time cost"). Runtime is unchanged.
- **Has to come true:** gradients through specular and diffraction paths have to be stable in double precision. The fit runs on the bake machine only, so cost is minutes, not milliseconds.

## H2. AcoustX Capture (X32): RenderDoc for sound
When the user or developer turns capture on (it is off by default; see round-2.md §5), one hotkey records every AcoustX call for N blocks into an `.acxcap` file: poses, sources, portal states and commits. Replay is bit-exact, because Tier-Invariant mode (M8) makes the trace deterministic. The viewer answers "why can I hear this": it shows every path to a chosen source with its order, material hits, diffraction edges and dB contribution, block by block.
- **Size (computed):** at 64 moving sources × 12 B plus one 48 B pose per block, that's ~0.8 KB per block, or ~300 KB/s at 375 blocks/s. A 10,000-block capture (26.7 s) is ~8 MB. With all 1,024 sources moving it's ~12 KB per block (~4.6 MB/s).
- **Based on:** RenderDoc (MIT licence) and PIX frame capture for graphics.
- **V1 fit:** a loader layer, so it's absent unless turned on. That keeps "absence of a caller is the power switch".
- **Has to come true:** the capture must include the `.ablx` SHA-256 (X30) so replay uses the same bake.

## H3. AcoustX Validation Layer (X33)
This is an optional loader layer that checks every call. It catches:
- pose timestamps that go backwards
- sources outside every zone
- materials outside 0–1
- portals that join a zone to itself
- scenes that need a re-bake (X5) but are still committing
- occlusion callbacks that block the audio thread

Each message names the call and the rule.
- **Based on:** Vulkan validation layers (Khronos / LunarG).
- **V1 fit:** zero cost when not loaded. No call changes behaviour.

## H4. acx-portable (X34): one audio path on every machine
An open-source AcoustX implementation that runs Sonoral on CPU threads, or on a GPU compute queue, on machines that have no SoRT. A title ships one audio path everywhere. On Eventide the Sonoral ICD on SoRT is always used, and acx-portable never loads. It gets the "AcoustX Conformant" badge only on machines where it passes CTS 1.3, including the zero-miss deadline soak at the quantity it reports. Otherwise it's labelled "AcoustX Portable".
- **Based on:** Steam Audio (open-sourced under Apache 2.0, Feb 2024), AMD TrueAudio Next (open source, GPU), and Mesa's software Vulkan (lavapipe).
- **V1 fit:** "the specification exists so it will not be the last." V1's idle-iGPU counterargument is about Eventide tiers, and acx-portable never runs there, so it doesn't reopen that.
- **Has to come true:** the reported quantity has to be honest. The portable ICD reports what it can trace with zero misses, not a peak.

## H5. Sound Sight (X35): physically right sound visuals
Each block, the driver can emit a 8-byte arrival record per source: the direction the first audible energy arrives from (not the source's position), the path type (direct, reflected, diffracted or transmitted) and a level. A footstep behind a wall then shows as arriving through the doorway it actually comes through. The OS and titles can draw visual sound cues for deaf and hard-of-hearing players from this record.
- **Size:** 8 B × 1,024 sources = 8 KB per block. It arrives in the same block as the IR, like X26.
- **Based on:** Fortnite's "Visualize Sound Effects" and similar accessibility settings, which draw cues from source position rather than from the propagated path.
- **V1 fit:** the data already exists in the IR. This only exports it.
- **CTS:** family 14 (direction within 5° of acx-ref).

## H6. Fair Hearing (X36): the same footstep for every player
A competitive profile that builds on Tier-Invariant mode:
- a fixed reference HRTF (or each player's own, X17, chosen by the league)
- invariant budget
- identical occlusion and arrival records on every tier

A league server can re-run any disputed moment with `acx-ref` from an `.acxcap` (H2) and show exactly what each player could hear.
- **V1 fit:** "A title tuned against one tier behaves identically on every other. That determinism is the point." H6 turns that into a guarantee a tournament can audit.

## H7. Live Bake
In the editor, only the zones a designer touched are re-baked. The bake tool shows per-zone heat maps of RT60, clarity (C50) and leak checks a few seconds after an edit, with full-quality builds at the nightly bake. Timings for the tree build are SoRT's; decimation and edge flagging run on the developer's CPU (model M15).
- **Based on:** incremental lightmap baking in game editors.

## H8. Material Autofill
An open classifier maps an engine's existing render materials (names, PBR textures) to the 86 library materials, with a confidence score per surface. Low-confidence surfaces get flagged for the sound designer. H1 can then refine the presets that matter.
- **V1 fit:** feeds V1's "material assignment" bake step.

## H9. Sonoral Scenes
The CTS golden scenes, with their meshes, `.ablx` files, acx-ref IRs and measured real-room RIRs where they exist, are published as an open benchmark set. Researchers and other vendors can then test against the same rooms Intel does.
- **Based on:** Khronos CTS being public, and open graphics sample-scene sets.

## H10. Personal HRTF from ear photos (X38): a V1 feature
**This is V1, not a new idea.** V1 already has it: "Photogrammetry personalization (a delta layer over the base set, first-party tier)" (Sonoral, Design Debt 03) and "individualized HRTF slot" in the first-party transducer tier (Klangkerne, Hallraum). The steps below only describe the V1 feature in more detail, inside V1's first-party tier:
1. Two ear photos go through an on-device fit.
2. The fit outputs a delta layer over the base 720-direction set.
3. The result is saved as a SOFA file and imported through X17 as an opaque handle.

The photos never leave the device.
- **Based on:** Sony's 360 Reality Audio setup, where the Headphones Connect app analyses a photo of each ear. Sony is a NewGen member.
- **V1 fit:** the same mitigation V1 names; it is still "the mitigation, not a cure."
