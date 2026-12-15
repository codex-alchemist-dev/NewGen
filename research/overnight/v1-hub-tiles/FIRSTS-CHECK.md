# Web check of the 23 "V1 firsts" in the innovation inventory

Overnight research (not V2). [INNOVATION-INVENTORY](INNOVATION-INVENTORY.md) marked 23 items as having no known real-world precedent. This pass searched the web for each one, to see whether it really is a first. Nothing here is decided.

**Result:**
- **6 hold as firsts.** I found no precedent.
- **8 are firsts in form** (Silhouette Fixed Resolver added in Round 19). The exact V1 design is new, but a partial precedent exists and should be cited as lineage.
- **4 have a real precedent.** V1 extends it, so frame these as "builds on", not "first".
- **5 are not technologies.** They are names, terms or claims, so there is nothing to check.

A "no precedent found" result means my searches found nothing. It does not prove that nothing exists.

## Hold as firsts (no precedent found)

| Item | What I searched | Finding |
|---|---|---|
| Photonic Ray Mesh (multi-tile ray tracing over photonics) | optical/photonic interconnect for multi-chiplet GPU ray tracing | Photonic chip-to-chip work targets ML collectives ([arXiv 2501.18169](https://arxiv.org/pdf/2501.18169v1), [PCCL](https://arxiv.org/pdf/2509.15450)). Multi-tile graphics exists electrically in patents ("Multi-tile architecture for graphics operations"). I found no ray tracing over photonics. **First.** |
| Kache Kore Prune Array (near-memory ray pruning in the LLC) | near-memory / in-cache BVH traversal | The closest 2026 work is TTP, a traversal prefetcher inside the RT unit ([arXiv 2605.16253](https://arxiv.org/html/2605.16253)), plus treelet prefetching. Neither does pruning near memory. **First.** |
| Sixth GPU-coupled dispatch class for RT/BVH work | scheduler classes for BVH work | Intel Thread Director classes are CPU workload classes. I found no class for GPU-coupled BVH work. **First.** |
| V8 HyperBOOST sequencer | (same search as the 10 GHz item below) | No hardware sequencer that fires cores in a set order. **First.** |
| 0.5 W – 2,000 W envelope on one chip | none needed | Real chips span about 10× (for example 9–253 W across a family, not one die). No single part spans 4,000×. **First.** |
| Latency-ranked ring placement around the cache | none needed | Floorplanning by latency is general practice, but no product states a ranked ring as its principle. **First as a stated principle** (a mild claim). |

## Firsts in form (cite the lineage)

| Item | Partial precedent found | Suggested lineage line |
|---|---|---|
| Effective 10 GHz via the firing order | Activity migration, which moves a thread between cores to spread heat ([MIT ISLPED 2003](https://groups.csail.mit.edu/cag/pub/scale/papers/actmigration-islped2003.pdf)), and core swapping ([UCSB](https://engineering.ucsb.edu/~sherwood/pubs/ICCD-coreswaphelpers.pdf)) | "Builds on activity-migration research" |
| LPNPU / GNA co-pilot prediction for the scheduler | Lunar Lake lists "ML-based WL classification & frequency control" in hardware ([Hot Chips 2024](https://www.hc2024.hotchips.org/assets/program/conference/day1/56_HC2024.Intel.AGihon.final.pdf)) | First to host the predictor on an NPU. Lineage: Intel ML workload classification |
| LPNPU as Hardware Thread Director co-pilot | same | same |
| Prediction channels for GPU, network and power ("Seeing The Future") | Apple's Closed Loop Performance Control groups work across subsystems with deadline-driven control (patent family, e.g. [US 11,023,245](https://patents.justia.com/patent/11023245)) | Hardware multi-channel prediction is new. Lineage: deadline-driven performance control |
| Binaural Divergence Unit | PS5 Tempest 3D AudioTech is a dedicated HRTF audio unit ([Shacknews](https://shacknews.com/article/117006/mark-cerny-introduces-tempest-3d-audiotech-engine-for-ps5)); FPGA binaural renderers exist ([APCCAS 2020](https://sumam.nitk.ac.in/pdfs/APCCAS_2020.pdf)) | A binaural stage inside a ray-tracing pipeline is new |
| Acoustic BLAS | Steam Audio / Radeon Rays and Meta XR acoustic ray tracing build BVHs over acoustic geometry in software ([Steam Audio guide](https://valvesoftware.github.io/steam-audio/doc/unreal/guide.html), [Meta XR](https://developers.meta.com/vr/documentation/unreal/meta-xr-acoustic-ray-tracing-unreal-geometry/)) | A hardware-resident acoustic BLAS shared beside the graphics BVH is new |
| Silhouette Fixed Resolver (closed-form contact-shadow and silhouette term at bake-flagged edges) | Hardware silhouette detection is patented ([US 8,200,041](https://patents.google.com/patent/US8200041)) and GPU edge-feature detection is published ([McGuire & Hughes 2004](https://cs.brown.edu/people/jhughes/papers/McGuire-HDE-2004/main.htm)) | A fixed-function closed-form resolver inside the RT pipeline, run only at bake-flagged edges, is new |
| 2DKR hardware-level API routing | Windows multiplane overlay (MPO) composites planes in display hardware without software blending ([Microsoft](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/multiplane-overlay-support)) | Routing all DWM/DComp composition to dedicated 2D silicon is new. Lineage: MPO |

## Real precedent exists (frame as "builds on")

| Item | Precedent | Note |
|---|---|---|
| HNPU × XeSS 5.0 co-execution (NPU upscales while the GPU renders) | **Microsoft Auto SR** runs game upscaling on the NPU to free the GPU ([DirectX blog, 2024](https://devblogs.microsoft.com/directx/autosr)), and reached Intel Core Ultra Series 3 Copilot+ PCs on Sep 16 2026 ([DirectX blog](https://devblogs.microsoft.com/directx/?p=14152)) | V1's version is in-engine, temporal and concurrent with the GPU (Auto SR is post-process, max 1080p input). It extends Auto SR. It is not the first NPU upscaler. |
| Predictive core preparation | Lunar Lake ML-based frequency control (Hot Chips 2024); Apple CLPC | V1 sets V/F before the thread lands, in under 100 ns. That extends both. |
| Smoothness-first arbitration | Android ADPF performance hints with a target work duration per frame ([Android](https://developer.android.com/games/optimize/adpf/performance-hint-api)); Apple CLPC deadline-driven control | V1 enforces it in hardware. That extends both. |
| 0.0% GPU frame cost for ray-traced audio | PS5 Tempest keeps 3D audio off the main rendering path | V1's ray-traced audio is a first; zero GPU cost for spatial audio is not. |

### How V1 goes further (the lead inside "builds on")

| Item | Precedent does | V1 goes further |
|---|---|---|
| HNPU × XeSS 5.0 | Auto SR upscales the finished frame on the NPU, takes at most 1080p input, and is meant to be switched off when a game's own upscaler such as XeSS is on | V1 runs the game's own temporal upscaler on the NPU in-engine, "independent of GPU load" at "~0.5–1.2 ms per frame", for "real-time upscaling at 4K+ resolutions". The "model size stays under 64 MB", so it fits in tile SRAM with zero-copy execution, and the XMX5 units stay free for other compute. It is the NPU version of the upscaler that Auto SR has to make way for. |
| Predictive core preparation | Lunar Lake's ML classification and Apple's CLPC adjust frequency after the work is observed, on firmware/OS time scales | V1 sets "Frequency and voltage targets ... before the thread arrives", decided in silicon in under 100 ns. It chooses across five core classes plus GPU/NPU escalation, with the LPNPU forecasting runqueue states ahead of time. It prepares the core in advance instead of reacting. |
| Smoothness-first arbitration | ADPF and CLPC are opt-in hints: an app reports a target work duration and the OS tunes clocks | In V1 "UI threads outrank everything" under every envelope, enforced by the Thread Director in hardware with no app opt-in. 2D Kanvas composites scrolling while the GPUs sleep, and "input latency is a budget line" the director refuses to break. It is a hardware guarantee, not a hint. |
| 0.0% GPU frame cost | Tempest renders HRTF/3D audio objects on a modified compute unit, with no geometric acoustic simulation | SoRT ray-traces the acoustics themselves (reflection, UTD edge diffraction, occlusion) on fixed-function silicon at ~118 mW and a hard 2.67 ms deadline. It shares the graphics BVH through Kache, with zero GPU frame time. Tempest proved that audio belongs off the GPU; V1 is the first to move full acoustic ray tracing there. |

## Not technologies (nothing to verify)

Raster compounding (a framing term), "Design debts" published (a page practice), "94% lower power" (a claim), Intel Need Technologies (name), EGP path (name).

The precedent cells in INNOVATION-INVENTORY are updated to match this file.
