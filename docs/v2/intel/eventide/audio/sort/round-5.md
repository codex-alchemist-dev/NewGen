# SoRT V2 round 5: measured source-test cost, two adversarial scenes, Horizon Tail shares

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

Status: **Proposed, awaiting Francis.** The coordinator asked for this round on Dec 17:
- Turn the S6 source-test cost (25%, an estimate in round 4) into a measured trace.
- Run an adversarial scene: dense foliage or a cluttered open-plan office. Both were run.

The Sonoral thread asked for the Horizon Tail shares for AcoustX X28 Zone Streaming.

Tools, all in `tools/locality/`:

`trace3.c` gained four things:
- listener-out source tests (`NSRC`);
- scenes 3 (office) and 4 (forest);
- T8 foliage volumes (`FOLV`);
- Horizon Tail counters (`HZ`).

Outputs and scripts:

| Output | Script | Gains file |
|---|---|---|
| `round5_sources.out` | `round5_sources.py` | `round5_sources_gain.out` |
| `round5_scenes.out` | `round5_scenes.py` | `round5_scenes_gain.out` |
| `round5_horizon.out` | — | — |

Energy model unchanged from rounds 3–4. Every run uses the SAH tree (T7) and config I (T1 Morton sort + T2 wavefront + T3 bounce LOD + 64 KB L0), unless a row says otherwise.

## 1. S6 source tests, measured

Setup:
- Listener-out paths. V1's listener.h is "listener-out", so every path starts at the listener.
- Each traced segment also walks a small BVH8 of source spheres (r = 0.5 m, 80 B nodes, 64 B leaves of 4 spheres). The tree is rebuilt every block.
- Source fetches go through the same L0 / S5 / Atom store as the scene, under their own keys. Scene and source traffic are priced with their own hit mixes.

| Sources tested | Rooms: added energy / gain | Museum | Urban | Atom added energy (rooms / museum / urban) |
|---|---|---|---|---|
| none (listener-out baseline) | 0 / **150×** | 0 / **150×** | 0 / **138×** | 0 / 0 / 0 |
| 64 | +14% / 132× | +12% / 134× | +17% / 118× | +10 / +8 / +7% |
| **256 (= 1,024 sources clustered at 5° / 2 dB)** | **+34% / 112×** | **+23% / 122×** | **+18% / 117×** | +26 / +17 / +7% |
| 1,024 unclustered | +79% / 84× | +49% / 101× | +29% / 108× | +61 / +36 / +12% |
| 4,096 unclustered | +156% / 59× | +80% / 83× | +43% / 97× | +120 / +58 / +19% |

**What this says:**
- **The measured cost of 256 voices is +18% to +34%.** Round 4 estimated 25%. Rooms is worst: sources spread across many small rooms put several sphere leaves near most segments.
- **Clustering is worth it.** 1,024 sources cost +29–79% unclustered and +18–34% clustered to 256 voices, which recovers 11–28 points of gain.
- **Source traffic never leaves L0:** 99.5–99.96% hits. The cost is node visits (4–35 per path) and logic, not memory. So the lever is fewer visits, not a cache.
- **Listener-out by itself raises the scene gain** (rooms 145 → 150×, urban 126 → 138×), because every path starts at one point. Round 4's figures used a 50/50 mix of compat.h (source-out) and listener.h paths, so round 4 stays the conservative figure.
- **Option (estimate, not traced):** pin the top two levels of the source tree (≤9 nodes, ≤720 B) in a per-lane register buffer instead of fetching them from L0. At an assumed ~0.005 pJ/bit, the rooms 256-voice cost falls from +34% to about +22%. Cost: ~1 KB of flops per lane, 36 KB per die.

## 2. Adversarial scenes

| Scene | Content | Triangles (fine / coarse) | BVH8 (SAH) |
|---|---|---|---|
| 3. **Office clutter** | 60 × 40 m floor plate, 3 m ceiling with 280 light fixtures, 8 round pillars, 20 glass partitions, 240 desks (top + 4 legs), chairs (seat, back, 5 legs), monitors, cable trays, 40 potted plants with leaf cards | 0.20 M / 0.07 M | 1.3 MB |
| 4. **Forest, leaf cards** | 160 × 160 m, 560 trees (trunk, 6 branches, 900 leaf cards each), 1,200 bushes (60 cards each), ground | 1.92 M / 0.41 M | 14.9 MB |
| 4 + **T8** | Same forest, with each canopy and bush baked as a low-poly scattering volume (ellipsoid shell, 192 / 64 triangles) | 0.95 M / 0.17 M | 7.3 MB |

| Config | Office: R4 / Atom | Forest, cards: R4 / Atom | Forest, T8: R4 / Atom |
|---|---|---|---|
| Unsorted | 124× / 24× | 49× / 5× | 90× / 12× |
| R4 (round-2 sort) | 140× / 42× | 55× / 7× | 97× / 18× |
| **I** | **160× / 70×** | **80× / 11×** | **121× / 32×** |
| I, strict T3 | 147× / 54× | 64× / 8× | 106× / 24× |
| K (Atom, path at a time) | 149× / 53× | 70× / 8× | 110× / 20× |

Hit rates for config I:

| | R4: L0 / S5 / bLLC | Atom: DRAM share |
|---|---|---|
| Office | 95.5 / 4.3 / 0.14 % | — |
| Forest, cards | 81.0 / 13.9 / 5.09 % | 8.6% |
| Forest, T8 | 90.5 / 8.2 / 1.29 % | 2.6% |

