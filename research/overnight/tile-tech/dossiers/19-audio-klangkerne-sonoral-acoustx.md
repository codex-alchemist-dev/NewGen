# 19 · Audio: Klangkerne, Sonoral (SoRT), AcoustX

## V1 baseline (from the main-branch pages, verbatim where it matters)
- **Klangkerne**: base die 18 mm² on 14A-E. SoRT die 7.2 mm² on 04A, hybrid-bonded through FOveros 2.0 at 0.4 µm pitch.
  - Power: 412 mW peak, 31 mW raw mode, 1.8 mW idle, 4 power domains.
  - Tiefton: FEM-baked modal correction below the 180 Hz crossover, 48 biquads, 0.9 mW.
  - Hallraum output stage: signed transducer profiles, 1,024-tap FIR, 720-direction HRTF.
  - Output specs: >125 dB, <10 ms end to end, 200 mW @ 32 Ω.
  - Beosonic axes; Atmos / DTS:X; Sonica, AcoustX and WASAPI APIs.
- **Sonoral / SoRT**: "Five blocks. One deadline." The deadline is 2.67 ms (128 smp @ 48 kHz).
  - Blocks: TE at 96M ray-steps/s and 210 mW, DU at 2.4M UTD/s, BDU, IRA, 8 KB material LUT.
  - Seven fixed resolvers. Clusters 1, 2 or 4 by tier, "feature-uniform · quantity-scaled".
  - The acoustic BLAS lives in Kache (9 ns), 14–60 MB per scene. HRTF profile is 1.1 MB.
  - Benchmark: 118 mW, 6.4 ms, 0.0% fps.
  - V1 explicitly considered and rejected the counter-argument of using the idle iGPU's RTU. **Do not re-propose.**
- **V1's own "Design Debts"** (these are the honest openings):
  1. Geometric acoustics fails below ~200 Hz. Tiefton is a bake.
  2. The acoustic BLAS is a bake-time cost. Destruction beyond TLAS refit leaves stale proxies.
  3. HRTF individualization ceiling: front/back confusion. A photogrammetry delta layer already exists as the mitigation.
- **AcoustX v1.2**: listener.h (native) and compat.h (source-out shim). Compat is −94% power; native adds +9%. "Absence of a caller is the power switch."

## Research scan
- **Learned acoustic scattering fields for highly dynamic scenes** (UMD GAMMA lab): neural scattering for objects that move or deform. https://www.cs.umd.edu/content/learning-acoustic-scattering-fields-highly-dynamic-interactive-sound-propagation
- **Deep learning for personalized binaural audio**, survey 2025: https://arxiv.org/html/2509.00400v1
  - Real-world precedent: Apple Personalized Spatial Audio (TrueDepth ear scan) and Sony 360RA ear photos.
  - US patents on optical HRTF capture: 11778403, 12096200.
- **Precedents for wave-based room acoustics:**
  - Microsoft Project Acoustics / Triton: baked wave simulation.
  - Adaptive Rectangular Decomposition (Raghuvanshi).
  - GPU FDTD solvers.
  - Recent arXiv: 2510.24279, 2602.06937, 2604.05545. Forum Acusticum 2026 paper: dael.euracoustics.org …/000716.pdf.
- **Head movement resolves front/back confusion:** Wallach 1940, Wightman & Kistler 1999. This is the classic result behind dynamic binaural.
- **Room calibration from a measured impulse response** (IR): Sonos Trueplay, Apple Room-Aware EQ.
- **Laptop crosstalk-cancelled binaural over speakers:** Apple MacBook spatial audio, BACCH filters (Choueiri).

## Speculation loops

### S1 · Wave Lane: live low-frequency wave solver (targets Debt 01 and Debt 02)
- **Idea:** a small fixed-function FDTD/ARD stencil engine on the SoRT die runs the room's sub-200 Hz field **live**, in a listener-centred window.
  - Tiefton stays as the static, baked fallback. The Wave Lane takes over when geometry changes (doors, destruction, moving vehicles).
