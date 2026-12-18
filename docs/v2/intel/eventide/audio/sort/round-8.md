# SoRT V2 round 8: answers to the coordinator's review challenges

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

> **REJECTED pitch (Francis, Dec 18 2026)** for rev 1 of the report; figures here are unchanged by the family memory audit (see V2-REPORT.md §0).

Status: **Proposed, awaiting Francis.** Dec 18 2026.

The coordinator asked for seven things (Dec 18 04:18 UTC). Each section below answers one, with figures measured in the same simulator and energy model as rounds 3–7, unless marked as an estimate.

Tools in `tools/locality/`:
- `trace3.c` gains four switches, read from the environment: `NODEB` (bytes per node in every cache), `QB` (child-plane bits; boxes are rounded outward the way a compressed wide BVH stores them), `ASTKB` (Atom store size) and `NL` (lanes). Defaults reproduce rounds 4–7.
- `round8_gain.py` → `round8_gain.out` (node formats and lanes, from `round8_nodes.out`).
- `round8_src_dyn.py` → `round8_src_dyn_gain.out` (sources and crowds, from `round8_src_dyn.out`).
- Every run: config I + T7 SAH + LOD skin, 198,000 paths × 3 bounces, blocks 2–4 measured.

## Answers at a glance

| Challenge | Answer |
|---|---|
| ≥100× worst at any source count? | **Yes, with T9 below: 164× worst** (forest, 256 voices). Without T9, 103× worst at 256 voices, but 89× at 1,024 unclustered sources. |
| Wide BVH + compressed treelets | **T9: 48 B treelet nodes with 6-bit child planes and reduced-precision box testers.** Worst of five scenes goes from 120× to **195×** (155× if the box tester saves nothing). |
| Lanes 40 / 48 | Efficiency is unchanged (within 1%). Throughput rises +11% / +33%. Worth it only with T9, when power allows more paths than 36 lanes can trace. |
| Does T8 keep V1's ray-traced point? | Yes. Rays are still traced, through the foliage volume instead of past each leaf. Without the bake fit, gain is the same and C50 stays inside the JND. Without T8 at all (leaf cards): 80×, or **139× with T9**. |
| Crowds-only gain | 1,024 walking people, no doors: **105–109×** today, **186–195× with T9**. Atom 33–55×, **58–106× with T9**. |
| Destruction, openings, latency, refit | Carve boxes bridge arbitrary destruction until S9 rebuilds the chunk (a few blocks). No limit on openings per zone, or on doors swinging at once (8 shared τ levels, ±0.8 dB). Toggle-to-ear ≤5.7 ms. Refit ≤0.56 ms and ~0.8 mW. |
| Atom to 50× | **Yes with T9: worst of five 60×** (forest), crowds 58–106×, 256 voices 69–180×. Only leaf-card forests stay below (20×). |

## 1. T9: compressed treelet nodes (new proposal)

**Why it works.** The energy breakdown shows where the remaining cost sits. In the rooms scene, each node visit costs ~13.9 pJ of L0 fetch (80 B × 0.02 pJ/bit + misses) plus 6 pJ of box-test logic. Fetching the node from the tiny L0, not the far memory, is now the biggest term. So making the node smaller pays directly.

