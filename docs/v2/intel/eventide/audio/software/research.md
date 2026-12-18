# Research: real precedent for the software items

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `../sort/round-10-lut.md`). V1 audit: `../software/V1-AUDIT.md`.


| Topic | Precedent | Used for | Source |
|---|---|---|---|
| Open-source game acoustics | Steam Audio, all SDK source under Apache 2.0 (Feb 2024) | Sonoral as open model; H4 | https://news.slashdot.org/story/24/02/20/2122208/valve-makes-all-steam-audio-sdk-source-code-available-under-apache-20-license · https://valvesoftware.github.io/steam-audio |
| GPU acoustic compute, open source | AMD TrueAudio Next (2016, GPUOpen) | H4 | https://gpuopen.com/download/TAN_whitepaper_2016.pdf |
| Vendor acoustic path tracing | NVIDIA VRWorks Audio | context | https://developer.nvidia.com/vrworks-audio-sdk-depth |
| Precomputed wave acoustics as parameters | Microsoft Project Acoustics / Triton (perceptual parameters baked per probe) | Horizon Tail's two-number tail; zone priors | https://www.microsoft.com/en-us/research/project/project-triton/ · https://learn.microsoft.com/en-gb/gaming/acoustics/what-is-acoustics |
| Fitting acoustics from recordings | Wang et al., "Hearing Anything Anywhere", CVPR 2024 (Stanford + Sony AI), ~12 RIRs | H1 | https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_Hearing_Anything_Anywhere_CVPR_2024_paper.pdf |
| Differentiable acoustics | Differentiable Acoustic Radiance Transfer (2025); Differentiable Room Acoustic Rendering with Multi-View Vision Priors (2025) | H1 | https://arxiv.org/html/2509.15946v1 · https://arxiv.org/pdf/2504.21847 |
| Loader, layers, conformance | Vulkan loader, validation layers, Vulkan CTS | X21, X33, CTS 1.3 | https://docs.vulkan.org/guide/latest/vulkan_cts.html · https://www.khronos.org/vulkan/adopters/ |
| Capture and replay | RenderDoc (MIT) | H2 | https://en.wikipedia.org/wiki/RenderDoc |
| Sound visualisation for accessibility | Fortnite "Visualize Sound Effects" | H5 | https://www.epicgames.com/help/en-US/fortnite-battle-royale-c-202300000001636/gameplay-c-202300000001721/are-there-any-accessibility-settings-for-fortnite-a202300000015585 |
| Ear-photo HRTF personalisation | Sony Headphones Connect "Analyze ear shape" for 360 Reality Audio | H10 | https://www.sony.ca/en/electronics/support/articles/00233341 |
| Carried from earlier rounds | SOFA = AES69; Atmos 128 objects (PC); DTS:X 32; MPEG-H levels; Sony 360RA 10/16/24 objects; ISO 3382-1 JNDs; ISO 9613-1; Woodworth ITD; UTD (Kouyoumjian–Pathak); BTM | X13/X17/X18/X24, CTS | see `../acoustx-round-4.md`, `../acoustx-round-11.md` |
