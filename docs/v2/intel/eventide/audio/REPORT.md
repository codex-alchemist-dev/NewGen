# Sonoral™ and AcoustX V2: complete report

> **REJECTED pitch (Francis, Dec 18 2026).** Francis rejected all V2 pitches because many assumed Atom SKUs use ZAM. V1 Atom 500 and Atom Ultra 500 have on-package LPDDR6X only (no ZAM, no Kache Kore); Core i500 has DDR6 (no ZAM) but does have Kache Kore. Francis also ruled that SoRT owns all sound-ray-tracing hardware (Sonoral = the open-source model, AcoustX = the Intel driver). Hardware sections were moved to [sort/](sort/README.md); current hardware figures: [sort/V2-REPORT.md](sort/V2-REPORT.md). Kept below for the record.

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

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#2-sort-v2-at-a-glance-from-audioreportmd). Sonoral cites it; it does not model hardware.

## 3. The pipeline (Sonoral)

**Kept from V1:** one 2.67 ms block, five blocks (TE, DU, BDU, IRA, Material LUT), seven fixed resolvers, listener-out tracing, and the IR landing within one block.

**V2 items** (one line each; detail in the round files). P1–P11, D1 and D2 are SoRT hardware items; their detail moved to [sort/pipeline-and-power.md](sort/pipeline-and-power.md).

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

**Benchmark column.** Moved to SoRT: the hardware benchmark row (power, paths) is in [sort/V2-REPORT.md](sort/V2-REPORT.md). The 0.0% frame-impact line holds because "SoRT never arbitrates" is unchanged.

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

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/horizon-and-bake.md](sort/horizon-and-bake.md#5-bake-v1-the-acoustic-blas-is-a-bake-time-cost-from-audioreportmd). Sonoral cites it; it does not model hardware.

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
| C2 | LUT "8 KB" = 1 KB | V1 arithmetic error, logged; V2 uses 1 KB *(Superseded Dec 18: Francis chose the 8 KB LUT as V1 states; 128 entries × 16 half-octave bands, see [sort/round-10-lut.md](sort/round-10-lut.md).)* |
| C3 | 96M steps/s vs 9 ns bLLC cost | reconciled in SoRT round 2 (logic vs memory-bound rates) |
| C4 | Atom has no Kache Kore, yet the BLAS "lives in shared bLLC" | **Rejected premise (ZAM on Atom).** Atom is LPDDR6X only; SoRT owns the answer: [sort/V2-REPORT.md](sort/V2-REPORT.md) §0 |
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
| Atom BLAS home (C4) | ~~1 MB node store + ZAM~~ **rejected (Atom has no ZAM)**; SoRT owns it | see [sort/V2-REPORT.md](sort/V2-REPORT.md) |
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

> **Moved to SoRT (Dec 18).** The itemised reference-scene power, the Atom power explanation (which wrongly assumed ZAM on Atom), the teleport refill timeline and the bake +1.6% working are hardware. They now live in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#review-answers-moved-from-audioreportmd-9b) and are superseded by [sort/V2-REPORT.md](sort/V2-REPORT.md).

**Does the CTS still test each vendor's own bake? Yes.** Families 1–12 load pre-baked golden scenes (with a SHA-256), so they test the implementation alone. Family 13 bakes the same source meshes with the vendor's own tool. The result must load, show 0 leaks, and match the golden acoustics within one ISO 3382-1 JND. It is not held to bit-exactness, so vendors can build better trees.

**Slide deck.** The visual version of this report is the "Sonoral and AcoustX V2 report" deck (14 slides): https://claude.ai/artifact/PcH5pK5n47RutfV8GLFtRA

---

## 10. How the figures were made

- [`sort/tools/pipeline_model.py`](sort/tools/pipeline_model.py) → `sonoral_model.out`: energy, latency and memory model. Sections are numbered by round: R5 measured locality, R8/R12b SoRT figures, R9 per-tier power, R12 Horizon Tail. Constants are cited inline: V1-derived 42 steps per path; SRAM 0.02–0.05 pJ/bit; 30% overhead.
- [`sort/tools/bake/bench.py`](sort/tools/bake/bench.py) (decimation, edges, modal solve) and [`sort/tools/bake/t7t8.c`](sort/tools/bake/t7t8.c) (T7/T8 builds using SoRT's `trace3.c`): measured on this container.
- [`tools/ablx_size.py`](tools/ablx_size.py): `.ablx` V2 layout sizes.
- Locality, leak shares and door accuracy were measured by SoRT (`sort/tools/locality/`). Klangkerne figures come from its rounds 6–14 and are cited, not re-derived.
- Real-world facts were checked against sources: Atmos 128 objects (PC); DTS:X 32; MPEG-H L1–L5; Sony 360RA 10/16/24 objects (Sony guideline PDF); SOFA = AES69; ISO 3382-1 JNDs; Woodworth ITD.

## 11. File index

[sonoral-v2-summary.md](sonoral-v2-summary.md) (one page) · [FIGURES.md](FIGURES.md) (latest values) · round files: [sonoral.md](sonoral.md), [sonoral-round-2.md](sonoral-round-2.md) … [sonoral-round-15.md](sonoral-round-15.md), [round-9.md](round-9.md); [acoustx.md](acoustx.md), [acoustx-round-2.md](acoustx-round-2.md) … [acoustx-round-16.md](acoustx-round-16.md) · [ablx-v2.md](ablx-v2.md) · [acx_v13.h](acoustx-v13/acx_v13.h).
