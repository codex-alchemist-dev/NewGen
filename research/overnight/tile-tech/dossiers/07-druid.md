# 07 · Arc Druid (Xe4E, Intel 06E)

Overnight research dossier, product research only. **G** grounded, **S** speculation.

## V1 baseline (GPU/Druid + hub)
- "Efficiency, redefined." "Xe4E is not a cut-down Xe5." Purpose-built efficiency variant of Xe4 on 06E.
- **Per-shader power gating**: each EU sleeps "within a single clock cycle, and wake within two cycles"; **32-step adaptive clock ladder** per core, sub-ms, 800 MHz at 15% occupancy to 2.4 GHz at 95%; "3W sustained active floor", 22 W max (D390); +58% PPW vs B390, −62% active floor, +40% shader utilization.
- XMX4E: INT4/INT8/FP8/BF16, "~553 TOPS (D390, INT4)", 3–5 W during inference; four-engine split (LPNPU ambient, HNPU batch, XMX4E GPU inference, XMX5 heavy).
- RTU4: BVH2 binary traversal, fixed-function, AO / soft shadows / single-bounce reflections, **hardware area-light importance sampling** (3–4× fewer rays per light), 10–15 W RT active, DXR 1.2 / Vulkan RT 1.4.
- 06E: −35% power per transistor vs 04A, standby <50 mW full Xe4E die, shared upper metal pitch with 04A.
- Lineup: D390 14 cores / 3,584 shaders / 56 RTU4 / 3–22 W (RTX 5060M class), D380 10 cores 2–15 W, D310 6 cores 1–8 W; "Always-on" ("Standby · low-activity · full (no shutdown)").
- Already kept elsewhere: one ISA for Druid + Elementalist with ISA-keyed caches; shader compiles on Darkmont; no display engine in Druid.

## Scan
| Item | Relevance | Link / source |
|---|---|---|
| Apple M3+ Dynamic Caching | registers / threadgroup / cache allocated at runtime per shader → higher occupancy at low power | Apple M3 launch (2023) |
| Qualcomm Adreno X2 (Snapdragon X2 Elite) | vendor claims 2.3× PPW vs X1 Adreno (V1 already cites it) | V1 page |
| Arm Mali / Immortalis G1-Ultra (2025) | mobile hardware RT gen 2, big RT perf/W gains claimed | Arm launch material |
| Tile-based deferred rendering (PowerVR, Apple, Adreno, Mali) | on-chip tile memory removes most framebuffer traffic, the main power cost in mobile graphics | classic |
| Stochastic texture filtering (NVIDIA 2024) | 1 texel instead of 8 for trilinear | already kept for Elementalist |

## Speculation loops

**D1 · Tile Memory mode (G, mobile precedent).** Druid gets a binned/tile-based mode with on-chip tile memory for colour, depth and MSAA, used whenever a frame fits (UI-heavy 3D, light games, phone titles on Atom). Mobile GPUs owe much of their efficiency to this: framebuffer read/write often dominates DRAM energy at mobile resolutions. Numbers: 1440p, 4× overdraw, RGBA16F + D32 ≈ 3.7 MB per pass of colour+depth; at 120 fps with 4× read-modify-write ≈ 3.5–4 GB/s of DRAM traffic avoided; at ~10 pJ/bit off-tile (LPDDR-class) ≈ 0.3 W, which is ~10% of Druid's 3 W floor. On Eventide the photonic hop to ZAM is cheaper per bit, so the saving is smaller on Core parts but large on Atom (LPDDR6X).

**D2 · One BVH for both GPUs (S).** V1 RTU4 walks BVH2; Elementalist V2 RTU5 walks BVH8 + oriented boxes. Two formats mean a rebuild whenever work moves between GPUs (and would block E1 Live GPU Handoff in dossier 06). Proposal: RTU4 reads the **BVH8 format natively** but tests two children per clock over four clocks (narrow datapath, same node format). Area stays small; the acceleration structure in Kache is shared. V1's RTU4 identity (quality-per-watt, area-light sampling) is untouched; only the node format changes, so this is flagged for Francis since V1 says "BVH2".

**D3 · Sub-floor "Ember" graphics state (S).** V1: 3 W active floor, <50 mW standby. Between them sits a lot of real use (cursor-only animation, a live wallpaper at low fps). Proposal: an intermediate state where a single Xe4E core runs at the bottom of the 32-step ladder on near-threshold voltage with every other core power-gated, targeted at ~0.5–1 W. Wallpaper Engine on "LPiGPU" (V1 Display page example) is the use case. Precedent: Intel Claremont NTV; Druid already has per-EU gating, so this is a new rung, not new hardware.

**D4 · Area-light sampling 2.0 (S, grounded parts).** Extend V1's hardware area-light importance sampling with a small **light BVH / ReSTIR reservoir cache** so many-light indoor scenes keep the 3–4× ray saving with hundreds of lights. ReSTIR (NVIDIA 2020) is the precedent; Elementalist kept NRC + path guiding, Druid gets the cheap reservoir half only.

**D5 · Inherited from Elementalist (not new, list only):** dynamic register pool (Apple Dynamic Caching equivalent), per-shader gating is Druid's own V1 idea that Elementalist adopted.

## Verdicts (proposals, Francis decides)
| # | Item | Type | Strength |
|---|---|---|---|
| D1 | Tile Memory mode | G | Strong on Atom, medium on Core |
| D2 | One BVH format (touches V1 "BVH2") | S | Strong, needed for Live GPU Handoff; Francis decides |
| D3 | Ember graphics state | S | Medium |
| D4 | Area-light sampling 2.0 | S (G parts) | Medium |
