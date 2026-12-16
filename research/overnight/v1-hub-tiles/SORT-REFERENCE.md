# SoRT sound ray tracing vs real audio-RT practice (Round 56, reference only)

Research only, not V2. Covers OPEN-QUESTIONS #38: does SoRT use the GPU BVH or its own BLAS, should analog output stay in the package, how many SoRT clusters each family gets, and how 4 × 7.2 mm² fits an 18 mm² base. Web-checked. Nothing is ruled; Francis decides. V1 quotes come from [dossier 12](dossiers/12-Klangkerne-SoRT.md).

## What V1 says (verbatim)
- "Ray traced. In silicon." SoRT is "a dedicated sound-ray-tracing die, stacked directly on top"; catalog: "the world's first shipping consumer sound-ray-tracing silicon".
- Hub: "118mW for what costs a CPU 1.8W"; "AcoustX … compat.h recompiles Steam-Audio-era titles at 94% lower power".
- SoRT "walks the same BVH the GPU uses for light". The same page also describes a separate .ablx acoustic BLAS at 250:1 decimation ("2.1 million triangles in. 8,400 out.").
- Traversal Engine: 96 M ray-steps/s at 210 mW peak; 6,144 ray-paths per 128-sample block within a 2.67 ms deadline.

## Real precedent (web-checked)

| Item | How it works | Source |
|---|---|---|
| **AMD TrueAudio Next** (2016) + Steam Audio | GPU audio convolution plus **Radeon Rays** ray tracing for acoustics. "CU Reservation" walls off a set of compute units from graphics so audio adds no graphics latency. | Tom's Hardware; AnandTech / PC Gamer (Steam Audio TAN support) |
| **NVIDIA VRWorks Audio** (Pascal, 2016) | A geometric-acoustics ray-tracing engine (NVIDIA Acoustic Raytracer, NVAR) on the GPU, which reuses the "geometry" the graphics driver already holds. | NVIDIA developer page |
| **Sony PS5 Tempest 3D AudioTech** (2020) | Dedicated audio hardware in a consumer SoC: "a modified compute unit built to be very close in design to the SPU in the PlayStation 3". It is HRTF/3D-audio DSP, not ray tracing. | Shacknews (Cerny's Road to PS5) |

## What it shows

1. **"World's first shipping consumer sound-ray-tracing silicon" holds.** Real audio RT runs on shared GPU compute (AMD, NVIDIA). Real dedicated audio silicon (PS5 Tempest) does 3D audio DSP but not ray tracing. A dedicated sound-RT die is new. It is a V1 strength with three clear "based on" lines: Radeon Rays/TrueAudio Next, VRWorks Audio and Tempest.
2. **The "0.0% frame cost" story fits real practice.** AMD's CU Reservation exists exactly because GPU audio RT steals graphics time. A separate die removes that cost entirely.
3. **BVH question.** Real practice splits two ways. NVIDIA reuses the graphics geometry; Steam Audio builds its own simplified acoustic scene. V1's two lines can both be true: the .ablx BLAS is **built from** the GPU's BLAS (250:1 decimated) and then walked by SoRT. "Walks the same BVH" would read as "builds from the same BVH".
4. **Arithmetic check:** 96 M ray-steps/s ÷ 2.30 M paths/s ≈ 42 steps per path. That is a sensible traversal depth for an 8,400-triangle BLAS (log₂ 8,400 ≈ 13 levels, plus several bounces), so the numbers close.
5. **4 × 7.2 mm² on 18 mm²** (the open part of #38): four SoRT dies total 28.8 mm², 1.6× the base. They can't all sit on top flat. They would have to be stacked (FOveros 2.0 allows unlimited stacking, per the V2 rules), or Xeon/Ultra would get a larger base die. This stays for Francis.
6. **Analog in-package** (>125 dB SNR, 200 mW headphone drive): no real precedent was web-checked tonight. Real PCs use separate codecs (Realtek, Cirrus), which is what "No External Codec" replaces. This remains a stretch claim and is left open.

## Options for Francis (none chosen)
- **BVH line:** A "builds its acoustic BLAS from the GPU's BVH" (both V1 lines true); B "its own acoustic BLAS" only; C "walks the GPU's BVH" only (drop .ablx).
- **SoRT count by family:** A one die everywhere; B 1 / 2 / 4 by family with taller stacks on Xeon; C a larger base die on Ultra and Xeon.
- **Lineage lines (optional):** "Builds on AMD TrueAudio Next / Radeon Rays, NVIDIA VRWorks Audio and Sony's Tempest engine". This also fits the Sony and B&O membership.

## Sources
- [Tom's Hardware: AMD TrueAudio Next, CU Reservation, Radeon Rays](https://www.tomshardware.com/news/trueaudio-next-physics-based-audio,32505.html)
- [AnandTech: AMD and Valve add TrueAudio Next to Steam Audio](https://www.anandtech.com/show/12407)
- [NVIDIA: VRWorks Audio SDK in depth (NVAR)](https://developer.nvidia.com/vrworks-audio-sdk-depth)
- [Shacknews: Mark Cerny introduces Tempest 3D AudioTech](https://shacknews.com/article/117006/mark-cerny-introduces-tempest-3d-audiotech-engine-for-ps5)
