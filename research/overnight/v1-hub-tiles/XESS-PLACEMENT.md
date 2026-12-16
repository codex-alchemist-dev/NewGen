# XeSS 5.0: HNPU, XMX5 or both, against real upscalers (Round 57, reference only)

Research only, not V2. Covers OPEN-QUESTIONS #24. Web-checked. Nothing is ruled; Francis decides. V1 quotes come from [dossier 01](dossiers/01-HNPU.md) and [dossier 18](dossiers/18-Hub-Remaining-Sections.md).

## What V1 says (verbatim)
- HNPU hub card: "Handles Copilot+ AI features, real-time XeSS 5.0, LLM inference…"
- HNPU tile: the HNPU runs the upscaling network "while the Elementalist handles pixel rasterization… freeing GPU XMX5 matrix units". Frame cost "~0.5–1.2 ms per frame (independent of GPU load)".
- Hub XeSS card: "Acceleration: HNPU XMX5 units". XMX5 is the GPU's matrix unit, so this mixes the two engines.
- Xe-MFG 2.0: "AI engine HNPU + Xe5 XMX5".

## Real practice (web-checked)

| Upscaler | Where it runs | Source |
|---|---|---|
| **Intel XeSS** | GPU: **XMX** matrix units on Arc, with a **DP4a** fallback (and INT24) on other GPUs. | PC Gamer |
| NVIDIA DLSS / AMD FSR 4 | GPU tensor / AI units (FSR 4 needs RDNA 4's ML hardware). | TechSpot (FSR 4) |
| **Microsoft Auto SR** | **NPU.** "Auto SR sidesteps this limit by running larger models on the NPU in parallel with the GPU … essentially no frame time overhead … in exchange for a frame of latency. GPU-based super resolution can't do this." It started on Snapdragon X Copilot+ PCs (2024), and the 2026 preview covers the **ROG Xbox Ally X** (Ryzen AI Z2 Extreme). | Microsoft DirectX blog (Jun 2024, Apr 2026) |

## What it shows

1. **V1's HNPU XeSS has an exact real precedent.** Microsoft Auto SR runs super resolution on the NPU, in parallel with the GPU, with no frame-time cost. V1's "independent of GPU load" and "freeing GPU XMX5" are the same idea. The cost Microsoft names is **one frame of latency**, which V1 does not mention.
2. **The precedent ships on ROG hardware** (Xbox Ally X, 2026). ASUS/ROG is a NewGen member, which gives a natural lineage line.
3. **Real XeSS is GPU-only (XMX or DP4a).** HNPU XeSS is the NewGen step: a GPU-quality temporal upscaler on the NPU, which no real upscaler does yet. Auto SR is a post-process without in-game motion vectors.
4. **"HNPU XMX5 units" is a naming slip.** The two engines are separate. A consistent reading is that the HNPU runs the upscaler and the XMX5 units are freed for other work. Alternatively, XMX5 runs it when the HNPU is busy or gated.
5. **Latency trade-off.** At 240 fps one frame is 4.17 ms, so the 0.5–1.2 ms HNPU pass plus one frame of pipelining adds about 4–5 ms. That is fine for most play and matters for esports. A "low-latency mode" on XMX5 is the natural complement.
6. **SRAM fit** (dossier 01 note 5): the model is quoted at "~32–48 MB" against a 32 MB scratchpad. Only the 32 MB end fits; Kache can hold the rest.

## Options for Francis (none chosen)
- **A. HNPU primary, XMX5 fallback:** HNPU by default (frees the GPU, one frame of latency). XMX5 in a low-latency mode, or when the HNPU is busy or gated.
- **B. HNPU only** (tile reading). The hub line becomes "Acceleration: HNPU".
- **C. Split:** the HNPU upscales and XMX5 runs frame generation (matches "HNPU + Xe5 XMX5" for MFG).
- **Lineage line (optional):** "Builds on Microsoft Auto SR (NPU super resolution, shipping on ROG Xbox Ally X) and Intel XeSS (XMX)."

## Sources
- [Microsoft DirectX blog: Auto SR (Jun 2024)](https://devblogs.microsoft.com/directx/autosr)
- [Microsoft DirectX blog: Auto SR preview, NPU in parallel with the GPU, ROG Xbox Ally X (Apr 2026)](https://devblogs.microsoft.com/directx/autosrpreview/)
- [PC Gamer: XeSS XMX vs DP4a and INT24 fallbacks](https://pcgamer.com/intel-xess-5700g-performance)
- [TechSpot: RDNA 4 and FSR 4](https://www.techspot.com/news/106978-closer-look-amd-rdna-4-fsr-4-upscaling.html)