- **Sizing** (sims/audio_wave_lane.py; 7 points/λ, CFL 0.95, 12 flop/cell, 0.8 pJ/flop, 0.05 pJ/B SRAM):

  | Band / window | Cells | GFLOP/s | State | Power |
  |---|---|---|---|---|
  | 200 Hz, 20×20×5 m | 136 k | 4.2 | 1.1 MB | ~4 mW |
  | **200 Hz, 30×30×10 m** | 612 k | 18.7 | 4.9 MB | **~17 mW** |
  | 250 Hz, 30×30×10 m | 1.2 M | 46 | 9.6 MB | ~41 mW |
  | 400 Hz, 30×30×10 m | 4.9 M | 300 | 39 MB | ~270 mW (too much; geometric rays already cover this band) |

- **Verdict: PROPOSED (strong).** (CACTI check C4: 4.9 MB local SRAM would take ~0.8–1.7 mm², 11–24% of the SoRT die, so streaming from Kache is the default.) The 200 Hz room window costs about 4% of Klangkerne's 412 mW peak.
  - State can stream from Kache at ~25 GB/s, so it needs little or no new local SRAM. That is consistent with V1's "one cache, one exception" rule.
  - Retires Debt 01 for dynamic scenes and shrinks Debt 02. Tiefton biquads become the output format the Wave Lane fits each block.
- **Based on:** FDTD/ARD room acoustics, and Project Acoustics (which bakes the same physics offline).

### S2 · Live Proxy: runtime acoustic re-decimation (Debt 02)
- **Idea:** when the GPU reports a destruction event, a voxel/SDF acoustic proxy is updated incrementally.
  - Proxy format: 0.25 m voxels with a 6-bit material index, which matches the existing LUT.
  - The TE gets a voxel-DDA traversal mode alongside BVH.
- **Why it works:** above ~1.4 kHz the wavelength is under 0.25 m, where fine geometry matters less to the energy response. Below that, the Wave Lane handles it.
- **Scale:** a 30 m window at 0.25 m is 576 k voxels, about 432 KB at 6 bits. That is trivial.
- **Verdict: PROPOSED (medium).** Needs an AcoustX v1.3 hook (`acxSceneNotifyDestruction`).

### S3 · Motion Cue: front/back disambiguation from head micro-motion (Debt 03)
- **Idea:** the BDU already re-forks per head pose, and the 6.4 ms motion-to-ear latency is below the ~30–60 ms threshold for dynamic-cue integration. Add a small listener-motion-coupled ITD-rate emphasis: a slight gain on dITD/dθ for sources near the cone of confusion.
- **Why:** humans resolve front/back confusion by how the cues change as the head turns, not by the static HRTF.
- **Verdict: PROPOSED as an option** (user-selectable, off for reference/studio).
  - Grounded in psychoacoustics. The size of the gain needs listening tests.
  - Complements the photogrammetry layer and does not replace it.

### S4 · Room Fit: measured-room calibration into .ablx (new, AR/real-room)
- **Idea:** play a chirp from the speakers, record it on the mic array, extract the room IR, then fit the 8-band absorption of a coarse room proxy. The result is a live .ablx of the real room.
- **Uses:**
  - Real-room-correct playback EQ.
  - Mixed-reality sources that sound like they are in your room.
  - The same fitted model feeds Tiefton.
- **Cost:** one IR measurement takes about 1 s. Fitting is a small least-squares problem (48 materials × 8 bands) and runs on LPNPU/CPU in well under a second.
- **Verdict: PROPOSED.** Real precedent: Trueplay and Room-Aware EQ.

### S5 · Sweet Spot Follow: head-tracked crosstalk cancellation on laptop speakers
- **Idea:** Hallraum gains a head-tracked crosstalk-cancellation filter stage, so full binaural rendering (UTD and BDU output) reaches the listener over the built-in speakers rather than only headphones.
  - Head position comes from the IPU (webcam pose), at ~1 mW on the always-on path.
- **Why:** BACCH and Apple's laptop spatial audio prove the effect. Head tracking removes the narrow sweet spot.
- **Verdict: PROPOSED (strong for the laptop SKUs).**

### Rejected in loop
- Sharing GPU RTUs: V1 already rejected it, for reasons on the record.
- A neural acoustic field replacing SoRT: it breaks "feature-uniform, deterministic" and needs per-scene training. At most it is a bake-time compression option for the BLAS, so it is not proposed.
- A higher Wave Lane band (400 Hz): costs ~270 mW, and geometric rays are already valid there.

## Open for Francis
- Whether the Wave Lane lives on the SoRT die (04A, area about +0.3–0.5 mm² of logic if state stays in Kache) or on the base die.
- Whether AcoustX v1.3 adds destruction and room-fit calls.
