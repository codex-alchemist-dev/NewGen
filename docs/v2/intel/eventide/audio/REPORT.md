# Sonoral™ and AcoustX V2: complete report

**Status: everything in this report is Proposed. Francis decides.** This is the V2 report for `Intel/Eventide/Technology/Sonoral` (the pipeline that runs on SoRT) and `Intel/Eventide/Technology/AcoustX` (the open API). It brings 16 rounds of work into one document (Dec 17–18 2026). Where Francis's input was needed and the question was not a node decision, this report takes the best default, marks it **default taken (proposed)** in §8, and lists it for his review in §9.

Ownership is the same as in V1:
- **SoRT** owns the silicon (`sort/`, see [sort/v2-summary.md](sort/v2-summary.md)).
- **Klangkerne** owns the base die, the mix, Hallraum and the late tail (`tiles/klangkerne/`).
- **This report** owns the pipeline and the API.

Every figure is the latest value from [FIGURES.md](FIGURES.md). The round files hold the reasoning, and each one notes which of its figures a later round superseded.

---

## 1. V1 framing (kept)

Quoted verbatim from V1. V2 keeps every one of these lines and the page's point.

**Sonoral**
- "Sonoral is Intel's implementation of AcoustX — the silicon, firmware and driver stack behind hardware acoustic ray tracing on Eventide."
- "AcoustX is the open specification, Sonoral is the vendor implementation. DXR is the spec; RTX is the machine."
- "Five blocks. One deadline." · "every block exists because a closed-form acoustic quantity wanted silicon."
- "Seven resolvers. Zero shaders." · "One cache. One exception."
- "SoRT never arbitrates: its scheduling domain is the audio block, alone, always. That is why its frame impact is exactly 0.0% and why its latency has no long tail."
- "Scaling is feature-uniform and quantity-scaled."

**AcoustX**
- "Open Industry Specification · v1.2", "The open, royalty-free API for hardware acoustic ray tracing."
- "AcoustX defines what acoustic propagation hardware must do — not how any vendor builds it."
- "Titles link one binary, target one header pair, and run on any conformant implementation. Intel's Sonoral™ is the first; the specification exists so it will not be the last."

The full framing is in [sonoral.md](sonoral.md) §1 and [acoustx.md](acoustx.md) §1.

---

## 2. Sonoral V2 at a glance

