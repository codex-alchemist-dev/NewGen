# RTU5 (V2) — all six cards kept, Dec 15 2026

- **BVH8 + oriented bounding boxes (grounded).** Replaces V1's BVH4 (RDNA 4 precedent).
- **V1 factual fix:** V1 says BVH4 is "instead of the industry-standard two". Wrong: Intel Xe2 already uses 6-wide nodes and RDNA 4 uses BVH8.
- **4 RTUs per Xe5 core, 1 per 4 XVEs.** Each does 36 box + 4 triangle tests per clock (2× Xe2 per RTU). Speculative on area.
- **Cluster-geometry RT engines, tied to Feingeometrie** (Blackwell Mega Geometry / DXR 2.0 class).
- **Opacity micromaps, built on Xe3 STOC** (NVIDIA OMM in DXR 1.2).
- **Swept-sphere primitives** for hair and fur (Blackwell LSS precedent).
- **Treelet prefetching** (MICRO 2023 research, simulated).
- **Hierarchical Search Unit** — RTU5 traversal generalized to kNN, physics broad-phase, AI spatial queries (MICRO 2024 research, speculative).
- V1 features carried forward unless cut: hardware ReSTIR, stereo BVH, SBP/KPA/PHR, Photonic Ray Mesh, fixed resolvers.
- RTU5 (Dec 15, Rubin pass): + ray/hit sorting unit, 8 triangle tests/clk (36 box + 8 tri), NRC + path guiding on XMX5. See rubin-compare.md.
