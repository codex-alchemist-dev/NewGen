# SoRT V2 round 1: proposals (awaiting coordinator check, then Francis)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

Status of every item: **Proposed, awaiting Francis.** Nothing here is decided.
Each item names the V1 line it builds on (v1-framing.md), its precedent, its cost, and what must come true. Items run from the most grounded to the boldest. Numbers marked "estimate" are mine and not derived from a tool.

SoRT's V1 identity stays the frame: "Ray traced. In silicon." / "the world's first shipping consumer sound-ray-tracing silicon", fixed function ("Seven resolvers. Zero shaders."), a hard 2.67 ms block deadline that "is never allowed to be late", and "feature-uniform and quantity-scaled" tiers. Every item keeps all four.

## V1 purpose check (Francis rule, Dec 17: "Just follow through with V1 basically. Remember that V2s job is to be more detailed, and if possible, improve. Never change the entire point of a tile.")

SoRT's V1 point: fixed-function acoustic ray tracing for audio, on its own deadline, at 0.0% frame cost, the same features on every tier.

| Item | Keeps the point? | Note |
|---|---|---|
| S1 deadline clocking | Yes | Detail on V1's deadline |
| S2 HWTD gating | Yes | Same result as V1's "power by absence" |
| S3 transmission | Yes | More acoustic physics |
| S4 sound cores | Yes | More rays, same pipeline, same tier rule |
| S5 treelet cache | Yes, but changes a V1 principle | "One cache. One exception." would change (Q3). V1-faithful alternative: KPA + PHR (see S5) |
| S6 source clustering | Yes | More sources |
| S7 late reverb | Yes | Deeper paths; FDN stays Klangkerne's |
| S8 short blocks | Yes, after fix | 2.67 ms stays default; 64-sample is opt-in via listener.h |
| S9 proxy builder | **Contradicts V1 as written** | V1 builds and refits trees on CPU cores via the Symbiotic BVH Pipeline / MESH/BVH class, never on RT silicon. Revised: see S9 |
| S10 multi-listener | Yes, after fix (queries inside the block, no second scheduling domain). Hearing queries for game AI: **flagged**, output goes to gameplay, not to ears | Keep multi-listener; hearing queries only if Francis wants them |
| S11 wave solver | **Flagged: shifts the point.** V1: "SoRT does not pretend to trace where rays are not physics"; low frequencies are Tiefton's. | Parked here; offer to the Klangkerne thread as a Tiefton item |
| S12 room capture | **Flagged: shifts the point** (inverse use, measures the real room) | Parked |
| S13 radio for Killer S1 | **Flagged: shifts the point** (non-audio) | Parked |

Flagged items stay in this file for the record but are **not proposed**.

---

## S1. Deadline clocking under HWTD
- **What.** HWTD sets each SoRT core's voltage and clock per audio block so the impulse-response update lands just before the 2.67 ms deadline, with a guard band, using 04A's approved ~1 MHz and ~1–2 mV micro steps and the 0.25 V Vmin Ladder. Slack after an early block becomes lower voltage, not sleep-and-wake.
- **V1 check.** V1 has the deadline and power domains but no clocking policy. New.
- **Precedent.** Deadline-driven DVFS for real-time audio and video decoders; AMD Radeon Chill; Druid V2 D3 (proposed) uses the same idea for frames.
- **Cost.** HWTD logic only; sensors and regulators already exist.
- **Must come true.** Per-block work prediction (source count, ray budget) is good enough that the guard band is small. A predicted miss steps the clock up within the block, so "never allowed to be late" still holds.

## S2. HWTD gates SoRT (wording rule applied to V1's "power by absence")
- **What.** V1: "Absence of a caller is the power switch." V2: HWTD gates every SoRT core. No AcoustX caller means HWTD never wakes any core, so V1's result (zero dynamic power, leakage only) is kept; with a caller, HWTD wakes only as many cores as the block needs (S4).
- **V1 check.** Same outcome as V1; the gate moves from "the driver never maps the queues" to HWTD. Required by Francis's HWTD rule, so this is a rewording plus per-core grain.
- **Precedent.** Per-core power gating in every hybrid CPU; Druid's per-EU 1-clock sleep (V1).
- **Cost.** Sleep transistors per core.
- **Must come true.** Nothing beyond S4.

