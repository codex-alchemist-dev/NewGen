# Extend ledger: every Extend opening, ranked, with V2 status

Research only, not V2. **Extend** means V1's own numbers or a real baseline support a bigger or cleaner pitch than the page makes. Ranking: **A** = a free win (the true number is already bigger); **B** = add a missing basis (a number with no derivation, or a claim with no number); **C** = re-anchor to a real baseline; **D** = raise a weak number.

**V2 status** comes from the project's Elementalist V2 memory note and the coordinator's relays. The v2-docs branch was **not read**: auto mode blocked the fetch, consistent with the no-V2 rule. "Settled in V2" = Francis already decided it there. "Open in V2" = listed there as awaiting Francis. "—" = no V2 thread covers it (the Druid/2DKR/XeSS and TD V2 threads were deleted Dec 16).

| # | Rank | Opening | Source | V2 status |
|---|---|---|---|---|
| 1 | A | TD "372 cores" → 376, the generator's own count | td-story | — |
| 2 | A | Elementalist "512 vs 256 shaders": real Xe2 is 128, so the step is 4× (+300%) | gpu/08 | Settled in V2 (Xe2 = 128 recorded) |
| 3 | A | UHP "+67% peak clock" vs real PTL 5.1 GHz: V8 gives +96% | cpu/09 | Partly: V2 Solar Eclipse max turbo 6.5 GHz (Francis) |
| 4 | A | DP "fastest sustained single thread in the lineup" (1.41× vs 1.39×) | cpu/09 | — |
| 5 | A | Core 500 "2 cores present" → "up to 9 cores" | gpu/08 | — |
| 6 | A | Druid PPW: the badge says +58%, the chart draws 2.56×. Both fit as two operating points (gpu/10) | gpu/08, gpu/10 | — |
| 7 | B | TD +48% PPW / 97% retention / −34% throttling need a one-line basis each. Bases drafted in td-impact-bases.md | td-story, td-impact-bases | — |
| 8 | B | SPE AVX-512: no FLOPS figure (per tile, per X9). Numbers now in cpu/10 (X9 16.6–66.4 TFLOPS FP32) | cpu/09, cpu/10 | — |
| 9 | B | 67,830 TOPS / "+340%" / "2× vs XMX2 or XMX4E": state precision and sparsity (GD-8/9) | gpu-backing-routes, gpu/09 | **Open in V2** (XMX5 TOPS basis; FP4 vs INT4 headline, awaiting Francis) |
| 10 | B | Photonic Ray Mesh: state the ray-packet size and cross-tile ray rate. Basis drafted: ~1.2 Trays/s, ~1 in 5 rays (§1a) | gpu-backing-routes | — |
| 11 | B | 26.8× RT: state a ×4 scaling efficiency | gpu-backing-routes | — |
| 12 | B | LPE "+22% IPC": name one cause | cpu/09 | Partly: V2 06E is IPC-focused (+22% = Darkmont 06E vs 18A route) |
| 13 | C | RTU "BVH4 instead of the industry-standard two": real Xe2 is 6-wide | gpu/08 | Settled in V2 (BVH8 + oriented boxes) |
| 14 | C | Xe-MFG 2.0 "4×": real XeSS 3 already ships 4× | gpu/08, gpu/04 | Partly: V2 frame gen = extrapolation + interpolation; the XeSS thread was deleted |
| 15 | C | Druid "first HW RT on LP iGPUs": re-pitch as "first at a 3 W floor" | gpu/08 | — |
| 16 | C | Ford V8 firing order: use the real Coyote 1-5-4-8-6-3-7-2 | td-story | — |
| 17 | C | UHE "+52% ST" vs chart parity at ~4.8 W | cpu/09 | — |
| 18 | C | Tier names ("rivals 5090"): FP32 1.2–1.3×, fill ~0.3× on small cards | gpu/08 | — |
| 19 | C | "powered by HNPU XMX5": name one owner | gpu/08 | — |
| 20 | C | Naming: bare X, Core Ultra HKX, foldable HF vs P7, V8 on 34 locked SKUs | naming-story | — |
| 21 | D | Elementalist L1 192 KB < real Xe2 256 KB | gpu/09 SW-1 | **Settled in V2** (1 MB L1/SLM per core) |
| 22 | D | 4-tile GPU bisection 3.2 TB/s (~6% of 56 TB/s fabric; B200 10 TB/s) | gpu-backing-routes | Settled in V2 (~16 TB/s bisection, all-photonic) |
| 23 | D | 2DKR output 8K60 vs the platform's 16K@1200 | gpu/08 | — (2DKR thread deleted) |
| 24 | D | 2DKR tile ~4 mm² stated vs 72 mm² drawn; the small size is the pitch | gpu/08 | Partly: V2 floorplan sized 2DKR ~10 mm² (proposed) |
| 25 | D | E1080 SKU boost (2.30/2.45) vs lineup 2.5–3.3 | gpu/07 | Settled in V2 (clock spec sheet: base 2.5, turbo, max 4.0, TVB, V8) |
| 26 | D | SPE L2 0.22 MB/core vs real Darkmont ~1 MB (CC-1) | cpu/11 | — |
| 27 | D | LPE L2 1 MB/4-core vs real PTL LP-E 4 MB (CC-2) | cpu/11 | — |
| 28 | B | X9 flagship-laptop GPU at 176 W whole-package = 0.68× a real 18" flagship's ~261 W CPU+GPU (E-TS-a) | power/tdp-vs-chassis | — |
| 29 | C | I9 130 W whole-package turbo < a CPU-only 275HX's 160 W (E-TS-b) | power/tdp-vs-chassis | — |
| 30 | B | Photonic inside the package in the year Feynman brings co-packaged optics between packages (E-LS-a) | skus/launch-landscape-2028 | Partly: V2 FOveros all-photonic ~1 Pbps |
| 31 | C | Five core classes while Intel's 2028 Titan Lake merges to one Unified Core (E-LS-b, leak) | skus/launch-landscape-2028 | — |
| 32 | A | X9 MT ~28k CB24-eq ≈ 3× a 96-core Threadripper PRO 9995WX in a laptop package; U9 ~1.9× M5 Pro (SM-3) | cpu/12 | — |
| 33 | D | One sentence on "slot digit = suffix slot", or rank by number inside each series (E-NC-a); give XL its own letter (E-NC-b) | skus/name-consistency-check | — |
| 34 | B | "A phone with RTX 5050 Laptop FP32" (A9, 13.4 TFLOPS, 3 W) (E-GX-a) | gpu/14 | — |
| 35 | C | Entry U3-535HX ($540) ≈ 7× a 5090 Laptop *peak* FP32; state the mode (E-GX-b, GX-2) | gpu/14 | — |
| 36 | C | Stream count scaled by BionzXR cores (E-MV-a) | media/media-display-vs-real | — |
| 37 | B | "8K120 on a phone, two years after the first 8K60 phone" (E-MV-b) | media/media-display-vs-real | — |
| 38 | C | IPU ≥320 MP on flagships (E-MV-c) | media/media-display-vs-real | — |
| 39 | B | Wi-Fi 8 + Bluetooth 6.3/7-class on Killer S1 SKUs (E-CN-a, with missing-tiles C9) | skus/connectivity-vs-real | — |
| 40 | C | "5G-Advanced + NTN satellite" on phones (E-CN-b) | skus/connectivity-vs-real | — |
| 41 | D | Gen6 NVMe 28 GB/s (real Gen6 rate) instead of 24 (E-SIO-a) | skus/storage-io-per-sku | — |
| 42 | A | Core Ultra HKX: V1's legend already defines "HKX = Unlocked mobile with higher end GPU"; the model's gpuHigh would give a U9 HKX one E1080 + Unleashed (halo laptop below Xeon) | decisions/Q5 | — |
| 43 | B | Spec sheets per AFFINITY context (battery / adapter / dock), using V1's own per-profile E1080 tile counts | decisions/Q2 | — |
| 44 | B | Killer S1 features (AI LinkBoost, gaming latency, dual-chip band segregation) framed as Wi-Fi 8 "Ultra High Reliability" goals | decisions/Q9 | — |
| 45 | C | V4/V6 firing sequences on 4/6-UHP parts (a twin on 2-UHP U3), keeping the Ford engine lineage below 8 UHP | decisions/Q8 | — |
| 46 | C | Two foldables: P7 (7-core, family page) + P9-599HF (9-core, model) | decisions/Q7 | — |
| 47 | B | NPU headline with precision: "256 TOPS INT2 / 180 INT4" | decisions/R1 | — |
| 48 | C | i500 Wake on Voice on GNA (which i500 keeps) instead of LPNPU | decisions/Q4 | — |

**Count:** 48 openings (26–27 added 23:40Z; 28–41 added Dec 16 ~02:00–03:40Z; 42–48 from the decision briefs, ~07:30Z). 5 are settled in V2, 1 is open in V2 (awaiting Francis), 5 are partly touched, and 37 have no V2 coverage. The 17 uncovered ones are mostly CPU, TD, Druid, naming and family items. They are ready for the threads Francis starts next.