**What.**
- The acoustic BLAS keeps its 8-wide nodes (already wide; V1's BVH is BVH8-class). Each node stores its own box once, and its children as **6-bit planes** relative to that box, on a power-of-two grid. Child pointers are implicit in the treelet layout.
- 8 children × 6 planes × 6 bits = 36 B, plus 8 B of child metadata and 4 B of header = **48 B per node**, against 80 B for today's compressed wide BVH node.
- The box testers work on the 6-bit planes directly (a shift and an add rebuild each plane). Priced at **2.5 pJ** per 8-wide test against 6 pJ for full precision. That is an estimate; the conservative case keeps 6 pJ.
- Leaves are unchanged.

**Measured** (`round8_gain.out`):

| Scene | Today (80 B, 6 pJ) R4 / Atom | 80 B at 8-bit planes | **T9 48 B, 6-bit, 2.5 pJ** R4 / Atom | T9 bytes only (6 pJ) R4 / Atom | 40 B, 4-bit |
|---|---|---|---|---|---|
| Rooms | 143× / 65× | 140× / 63× | **251× / 121×** | 192× / 105× | 245× / 125× |
| Museum | 125× / 46× | 123× / 45× | **231× / 87×** | 180× / 78× | 216× / 86× |
| Urban | 126× / 36× | 123× / 36× | **213× / 63×** | 170× / 59× | 184× / 59× |
| Office | 161× / 71× | 157× / 69× | **273× / 134×** | 210× / 117× | 256× / 137× |
| Forest, T8 volumes | 120× / 32× | 115× / 31× | **195× / 60×** | 155× / 55× | 183× / 60× |
| Forest, leaf cards | 80× / 11× | 79× / 11× | **139× / 20×** | 117× / 19× | 128× / 19× |
| **Worst of five (T8 forest)** | **120× / 32×** | 115× / 31× | **195× / 60×** | **155× / 55×** | 183× / 59× |

- 6-bit planes loosen boxes a little: node visits rise 3–14% (rooms 30.5 → 31.8; forest 30.6 → 35.0). The 40% smaller node more than pays for it.
- 4-bit planes (40 B) go too far: visits rise 22–47% and the gain falls back. **6 bits is the sweet spot.**
- Smaller nodes also fit more of the tree in every cache: bLLC traffic in rooms drops from 0.32% to 0.12% of fetches, and Atom's DRAM traffic from 0.98% to 0.75%.
- **Wider than 8.** Not run. A 16-wide node doubles the bytes per visit to save roughly one level of a ~5-level walk; Ylitie et al. found 8-wide the best point on GPUs, and T9 attacks the same bytes more cheaply.

**V1 check.** The acoustic BLAS (.ablx) is SoRT's own decimated tree; the GPU's BVH is untouched, and the shared TLAS only points into it. V1 already bakes the .ablx, and S9 builds trees on the Symbiotic BVH Pipeline, so the builder writes the new format. No V1 rule changes. The tree also shrinks ~40% in bLLC.

**Cost.** No added area: the node is smaller and the 6-bit box tester is smaller than the full-precision one. The format is new, so the bake tool and S9 builder change.

**Precedent.** Ylitie, Karras & Laine, "Efficient Incoherent Ray Traversal on GPUs Through Compressed Wide BVHs" (HPG 2017): 80 B 8-wide nodes with 8-bit planes. Keely, "Reduced Precision for Hardware Ray Tracing in GPUs" (HPG 2014): low-precision box tests in a hardware traversal unit. Aila & Karras, "Architecture Considerations for Tracing Incoherent Rays" (HPG 2010): treelets.

**What must come true.** The 6-bit box tester costs ≤2.5 pJ on 04A near the floor. If it saves nothing, T9 still gives 155× / 55× worst of five.

## 2. Is the headline ≥100× worst at any source count?

S6 clusters any number of sources into ~256 voices (round 4: 1,024 sources → 253–283 voices at 5° / 2 dB). So "any source count" means 256 voices, plus the unclustered case as a stress test. Listener-out paths (`round8_src_dyn_gain.out`):

| Scene | Today, 256 voices | Today, 1,024 unclustered | **T9, 256 voices** | **T9, 1,024 unclustered** | T9 Atom, 256 / 1,024 |
|---|---|---|---|---|---|
| Rooms | 114× | 90× | **183×** | **141×** | 178× / 138× |
| Museum | 121× | 107× | **196×** | **164×** | 180× / 151× |
| Urban | 118× | 108× | **203×** | **186×** | 86× / 83× |
| Office | 121× | 100× | **194×** | **155×** | 128× / 109× |
| Forest, T8 | 103× | 89× | **164×** | **139×** | 69× / 64× |
| **Worst** | **103×** | **89×** | **164×** | **139×** | **69× / 64×** |

- **Today, ≥100× holds at 256 voices (103×) but not at 1,024 unclustered sources (89×).**
- **With T9, every measured case is ≥139×**, including 1,024 unclustered sources and the leaf-card forest without T8 (139×).
- Source tests take a larger share with T9 (+19–42% at 256 voices against +15–32%), because the scene walk got cheaper and the source spheres did not.
- **Proposed headline (with T9):** "about 160× worst case at any source count", backed by 164× at 256 voices; 139× is the floor of every case measured.

## 3. Lanes at 40 and 48

| Lanes | Gain (all six scenes) | Throughput per die | Paths per block | Added area vs 36 |
|---|---|---|---|---|
| 36 (round 4) | as §1 | ~9.4 G steps/s | ~800,000 | — |
| 40 | within 1% of 32/36 | ~10.4 G steps/s | ~890,000 | +~0.05–0.1 mm² |
| 48 | within 1% of 32/36 | ~12.5 G steps/s | ~1,070,000 | +~0.14–0.29 mm² |

- Measured: rooms 143/143/142×, museum 125×, urban 126×, forest 120× at 32/40/48 lanes. Each lane has its own L0, so more lanes neither help nor hurt locality.
- Lane area: 64 KB L0 (~0.01 mm² with periphery) plus lane logic (~0.002–0.014 mm²) ≈ 0.012–0.024 mm² per lane.
- **When it pays.** Inside V1's 210 mW traversal share, the power cap allows 120 × 6,144 ≈ 740,000 paths per block today, which is below what 36 lanes can trace. Extra lanes add nothing. With T9 at 195×, the power cap allows ~1.2 M paths per block, so **48 lanes become useful (1.07 M)**.
- **Default (proposed):** 36 lanes without T9; 48 lanes if T9 is taken. No efficiency claim rides on lane count.

## 4. Does T8 keep V1's ray-traced point? What is the gain without the bake?

- **Yes.** T8 does not replace tracing with a lookup. Every ray is still traced through the scene. Inside a canopy it samples a free path from σ (Beer–Lambert), reflects off a random leaf normal and keeps going: Monte Carlo ray tracing through a medium instead of past 900 individual cards. V1 already models foliage this way for distance attenuation: "1/r + ISO 9613 in ROM", and ISO 9613-2 Annex A is the foliage term.
- **The "bake" is only a σ fit.** σ comes from leaf area (σ = n·A/2/V) with no bake at all. The bake tool's ×1.15 fit only tightens late energy. Gain is identical either way, since σ barely changes the walk.

| Forest case | R4 gain | Atom gain | Accuracy against the 4-forest mean (round 6) |
|---|---|---|---|
| Leaf cards traced exactly (no T8, no bake) | 80× (**139× with T9**) | 11× (20× with T9) | reference |
| T8, σ from leaf area (no bake) | 120× (**195× with T9**) | 32× (60× with T9) | C50 +0.44 dB (inside 1 dB JND), total −0.27 dB, late −14% |
| T8, σ × 1.15 (bake fit) | same | same | C50 −0.19 dB, 5–50 ms +0.6%, late −2.6% |

- **Default (proposed):** T8 with the leaf-area σ needs no bake; the fit is an option in the bake tool. A title that wants every leaf traced gets 139× with T9.

## 5. Crowds only (no openings)

Round 7's museum and urban rows were already crowds only. Here rooms is added, and all three are re-run on one footing: 1,024 walking people (12,288 triangles), refit every block, no doors, no portals, forward paths.

| Scene | Static (round 8 base) | Crowds, today | **Crowds, T9** | Atom today / **T9** |
|---|---|---|---|---|
| Rooms | 143× | 109× | **195×** | 55× / **106×** |
| Museum | 125× | 105× | **193×** | 41× / **76×** |
| Urban | 126× | 108× | **186×** | 33× / **58×** |

- Crowds cost 13–24% against static. Each path walks 6–11 extra nodes in the movers' small tree, and every refit invalidates those nodes in L0.
- The dynamic tree is refit every block, so its boxes stay exact (not quantized) in the T9 runs.

## 6. Destruction, openings per zone, toggle latency, refit cost

**Arbitrary destruction (not pre-cut).** Pre-cut walls use R2 (portal + debris volume, 0.1 dB of truth, round 7). For a hole anywhere:
1. **Same block: carve box.** The driver writes the hole's bounding box into one of **8 carve-box registers** (8 × 24 B). On a hit, the TE checks the hit point against active carve boxes, the same any-hit style check as the round 6 portal mask, and passes through if inside. A T8 debris volume (σ = S/4/V) fills the box. Cost: one compare set on hits only, 192 B of registers.
2. **A few blocks later: S9 rebuild.** The Symbiotic BVH Pipeline rebuilds that chunk's acoustic BLAS from the game's new mesh, which the GPU already rebuilds for graphics. Measured on this CPU, one thread: 1.1 ms for 768 triangles, 5.7 ms for 3,072 (2–3 blocks), 27–29 ms for 12,288 (an upper bound; the simulator's SAH builder is slow). Then the carve box is freed.
- **Error while bridged (estimate, geometry only).** The box opens more area than the hole: +1.0 dB for a round hole (box/circle = 4/π), up to +3 dB for a ragged hole half the box's area. This lasts only until the rebuild lands, against V1's −39 dB stale proxy "until the next bake".
- **What must come true.** Titles report destroyed regions to listener.h as boxes (engines already have them for physics).

**Openings per zone.**
- V1's Material LUT has 64 entries (64 × 8 bands × 16 bit = 1 KB). Each opening is a static portal quad whose material index says what it is.
- **Open or closed:** the driver writes the quad's 6-bit material index (portal or wall material). **No limit per zone**: any number of quads, and the 64-bit residency mask covers 64 zones.
- **Mid-swing doors (partial τ):** 8 reserved LUT entries hold **8 shared τ levels**, spaced evenly in dB from 1/16 to 0.9 (each step ×1.46, 1.6 dB). A swinging door's quad points at the nearest level; below 1/16 (under ~6°) it reads as closed. **Any number of doors may swing at once.** Quantization error is ≤±0.8 dB, the same size as R1's own 0.3–0.9 dB error against real door geometry.
- So the LUT holds 54 materials + 1 portal entry + 8 τ levels + 1 spare, out of V1's 64. (Superseded Dec 18: the LUT is 8 KB with 128 entries; see [round-10-lut.md](round-10-lut.md).)
- **Flag:** V1 does not say how many of the 64 materials a title uses. If titles need all 64, the τ levels come from the 16-bit band coefficients' spare range instead (not yet checked).

**Toggle-to-audible latency.**
- A toggle is a material-index write, not geometry, so it needs no refit. V1's chain is 6.5 ms motion-to-ear including "TLAS refit visibility 0.8 ms"; a toggle skips that step: **≤5.7 ms** toggle-to-ear at the 2.67 ms block (worst case, including waiting for the next block).
- R4's scoped dirty flag flushes the 8-frame IR history only for paths through that opening, so the change is heard in the first block, with no smear.

**Refit cost.**
- Time: 32 µs (768 triangles), 133 µs (3,072), 525–558 µs (12,288) on one CPU thread (round 7). That fits V1's 0.8 ms "TLAS refit visibility" slot. (850–905 µs here, with four simulations sharing the CPU.)
- Energy (estimate): a 12,288-triangle refit reads ~440 KB of triangles and rewrites ~220 KB of nodes in bLLC: ~5.3 Mbit × 0.4 pJ ≈ **2 µJ, ~0.8 mW** if done every block; **~0.26 mW** with R3's 1 cm quantum (0.33 updates per block).
- This runs on the SBP's SPE/LPE cores (V1: "RTU never builds trees"), not on SoRT.

## 7. Atom to 50×

| Atom case | Today | **With T9** |
|---|---|---|
| Rooms / museum / urban / office | 65 / 46 / 36 / 71× | **121 / 87 / 63 / 134×** |
| Forest, T8 | 32× | **60×** |
| **Worst of five** | **32×** | **60×** (55× if the box tester saves nothing) |
| Crowds (1,024 people) | 33–55× | **58–106×** |
| 256 voices (listener-out) | 40–93× | **69–180×** |
| Forest, leaf cards (no T8) | 11× | 20× (still below 50×) |

- **Atom reaches 50× in every case except leaf-card forests**, with no change to its 1 MB store.
- Why Atom gains most: its misses go to DRAM at 4 pJ/bit, so the 40% smaller node and the store holding 1.67× more nodes both cut the costliest term.
- A larger store is not needed for 50×. (`ASTKB` is in the simulator for later checks.)

## 8. Proposals added in this round

| ID | What | Cost | Status |
|---|---|---|---|
| T9 | Compressed treelet nodes: 48 B, 6-bit child planes, reduced-precision box testers | No added area; new .ablx node format in bake tool and S9 builder | proposed |
| L48 | 48 lanes instead of 36, only with T9 | +~0.14–0.29 mm² | proposed (option) |
| D1 | Carve boxes: 8 registers bridge arbitrary destruction until S9 rebuilds the chunk | 192 B registers + hit-time compare | proposed |
| D2 | 8 shared τ levels in the Material LUT for mid-swing doors; open/closed by material-index write; no per-zone limit | 8 of 64 LUT entries | proposed |

## 9. Limits

- The 2.5 pJ reduced-precision box test is an estimate. The bytes-only figures (155× / 55× worst) are the floor.
- Carve-box error is a geometric estimate, not simulated.
- The dynamic tree's boxes are not quantized in these runs.
- Same simulator limits as rounds 3–7: synthetic scenes, 3 bounces, the simulator's own cache model.
