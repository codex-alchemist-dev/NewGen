# Every "first" / "fastest" / "ever" claim on the CPU, GPU, family and SKU pages, against real 2026 parts

Research only, not V2. Claims are verbatim from `verbatim/`. Marks: **Backed** (holds against real parts), **Backed with a reading** (holds under a stated definition), **Extend/Reword** (a real part already did it). Eventide's in-universe launch is Q2 2028 (SKU page "Launch Date").

| # | Claim (page, line) | Real-world check | Mark |
|---|---|---|---|
| F1 | "The fastest-clocking x86 core Intel has ever committed to silicon" (Solar Eclipse L7) | Real stock record is 6.2 GHz (i9-14900KS, R7); the OC record is 9,206 MHz (R23). V1 is 6.0 turbo / V8 10 GHz | **Backed** on V8 (plain turbo is 0.2 GHz under the 14900KS, cpu/09) |
| F2 | "reintroduces Hyper-Threading to Intel's P-core class" (Sunset Cove L7) | Intel removed SMT on client Lion Cove; real SMT returns with Coral Rapids in 2028 (R22) | **Backed**: same year as the real return; Eventide's Q2 2028 can claim it |
| F3 | "For the first time, the efficiency tier is performance-competitive with the prior generation's performance tier" (Lunar Eclipse L36) | Intel claimed **Skymont ≈ +2% IPC over Raptor Cove** (±10%) at 0.6× power ([Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/intel-unwraps-lunar-lake-architecture-up-to-68-ipc-gain-for-e-cores-16-ipc-gain-for-p-cores/3)), R30. On IPC, a real E-core already reached the prior P-core | **Backed with a reading**: it holds for full ST performance (UHE clock parity at 5.1 GHz on P9, cpu/09), not IPC. Reword: "first efficiency core to match the prior P-core's single-thread *performance*" |
| F4 | "For the first time, server-grade thread counts … in a device you carry" (Venusmont L32) | Largest real mobile part: 24 threads (HX class); 288 E-cores exist only in a 450 W Xeon 6990E+ (R23) | **Backed** |
| F5 | "Per-shader power gating … for the first time in a production graphics processor" (Druid L16–L18) | Real GPUs gate at block/slice level (general knowledge; no per-ALU gating found) | **Backed (not contradicted)**; per-shader granularity isn't documented on any real GPU |
| F6 | RTU4 "hardware-accelerated ray tracing to efficiency-class GPUs for the first time in Intel's lineup" (Druid L131) | Meteor/Lunar/Panther Lake iGPUs already have HW RT (R11) | **Reword** (logged): "first HW RT at a 3 W floor" |
| F7 | "the most power-efficient process node Intel has ever built" (Druid L8–L9, about 06E) | In-universe node | **Backed** (no real counter-fact) |
| F8 | "The Xe5 shader core is the widest, deepest execution unit Intel has ever built for graphics" (Elementalist L20) | 512 lanes/core vs Xe2's 128 (R9, R28) | **Backed** |
| F9 | "first native-FP64 execution unit Intel has ever shipped" (Overview L593) | **Intel Xe-HPC (Data Center GPU Max) already ships native FP64 at 1:1 with FP32**, "FP64 (256 ops per clock)" per Xe-core ([Intel technical overview](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-data-center-gpu-max-series-overview.html)), R31 | **Reword**: true only for Arc/client graphics ("first native FP64 in an Arc GPU") |
| F10 | "the first iGPU to decisively surpass dedicated desktop flagships" (Overview L596, L735) | No real iGPU does; the best (Strix Halo, 40 CUs) is mid-range (general knowledge). E1080 = 5.4× RTX 5090 FP32 by unit math (GD-1) | **Backed** |
| F11 | "industry's first shipping AV2 hardware encoder" (SKU pages, BionzXR) | AV2 1.0 spec released 31 May 2026; no shipping HW encoder reported; "it will likely be a while before seeing new GPUs with built-in AV2 support" ([Phoronix](https://phoronix.com/news/av2-1.0-specification-released)), R32 | **Backed** for a 2028 launch if no one ships first; worth re-checking before any page use |
| F12 | "world's first shipping consumer sound-ray-tracing silicon" (SKU pages, SoRT) | Tile lane (hub thread); no dedicated consumer SRT silicon known (general knowledge) | Pointer only |

**Totals for this lane:** 7 Backed (F1, F2, F4, F5, F7, F8, F10), 2 Backed with a reading/timing (F3, F11), 2 Reword (F6 already logged; **F9 new**), 1 pointer (F12).

New mismatch: **FC-1 (M)** "first native-FP64 execution unit Intel has ever shipped" is contradicted by real Xe-HPC (1:1 FP64). Context: the project's Elementalist V2 notes already move FP64 from XMX5 to XeAVX. The real-world fact stands either way.