**What this says:**
- **Clutter is not adversarial with an SAH tree.** The office gains 160×, the best of all five scenes: it is one 1.3 MB room that S5 holds whole, and SAH wraps the small parts tightly.
- **Foliage is the true adversary. It is the new worst scene: 80× on R4 and 11× on Atom.** Rays slip through gaps in the canopy and fly tens of metres, so the bLLC share is 5% and Atom's DRAM share 8.6%. Atom's store cannot hold it.
- **T8 restores it to 121× (R4) and 32× (Atom).**

**T8. Foliage as scattering volumes in the acoustic proxy.**
- **What.** The bake tool replaces leaf-card canopies and bushes with closed low-poly volumes. Rays crossing a volume take frequency-dependent attenuation from ISO 9613-2 Annex A (foliage: about 1–3 dB per band for 10–20 m of foliage, then 0.02–0.12 dB/m by octave band up to 200 m).
- **V1 check.** V1's Distance Attenuation resolver already holds "1/r + ISO 9613 in ROM", so the coefficients are already on the die. V1 decimates the graphics mesh 250:1, and a canopy of cards is the part of the mesh least worth keeping as geometry.
- **Precedent.** ISO 9613-2:1996 Annex A (attenuation through foliage). Volumetric vegetation models in outdoor sound propagation (e.g. Harmonoise / Nord2000 vegetation terms).
- **Cost.** None on silicon; bake time only.
- **Must come true.** An accuracy check of volume vs cards on a forest echogram. **Not done yet:** in this trace the volumes scatter at their surface. A transmitting volume crosses two faces instead of one, which should change locality little.

**Worst of five scenes:**

| | R4 (Kache tiers) | Atom |
|---|---|---|
| T7 only | ~80× (forest) | ~11× (forest) |
| **T7 + T8** | **~121× (forest)**, then museum 125× | **~32× (forest)**, then urban 36× |

## 3. Horizon Tail shares (for Sonoral, AcoustX X28)

Setup:
- Zones per scene: rooms (6 × 5 m), halls (20 × 14 m), city blocks (42 × 42 m), office bays (10 × 10 m), forest cells (20 × 20 m).
- Resident set: the N zones whose centres are nearest the listener.
- A path leaves at the first segment whose hit point lies in a non-resident zone. That segment and every later one count as outside: Horizon Tail would hand them to the zone's RT60 prior.
- Path energy per segment is 0.88^bounce.
- Listener-out paths, 50,000 per block.

| Scene | Steps outside, N = 4 (3 / 16 bounces) | Energy outside, N = 4 (3 / 16) | Steps outside, N = 15 (3 / 16) | Energy outside, N = 15 (3 / 16) |
|---|---|---|---|---|
| Rooms | 12.7 / 46.3 % | 10.5 / 33.4 % | 0.9 / 4.3 % | 0.6 / 2.6 % |
| Museum | 24.1 / 75.0 % | 18.1 / 57.2 % | 0.1 / 4.1 % | 0.04 / 2.1 % |
| Urban | 15.4 / 43.8 % | 11.9 / 30.0 % | 3.6 / 13.8 % | 2.7 / 8.4 % |
| Office | 19.3 / 46.2 % | 14.1 / 34.6 % | 4.9 / 12.8 % | 3.4 / 9.0 % |
| Forest (cards) | 21.6 / 26.9 % | 16.3 / 20.7 % | 10.1 / 12.9 % | 6.9 / 9.0 % |

**What this says:**
- **N = 15 (S5 tiers): Horizon Tail is a minor term for V1's 3 bounces.** It carries 0.04–3.4% of path energy in rooms, museum, urban and office, and 6.9% in the forest. With 16-bounce late paths it rises to 2–9%.
- **N = 4 (Atom's store): it carries real energy.** It takes 10–18% of path energy at 3 bounces and 21–57% at 16 bounces. On Atom the zone's RT60 prior shapes the tail, so its accuracy matters there.
- Steps outside exceed energy outside in every case. Horizon Tail cuts more traversal work than it cuts energy, which is the right way round for Atom.
- **Limit.** "Energy" is path energy (0.88 per bounce). It is not weighted by where the sources sit or by 1/r at the receiver, so a source inside the resident set would weigh near-field paths more.

## Summary for the coordinator

| Item | Figure |
|---|---|
| S6, 256 voices (1,024 clustered), measured | +18–34% ray energy. Config I: 112–122× (listener-out) |
| S6, 1,024 unclustered | +29–79% |
| Office clutter | 160× R4 / 70× Atom (best scene) |
| Forest leaf cards | **80× R4 / 11× Atom (new worst)** |
| Forest + T8 volumes | 121× R4 / 32× Atom |
| Worst of five, T7 + T8 | ~121× R4, ~32× Atom |
| Horizon Tail energy share, N = 15 / N = 4, 3 bounces | 0.04–6.9% / 10–18% |

## Limits (flagged)

- T8 accuracy is not yet checked.
- The source-sphere radius (0.5 m) sets how many leaves a segment touches. The register-buffer option is an estimate.
- Synthetic scenes; clock-replacement caches; the per-bit energies and the 6 pJ logic figure are estimates, as in rounds 2–4.
