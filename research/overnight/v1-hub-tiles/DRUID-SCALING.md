# Druid lineup: FP32 per watt vs real Intel iGPUs (reference only)

This is overnight research, not V2. It uses V1's figures from [lineup-druid](fact-sheets/lineup-druid.md). Nothing here is a decision.

## V1 Druid (from V1)

| Model | Xe4E cores | Shaders | Boost | TDP | FP32 (shaders × 2 × boost) | TFLOPS/W at max TDP | W per core |
|---|---|---|---|---|---|---|---|
| **D390** | 14 | 3,584 (256 per core) | 2.4 GHz | 3–22 W | **17.2 TFLOPS** | **0.78** | 1.57 |
| D380 | 10 | 2,560 | not stated | 2–15 W | — | — | 1.5 |
| D310 | 6 | 1,536 | not stated | 1–8 W | — | — | 1.33 |

## Real Intel iGPUs (web-checked)
- **Arc 140V (Lunar Lake, Xe2):** 8 cores × 128 ALUs, up to 2,050 MHz, so about **4.2 TFLOPS**. Lunar Lake draws about 20–30 W, and up to about half of that can go to the iGPU ([Notebookcheck](https://www.notebookcheck.net/Intel-Arc-Graphics-140V-Benchmarks-and-Specs.854991.0.html)). That gives about 0.28–0.42 TFLOPS/W at about 10–15 W, or about 1.3–1.9 W per core.
- **Arc B390 (Panther Lake, Xe3):** 12 cores (2 render slices × 6), measured at 2.5 GHz, so about **7.7 TFLOPS** at 128 ALUs per core. The GT draws about **38–40 W** at max performance ([Notebookcheck](https://www.notebookcheck.net/Intel-Panther-Lake-Arc-B390-performance-and-efficiency-analysis-Intel-s-new-iGPU-trades-blows-with-the-Nvidia-GeForce-RTX-4050.1212582.0.html)). That gives about **0.19–0.20 TFLOPS/W** at max, or about 3.2 W per core. Its gaming efficiency is best at 20 W (0.768 fps/W in Cyberpunk).

## Findings (reference only)
1. **D390 is about 4× B390 in peak FP32 per watt** (0.78 vs 0.19–0.20). The decided node energy factors predict most of that: 06E's 0.1 against N3-class 0.33 is about 3.3×. V1's TFLOPS and TDP are consistent with the node story.
2. **V1's own "+58% PPW vs B390" is therefore modest next to V1's own numbers.** Those numbers imply about 4× on FP32. Either the +58% is a game-fps-per-watt claim (fps doesn't scale with TFLOPS), or D390 doesn't hold 2.4 GHz at 22 W. Both readings are plausible. A note saying what the +58% measures would let the two coexist, and that is for Francis.
3. **Per-core power is right in the real range.** D390 at 1.57 W per core sits between Lunar Lake (about 1.3–1.9) and Panther Lake (about 3.2) at full load, with each Xe4E core twice as wide (256 shaders). Wider cores at similar watts is what the 06E efficiency node is for.
4. **"RTX 5060M equivalent" at 22 W** is the boldest Druid line. Laptop RTX 5060 parts run at far higher TGPs (not fetched tonight). In FP32, 17.2 TFLOPS is in that class, so the claim holds on throughput. It is the watts that make it a showcase line, consistent with V1's efficiency-node framing.
5. D380 and D310 don't state boost clocks, so their TFLOPS can't be derived. Their per-core watts (1.33–1.5) are in line with D390.

Nothing new for OPEN-QUESTIONS beyond a small label note: what "+58% PPW" measures.