## S3. Transmission through walls
- **What.** Each material gains per-band transmission loss next to V1's absorption and scattering. Rays that hit a thin partition continue through it, attenuated per band. Sounds from the next room come through the wall, not only around it via UTD.
- **V1 check.** V1 encodes absorption α (8 bands), scattering and a diffraction flag; no transmission. New. LUT grows from 1 KB (V1's true size, v1-conflicts #5) to about 2 KB.
- **Precedent.** Steam Audio transmission (3-band), Wwise Spatial Audio transmission, standard sound-insulation data (ISO 10140 transmission loss by band).
- **Cost.** About 1 KB more LUT per core; a branch in the intersection resolver.
- **Must come true.** Bake tool marks which surfaces are thin partitions.

## S4. Sound cores: the die becomes an array of traversal cores
- **What.** V1 builds one cluster per 7.2 mm² of 04A. V2 fills the die with many small acoustic traversal cores, each a full V1 pipeline in miniature (TE, DU, BDU fork, IRA slice, its own material LUT) sharing one IR assembler stage. Starting point: **32 sound cores per die**, each about 0.3 G ray-steps/s at roughly 20 pJ per step, so about 9.6 G ray-steps/s at about 190 mW per die (estimate). That is about **100× V1's 96M ray-steps/s at V1's 210 mW TE peak** (round 2 re-derives this: ~85× with S5 and compressed nodes, ~7× without S5; see round-2-energy.md): about 610,000 ray-paths per 2.67 ms block per die instead of 6,144 (at V1's ~42 steps per path).
- **Scaling.** Same cores on every tier; tiers differ in die count (Q1) and in how many cores HWTD wakes. V1's "feature-uniform, quantity-scaled" rule is kept exactly. Scalability through cores.
- **V1 check.** V1 has 1–4 clusters and a fixed per-cluster rate. A many-core array is new. V1's own numbers show the headroom: 2.2 nJ per ray-step (v1-conflicts #17) and ~10 B transistors of 04A capacity in 7.2 mm² (85× Intel 22 nm at ~16.5 MTr/mm², estimate).
- **Precedent.** RT units: RTU5 (kept) does 36 box + 8 triangle tests per clock per unit; Sejong University's dedicated sound-tracing hardware design (Hot Chips 29, 2017) showed a fixed-function sound pipeline is buildable.
- **Cost.** Area: 32 cores at an estimated 20–50 M transistors each is 0.6–1.6 B transistors, well inside the die. Power: same ballpark as V1's peak when fully awake; most blocks wake a fraction.
- **Must come true.** ~20 pJ per step including the node fetch, which needs S5 (node fetch from local SRAM, not bLLC). This is the number to check first.

## S5. On-die treelet cache (changes V1's "One cache. One exception.") — favoured by Francis Dec 17 ("Go to ~85×"), still proposed
- **What.** A shared node cache of about 4 MB per die holds the top treelets and the acoustic proxy of the listener's neighbourhood. The rest of the acoustic BLAS stays in bLLC (Kache Kore) on Core 500, Core i500, Core Ultra and Xeon; Atom has no Kache Kore and no ZAM, so there it stays in on-package LPDDR6X. Streamed in by treelet prefetch. (Wording fixed Dec 18 after the family memory audit.)
- **Why.** At S4 rates, fetching every 64-byte node from bLLC is ~615 GB/s of audio traffic (calc: 9.6 G × 64 B). V1's design "duplicates nothing"; at 100× the rays that no longer works. It also gives the BLAS a home on **Atom, which has no Kache Kore** (v1-conflicts #10).
- **V1 check.** Directly changes a V1 principle ("One cache. One exception."). Flagged as a Francis call (Q3).
- **Precedent.** Treelet prefetching (MICRO 2023; kept for RTU5); GPU RT units' private node caches.
- **Cost.** 04A SRAM ~0.0075 µm²/bit (12.3× a 0.092 µm² 22 nm cell): 4 MB ≈ 0.25 mm² of cells, ~0.4–0.5 mm² with periphery (estimate), about 6% of the die.
- **Must come true.** Hit rate high enough that bLLC traffic falls back to V1-like levels. Needs a trace of acoustic BLAS locality.
- **V1-faithful alternative (found re-reading Elementalist V1).** Keep "One cache. One exception." and use the platform's existing Kache Kore tools for acoustic rays: PHR pins the acoustic BLAS in Kache across frames, and the KPA's in-bitline ray–AABB pruning drops missing acoustic rays before nodes ever cross to SoRT. Fewer nodes cross, but each one that does still pays the bLLC cost, so this sits between round 2's cases B and E. It does nothing for Atom, which has no Kache Kore.

## S6. Source clustering and thousands of sources
- **What.** A Source Cluster Unit merges distant sources that the listener cannot tell apart (by angle and distance error) before tracing, and the tracer runs listener-rooted paths shared by every source. Starting targets per die: 1,024 concurrent sources (V1: 64 per cluster).
- **V1 check.** V1 caps sources at 64/128/256 and has no clustering. New.
- **Precedent.** Schissler and Manocha, "Interactive Sound Propagation and Rendering for Large Multi-Source Scenes" (ACM TOG 2016): source clustering and listener-based tracing for many-source scenes ([paper](https://gamma.cs.unc.edu/MULTISOURCE/paper.pdf)).
- **Cost.** A small clustering block; uses S4 cores.
- **Must come true.** Clustering is deterministic, so V1's "a title tuned against one tier behaves identically" still holds; the merge error stays below what listeners notice.

## S7. Geometric late reverb (high-order paths)
- **What.** With S4's budget, SoRT traces high-order paths (tens of bounces) and hands Klangkerne a per-band energy decay per listener and zone, so the late tail comes from the real geometry. Klangkerne's FDN/convolution renders it.
- **V1 check.** V1 traces 3 bounces; the late field is Klangkerne's FDN. Deeper paths are new. **Cross-thread:** the FDN and how it takes these parameters belong to the Klangkerne V2 thread.
- **Precedent.** Schissler, Mehra, Manocha, "High-Order Diffraction and Diffuse Reflections for Interactive Sound Propagation in Large Environments" (SIGGRAPH 2014) ([paper](https://gamma.cs.unc.edu/HIGHDIFF/paper.pdf)).
- **Cost.** Ray budget only.
- **Must come true.** Klangkerne accepts decay envelopes per band per block.

## S8. Short-block mode (64 samples, 1.33 ms)
- **What.** **Fixed (Dec 17, V1 check):** 2.67 ms stays the default, as V1 requires ("an impulse-response update is due every 2.67 ms"). A 64-sample block (1.33 ms at 48 kHz) is an **opt-in listener.h mode** that a title requests, for VR and competitive titles. It halves the block term in V1's 6.5 ms motion-to-ear.
- **V1 check.** V1 fixes 128 samples / 2.67 ms. Block size as an option is new.
- **Precedent.** 64-sample buffers are routine in pro audio interfaces.
- **Cost.** More IR updates per second, so more power when used. No new hardware with S4.
- **Must come true.** Klangkerne's convolution handles 64-sample partitions (cross-thread).

## S9. Runtime acoustic proxy rebuild (answers V1 Design Debt 02) — REVISED after re-reading V1
- **Revision (Dec 17).** The first version put builder cores on SoRT. That contradicts V1: across Eventide, RT silicon "never builds trees"; building and refit run on CPU cores through the Symbiotic BVH Pipeline (Thread Director MESH/BVH class). Revised proposal: acoustic proxy re-decimation and BLAS rebuild become a job in that same pipeline, and SoRT keeps consuming refits as V1 says. No builder cores on SoRT.
- **Original text (superseded):** One or more builder cores on SoRT re-decimate and rebuild the acoustic BLAS for a changed region (destruction, procedural geometry) within a few blocks, instead of waiting for "the next bake". Materials carry over from the graphics materials through a map.
- **V1 check.** V1 states the debt: "Fully dynamic geometry ... inherits stale acoustic proxies until the next bake." Runtime rebuild is new.
- **Precedent.** GPU BVH builders (PLOC family); GPU mesh simplification (quadric error); RTU5's cluster-geometry engines (kept) for cluster-level rebuild.
- **Cost.** Builder cores plus scratch SRAM (shares S5).
- **Must come true.** Region decimation quality close to the offline bake, and a rebuild time of a few blocks for a typical destruction event.

## S10. Multi-listener and hearing queries
- **What.** Several listeners per scene (split-screen, two-screen devices, multi-user) and a hearing query: game AI asks how loud, from which direction and how muffled a sound is at an NPC's position, answered by the same traversal.
- **V1 check.** V1 has one listener per scene in its code samples and occlusion query callbacks to the title. Multiple listeners and audibility queries are new. Needs AcoustX additions (who owns AcoustX V2 is Q5).
- **Precedent.** Game AI hearing today uses raycasts in software; Wwise and Steam Audio spatial queries. No hardware version known.
- **Cost.** API and IRA bookkeeping; cores from S4.
- **Must come true.** **Fixed (Dec 17, V1 check):** a separate query class beside live audio would break "SoRT never arbitrates". Hearing queries are instead traced inside the audio block, as extra listeners within that block's fixed, deterministic ray budget. They are not a second scheduling domain.

## S11. [PARKED: shifts the tile's point, see purpose check] On-die low-frequency wave solver (runtime feed for Tiefton)
- **What.** A small finite-difference wave engine on SoRT recomputes a room's low-frequency modes when its geometry changes, and hands the modal table to Tiefton. V1 bakes this offline (~4 s per zone on a dev machine).
- **Sizing (calc).** Below 200 Hz a ~0.2 m grid is enough. A 100 m³ room is ~12,500 cells; the time step is ≤0.2 / (343 × √3) ≈ 0.34 ms, so 1 s of simulated sound is ~3,000 steps ≈ 38 M cell updates. That is milliseconds of work for fixed-function hardware. Large halls (10,000 m³, ~1.25 M cells) need ~10 MB of state and stay a bake.
- **V1 check.** V1: Tiefton is "an offline FEM solve ... per reverb zone". Runtime solve is new. **Cross-thread:** Tiefton is Klangkerne's.
- **Precedent.** Savioja, "Real-Time 3D Finite-Difference Time-Domain Simulation of Low- and Mid-Frequency Room Acoustics" (DAFx 2010, GPU); Microsoft Planeverb (real-time 2D wave, 2020); Microsoft Project Acoustics (wave bake).
- **Cost.** A stencil engine and grid SRAM (shares S5 for small rooms).
- **Must come true.** Klangkerne thread wants runtime modal updates; modal extraction from the time-domain result is fast enough.

## S12. [PARKED: shifts the tile's point, see purpose check] Room capture by echo (superseded: moved to Klangkerne as Room Fit; SoRT only traces candidate rooms, see open-questions K8)
- **What.** The device plays a short inaudible sweep (or uses the audio already playing), the microphones record it, and SoRT runs its forward model in a fitting loop to estimate the real room's shape and surface absorption. Result: a real-room acoustic proxy, used to correct laptop and desktop speakers for the room they sit in, and as input to S13.
- **V1 check.** V1 renders virtual rooms only. New.
- **Precedent.** Dokmanić et al., "Acoustic echoes reveal room shape" (PNAS 2013) ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3725052)); speaker room calibration in shipping products (e.g. Sonos Trueplay).
- **Cost.** No new hardware (S4 cores); mics and capture are GNA/Klangkerne side (cross-thread).
- **Security (zero-cost).** The room model stays on the device and is reached only through the same OS permission as the microphone. No added hardware.
- **Must come true.** Fit quality from the device's own speakers and mics is good enough to beat a generic room correction.

## S13. [PARKED: shifts the tile's point, see purpose check] Radio ray tracing for Killer S1 (bold)
- **What.** UTD was developed for radio waves, and SoRT's traversal plus UTD block is the core of radio-propagation ray tracing. HWTD can schedule idle sound cores to predict Wi-Fi 7 / mmWave paths in the room (from S12's room model), so Killer S1 picks beams and links before training them.
- **V1 check.** New. **Cross-thread:** Killer S1 owns the radio side.
- **Precedent.** NVIDIA Sionna RT: ray tracing for radio propagation with diffraction, used for 5G/6G digital twins ([arXiv 2303.11103](https://arxiv.org/abs/2303.11103v2), [technical report 2504.21719](https://arxiv.org/html/2504.21719v2)).
- **Cost.** An RF material table and a band mode in the resolvers; cores from S4.
- **Must come true.** Room geometry is good enough at radio wavelengths (cm for mmWave); a measurable gain in link setup time or throughput.