| | V1 | V2 (proposed) | Basis |
|---|---|---|---|
| Ray-paths per block, Core 500 die | 6,144 | **743,000 (~121×)** | worst of five scenes, SoRT measured locality + T7 + T8 |
| Atom package / Xeon X9 | 12,288 / 24,576 | **393,000 / 2.97 M** | Atom 32× per die (no Kache Kore) |
| Ray-paths behind every IR (8-frame history) | 49,152 | **5.9 M** (X9 23.8 M) | |
| Sources per die | 64 | **1,024**, clustered to 256 voices (+18–34% ray energy, measured) | SoRT S6 |
| SoRT power, V1 reference scene | 118 mW | **4.7 mW** (Atom 10.9 mW) | itemised model, R12b |
| Energy per ray-path | 51 nJ | **~1.6 nJ** | |
| SoRT peak per die | 210 mW TE | 346 mW, all blocks at full rate (HWTD keeps the coincident sum under V1's 412 mW) | joint power table |
| Whole audio chain, reference scene | — | **≈46 mW** (42–48; 49–55 with S7 late paths) | Klangkerne joint table |
| Full-RT motion-to-ear | 6.4 ms (Klangkerne 6.5) | **6.5 ms default** · 5.1 ms short block · **4.4 ms Race** | |
| Head turn to ear, wired | 6.4 ms | **≈1.3 ms physical, ≈0 perceived** · **≈0.36 ms** Stream profile | Klangkerne K16/R6/R8 |
| Delay-tap resolution | — | **1/64 sample (0.11 mm)** | |
| Early-IR reach | 2,048 taps (43 ms) | **8,192 taps (171 ms)**, halls to ~29,000 m³ | |
| UTD diffraction per die | 2.4 M/s | **256 M/s, up to 3rd order** | |
| Ambisonics | not stated | **7th order (64 ch)** on every tier | |
| Material LUT | "8 KB" | **1 KB** (2 KB with transmission); V1 arithmetic error logged | |
| Bit-exact across tiers | "behaves identically" | **Tier-Invariant: up to 303k paths, +23 µW** | |
| Scene file (.ablx) | 14–60 MB | **6.1–26 MB** (~33 B per triangle) | |
| Streamed scenes | whole scene in bLLC | **neighbourhood resident (15 rooms; 3.8 on Atom) + Horizon Tail** | §4 |
| Moving geometry | refit; destruction stale "until the next bake" | movers cost 14–17% of the gain; **doors and destruction become portal toggles**, landing next block | SoRT round 7 |

Without T8 (foliage as volumes) the worst scene (forest) gives 80× (Atom 11×). Without T7 (SAH tree) the worst scene gives 59×. Both are bake-time only, and their cost was measured in §5.

---

## 3. The pipeline (Sonoral)

**Kept from V1:** one 2.67 ms block, five blocks (TE, DU, BDU, IRA, Material LUT), seven fixed resolvers, listener-out tracing, and the IR landing within one block.

**V2 items** (one line each; detail in the round files)

| Id | Item | Round |
|---|---|---|
| P1 | Per-stage deadline budget, so the one deadline is checkable | 1 |
| P2 | HWTD deadline clocking: each sound core's V/f is set so the IR lands just before the deadline | 1 |
| P3 | HWTD gating: no caller means no core wakes, and with a caller only the cores the block needs wake | 1 |
| P4 | Wall transmission folded into Material Coefficient Fetch (resolvers stay at 7) | 1 |
| P5 | LUT is 1 KB (V1's 8 KB is an arithmetic error) | 1 |
| P6 | 64-sample block, opt-in; 2.67 ms stays the default | 1 |
| P7 | Multi-listener inside the block, with no second scheduling domain | 1 |
| P8 | Compressed acoustic BLAS + S5 treelet cache (**favoured by Francis**, proposed) | 1 |
| P9 | Ray coherence sorting: always on for Atom, HWTD's choice elsewhere | 1, 5 |
| P10 | Edges flagged at bake; bake cost stated as V1 states it | 1 |
| P11 | Per-die array of small sound cores (SoRT S4) | 1 |
| R4 | **Acoustic Timewarp™**: late pose applied to direct and first-order terms | 2–3 |
| R5 | **Race mode**: IR as soon as it's ready (4.4 ms worst, 3.7 ms mean with 64-sample pickup) | 2 |
| R6–R9 | 1/64-sample taps, 171 ms early IR, 3rd-order UTD at 256 M/s, HOA 7 | 2 |
| D1 | Static hash dispatch across sound cores, 0.8–3.1% imbalance | 4 |
| D2 | X9: four dies, one IR (2.95 GB/s, 1.2 mW at 16 listeners) | 4 |
| D3 | compat.h path gains transmission | 4 |
| D4 | **Deterministic Race** in Tier-Invariant mode: swap after K partitions; K from the scene record; on overrun the old IR is kept to the next boundary | 4 |
| M4 | Tier-Invariant ceiling follows the lowest tier (now Atom): 303k paths, K = 2; K = 1 to ~197k | 5, 12 |
| — | Horizon Tail (§4) | 9–15 |

**Benchmark column for the page (V1's own benchmark scene: 64 sources × 32 rays × 3 bounces).** V1 SoRT reads 118 mW / 6.4 ms / 0.0% / full UTD. V2 Sonoral reads **4.7 mW / 6.5 ms default (4.4 ms Race) / 0.0% / full UTD to 3rd order**. The 0.0% frame-impact line holds because "SoRT never arbitrates" is unchanged.

---

## 4. Horizon Tail (the round 9–15 innovation)

**Problem.** The 15-room / 3.8-room neighbourhood store (X28) means a big scene is streamed. Rays that leave the neighbourhood would otherwise be lost.

**Idea.** A ray from the listener that leaves through a portal sees the **diffuse field of the zone behind it**. Coupled-room acoustics describes that field with two numbers per band: decay (RT60) and level. So the trace only needs:
- a **view gain G_b** per band: the summed throughput of rays crossing the portal
- an **onset delay t₀**

Klangkerne then plays the far zone's measured tail, fed by that zone's own sources and delayed and band-shaped.

| Stage | Owner | Cost |
|---|---|---|
| Portal = reserved **"portal material"** LUT entry + 64-bit zone-residency mask (no new bit per primitive) | SoRT | 12–13 pJ per path ended (<3% of a path) |
| Per-portal accumulator, integer (bit-exact) | SoRT | 2–9 KB |
| Horizon record, 40 B per far zone per listener | SoRT → Klangkerne | 10 KB per block at 64 × 4 |
| 300 ms far-zone line in ZAM, tap per listener, 3-biquad G_b, up to 8 RT60-clustered FDN banks per listener | Klangkerne | ~1–2 mW typical; ≤3.5 mW worst |

**Where it matters (measured by SoRT, 3 bounces):**
- S5 tiers: 0.04–6.9% of path energy goes beyond the horizon, so the tail is a refinement.
- Atom: 10.5–18% (up to 57% at 16 bounces), so on Atom this tail is the late field.

The same portal entry also carries **doors** (τ = angle / 90° through a baked 8-entry table, within 0.3–0.9 dB of real door geometry) and **destruction** (τ 0 → 1, landing next block, 0.1 dB of truth against V1's 39 dB stale error). That answers V1's Design Debt 02 without breaking "RT silicon never builds trees" (SoRT round 7).

**Still has to come true:** the FDN clustering error (≤10–15% RT60 per band) must be inaudible on tails 10–20 dB down. That needs listening tests.

Detail: [round-9.md](round-9.md), [sonoral-round-12.md](sonoral-round-12.md), [sonoral-round-13.md](sonoral-round-13.md), [sonoral-round-15.md](sonoral-round-15.md) §4.

---

## 5. Bake (V1: "The acoustic BLAS is a bake-time cost")

All measured on one 2.1 GHz Xeon core, with SoRT's own builder and scenes for T7/T8.

| Stage | Measured |
|---|---|
| QEM decimation 2.1 M → 8,400 triangles | 5.1 s |
| Edge flagging | 7.7 ms |
| 48-mode low-frequency solve, 100 m³ | 0.37 s (V1 Tiefton FEM ~4 s per zone) |
| **T7 SAH tree** | ~0.2 M tris/s; **64 ms per room**; 0.9–20.6 s per whole scene; +1.6% on V1's ~4 s per zone |
| **T8 foliage volumes** | halves forest triangles; SAH build 10.0 → 4.7 s (net saving) |
| Runtime re-bake (X5) | median split (~15 ms for 50k triangles on 8 cores); SAH restored at the next full bake |

Verdict: the 121× headline is honestly "bake-time only".

---

## 6. AcoustX v1.3 (draft header: [acoustx-v13/acx_v13.h](acoustx-v13/acx_v13.h))

The header compiles clean (C11, -Wall -Wextra -pedantic), and record sizes are asserted in `size_check.c`. It keeps one binary and one header pair, every V1 call is unchanged, and there is still no "AcoustX off". Capability bits mark the **implementation's** spec level (for the X21 loader), never the tier.

| Group | Items |
|---|---|
| Quantities and timing | X1 device quantities · X2 64-sample block · X3 commit status (reported, never arbitrated) · X9 latency mode (Deadline / Race) · X14 fixed feature values |
| Scene and materials | X4 transmission · X5 refit vs re-bake query · X12 16 custom material slots · X30 bake identity |
| Listener | X6 multi-listener · X10/X20 late pose with prediction · X17 SOFA HRTF import (opaque handle) |
| Determinism | X11/X19/X27 Tier-Invariant (pins to the lowest tier; bit-exact at IR readback and at Klangkerne's on-tile mix) |
| Bridge | X13/X18 MPEG-H (Sony 360 Reality Audio) alongside Atmos and DTS:X; up to 128 objects, clustered to each target |
| Zones | X25 traced reverb-zone hints · X28 Zone Streaming + Horizon Tail · X29 source→zone id · **X31 portal openness (doors, destruction)** |
| Callbacks and telemetry | X26 occlusion batch (20 B per source, same block as the IR) · X16 energy per block from HWTD sensors |
| Ecosystem | X21 one loader, many vendors · X22 acx-ref (open double-precision reference) · X23 compat.h parity · X24 360RA precedent for the 128 cap |

**CTS 1.3 ("AcoustX Conformant" gets a measured meaning).** It has 13 families:
- 0 leaks
- ±1/64-sample taps
- ±0.25 dB band energy
- UTD ±1 dB vs BTM
- ITD ±10 µs
- zero misses in a 10⁷-block soak
- bit-exact determinism
- late pose
- Zone Streaming / Horizon Tail within one ISO 3382 JND
- occlusion
- codec bridge
- zone hints
- vendor bake

Golden scenes ship pre-baked with a SHA-256. A full run is ~34 device-hours per implementation, plus 4.8 h to regenerate the golden files ([acoustx-round-11.md](acoustx-round-11.md), [acoustx-round-16.md](acoustx-round-16.md)).

---

## 7. V1 conflicts and how V2 handles them

| # | Conflict | V2 handling |
|---|---|---|
| C1 | "Five blocks", four listed | name the LUT as the fifth block |
| C2 | LUT "8 KB" = 1 KB | V1 arithmetic error, logged; V2 uses 1 KB |
| C3 | 96M steps/s vs 9 ns bLLC cost | reconciled in SoRT round 2 (logic vs memory-bound rates) |
| C4 | Atom has no Kache Kore, yet the BLAS "lives in shared bLLC" | Atom: 1 MB node store + ZAM (SoRT route A) |
| C5 | 6.4 ms (Sonoral) vs 6.5 ms (Klangkerne) | 6.5 ms on both |
| C6 | phone tier not named in the tier table | name Atom / Atom Ultra (×2) |
| C7 / A1 | "Zero watts" vs "1.8 mW" leakage | keep "zero watts, from the API's side of the fence"; Klangkerne V2 cuts idle to ~0.2 mW (K23) |
| C8 | V1 reference scene needs the TE at full rate (210 mW) but V1 says 118 mW | keep 118 mW as V1's benchmark figure; V2's itemised 4.7 mW replaces the argument |
| A2 | 2.9 ms raw path is Klangkerne's, not AcoustX's | cross-reference only |
| A3 / Q4 | Sonica vs AcoustX | §8 default |
| A4 | "Steam-Audio-era" | kept as written |
| A5 | block size implied | `blockSamples` field (X2) |

---

## 8. Defaults taken (proposed, not node decisions; Francis may overrule)

| Question | Default taken | Why |
|---|---|---|
| Motion-to-ear figure (C5) | **6.5 ms** on both pages | Klangkerne owns the headline |
| Atom BLAS home (C4) | **1 MB node store + ZAM** | the only measured route (32× worst case) |
| Phone tier naming (C6) | **name Atom / Atom Ultra ×2** in the tier table | matches the SKU generator |
| "Zero watts" (A1) | keep the API sentence; Klangkerne gives the leakage figure | both true at their own layer |
| Sonica vs AcoustX (A3/Q4) | **AcoustX `listener.h` reaches SoRT directly; Sonica is Klangkerne's native mix API**, and the two stack, so spatial IRs from AcoustX feed Sonica's mix | keeps V1's "DXR is the spec; RTX is the machine" layering |
| C8 (118 mW) | keep V1's 118 mW in the V1 column; V2 column 4.7 mW | no V1 number rewritten |
| SOFA import (X17) | **open to all titles, opaque handle only** (never readable back); the OS default is the user's own profile | personal HRTFs help everyone; the handle keeps the data private |
| Object cap (X18) | **128 objects per stream** | Atmos PC precedent; Sony's 360RA tool authors 128 and renders down |
| Listener slots on 1-die parts | **4** (2 / 4 dies: 8 / 16) | about 2.6 mW per extra listener on Klangkerne; 4 covers split-screen and VR + spectator |
| Hearing queries (X6/Q3) | **out of v1.3**, kept for v1.4 | the ear path stays clean ("SoRT never arbitrates") |
| 64-sample block (Q2) | **in the spec; page mentions it only as an option** | default stays 2.67 ms |
| Headline wording | **"~121× the ray-paths per die"** (worst of five scenes) | the most defensible figure; best scenes reach 145–160× |
| Fork-to-Field | forks stay binaural; Fork-to-Field is an option | coordinator ruling, Dec 17 |
| Runtime re-bake builder | median split at runtime, SAH at the next full bake | §5 |

## 9. Morning list for Francis (does not block work)

1. **S5 treelet cache vs V1's "One cache. One exception."** This is favoured by your "Go to ~85×" card but not yet kept. It is the one V1 sentence V2 would rewrite (shared with SoRT).
2. **Headline wording:** "~121×" (worst of five, T7 + T8) or "~125×" (worst of three, T7 only).
3. Confirm or overrule the §8 defaults. The ones most likely to matter to you: SOFA openness, the 128-object cap, 4 listener slots, and the Sonica layering.
4. **Horizon Tail listening test:** approve it as a requirement before any page claim about streamed-scene accuracy.

---

## 9b. Review challenges (coordinator, Dec 18) and answers

**The reference-scene power, itemised** (Core 500 at 121×, mid values; `tools/sonoral_model.py`, REPORT section):

| Line | Core 500 | Atom |
|---|---|---|
| Traversal | 1.77 mW | 6.56 mW |
| Resolvers (distance, material, Doppler, directivity, HOA) | 0.12 | 0.12 |
| Diffraction (DU) + IR assembly + binaural fork | 0.11 | 0.11 |
| Clock and control overhead (30% of dynamic) | 0.60 | 2.04 |
| Leakage, one core awake | 1.35 | 1.35 |
| Always-on control + SRAM | 0.70 | 0.70 |
| **Total** | **4.65 mW** | **10.89 mW** |

The 5.4 mW figure doesn't appear in any current file. The chain went 5.6 mW (round 2, 85× estimate), then 6.0 mW (round 5, 76× measured), then 4.65 mW (round 12, 121×). Any value in between is from a superseded round.

**Why Atom draws ~11 mW against ~5–6 mW.** Every extra milliwatt is traversal. Atom has no Kache Kore, so node fetches that miss its 1 MB store go to ZAM. A step costs about 68 pJ there, against 18 pJ on a Kache tier (32× locality against 121×). Resolvers, DU, IRA, leakage and the always-on share are identical. Atom is still 11× under V1's 118 mW.

**Teleport worst case** (listener jumps to an unloaded zone, no warning):

| t | Event |
|---|---|
| 0 | Teleport. The previous IR keeps playing, so there is no gap. |
| 50 µs | The listener's own room (271 KB) is refilled from ZAM. |
| 0.76 ms | The whole 4 MB S5 store is refilled (Atom's 1 MB store: 0.19 ms). |
| 2.67 ms | The first new IR lands on time: **zero missed blocks**. |
| 21 ms | The 8-frame IR history is full again. In block 1 the energy noise is ×2.8 (1 of 8 frames). |

Far rooms sound right from the first block, because every zone's 64 B reverb prior stays resident. The title's best practice is to call `acxZonePin()` before a scripted teleport. Zones that are on SSD rather than in ZAM are the title's streaming job, as in V1.

**Bake +1.6%, shown.** Rooms scene: 12.28 s SAH ÷ 192 rooms = 64 ms per room. Against V1's ~4 s per zone, 64 ms ÷ 4,000 ms = **1.6%**. Measured against the median-split tree it replaces (30.5 ms per room), T7's extra is 33.5 ms, or **0.8%**. Full table in §5 and `tools/bake_t7t8.out`.

**Does the CTS still test each vendor's own bake? Yes.** Families 1–12 load pre-baked golden scenes (with a SHA-256), so they test the implementation alone. Family 13 bakes the same source meshes with the vendor's own tool. The result must load, show 0 leaks, and match the golden acoustics within one ISO 3382-1 JND. It is not held to bit-exactness, so vendors can build better trees.

**Slide deck.** The visual version of this report is the "Sonoral and AcoustX V2 report" deck (14 slides): https://claude.ai/artifact/PcH5pK5n47RutfV8GLFtRA

---

## 10. How the figures were made

- [`tools/sonoral_model.py`](tools/sonoral_model.py) → `sonoral_model.out`: energy, latency and memory model. Sections are numbered by round: R5 measured locality, R8/R12b SoRT figures, R9 per-tier power, R12 Horizon Tail. Constants are cited inline: V1-derived 42 steps per path; SRAM 0.02–0.05 pJ/bit; 30% overhead.
- [`tools/bake_bench.py`](tools/bake_bench.py) (decimation, edges, modal solve) and [`tools/bake_t7t8.c`](tools/bake_t7t8.c) (T7/T8 builds using SoRT's `trace3.c`): measured on this container.
- [`tools/ablx_size.py`](tools/ablx_size.py): `.ablx` V2 layout sizes.
- Locality, leak shares and door accuracy were measured by SoRT (`sort/tools/locality/`). Klangkerne figures come from its rounds 6–14 and are cited, not re-derived.
- Real-world facts were checked against sources: Atmos 128 objects (PC); DTS:X 32; MPEG-H L1–L5; Sony 360RA 10/16/24 objects (Sony guideline PDF); SOFA = AES69; ISO 3382-1 JNDs; Woodworth ITD.

## 11. File index

[sonoral-v2-summary.md](sonoral-v2-summary.md) (one page) · [FIGURES.md](FIGURES.md) (latest values) · round files: [sonoral.md](sonoral.md), [sonoral-round-2.md](sonoral-round-2.md) … [sonoral-round-15.md](sonoral-round-15.md), [round-9.md](round-9.md); [acoustx.md](acoustx.md), [acoustx-round-2.md](acoustx-round-2.md) … [acoustx-round-16.md](acoustx-round-16.md) · [ablx-v2.md](ablx-v2.md) · [acx_v13.h](acoustx-v13/acx_v13.h).
