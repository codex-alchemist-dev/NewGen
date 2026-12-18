# .ablx V2: the acoustic BLAS file, byte by byte

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed, round 7 (Dec 17 2026).** Nothing here is Kept. Francis decides. Sizes from [`tools/ablx_size.py`](tools/ablx_size.py) (`.out` beside it). The edge-flag ratio is measured ([`sort/tools/bake/bench.py`](sort/tools/bake/bench.py)); everything else is an estimate.

## V1 framing

- Klangkerne: "The bake emits .ablx — an acoustic BLAS the Traversal Engine walks directly. Each surface carries a 6-bit material index, per-band absorption α as eight 8-bit values, an 8-bit scattering coefficient, and a diffraction-edge flag".
- Sonoral: "Acoustic BLAS 14–60 MB/scene — versus 400 MB–1.2 GB for the graphics BLAS of the same scene (typical decimation 2.1M tris → 8,400-tri proxy, 250:1)".
- AcoustX: "Material coefficient fetch .ablx 48-preset library".

Every V1 field stays. V2 adds fields and packs them tighter.

## Layout (proposed)

| Chunk | Contents | Size |
|---|---|---|
| Header | magic `ABLX`, version 2.0, chunk table, scene bounds, band centres (125 Hz–16 kHz), bake-tool version, decimation ratio | 64 B |
| Nodes | Compressed BVH8 (8-bit quantised child boxes, Ylitie et al. 2017), treelet-ordered so a treelet is one contiguous read | 80 B per node, ~1 node per 21 triangles: **3.8 B/tri** |
| Leaves | Triangles with 16-bit vertices quantised to the leaf box, ~3 per leaf | **18 B/tri** |
| Surface index | 16-bit surface-palette index + 1 flag byte (3 diffraction-edge bits, 1 thin-partition bit for transmission) | **3 B/tri** |
| Surface palette | One entry per unique surface: material index (6-bit in V1, **7-bit** in V2 for the 128-entry table), 8 × 8-bit α, 8-bit scattering, **plus** 8 × 8-bit transmission | 18 B per entry, ≤65,536 entries |
| Edges | One record per flagged diffraction edge: two vertex refs, wedge angle, two quantised face normals; ~35% of edges flagged (measured) | 16 B per edge: **8.4 B/tri** |
| Zones and portals | Per zone: bounds, volume, 8-band RT60 prior + level (AcoustX X25); per portal: two zone ids, area, centre | 64 B per zone, 32 B per portal |
| Material table | The 128-entry LUT image: 86 library + 32 title slots + portal + door levels (AcoustX X12; SoRT round 10) | **8 KB** |
| Klangkerne chunk | Tiefton modal data per zone; format owned by the Klangkerne thread | sized by Klangkerne |

**Surface palette.** V1 stores the surface fields on every surface (about 10 B each). Most surfaces in a level share a handful of materials, so V2 stores each unique combination once and gives every triangle a 16-bit index. Per-triangle surface cost falls from ~10 B to 3 B, even after adding transmission.

## Sizes (proposed)

| | V1 (implied) | V2 |
|---|---|---|
| Bytes per proxy triangle | ~76 B (FP32 vertices 36, surface 10, raw nodes 21, edges 8) | **~33 B** (nodes 4, leaves 18, surface 3, edges 8) |
| V1's 14 MB scene | ~194k proxy triangles (~48 M graphics triangles at 250:1) | **6.1 MB** |
| V1's 60 MB scene | ~830k proxy triangles (~208 M graphics triangles) | **26 MB** |
| Ratio | | **2.3× smaller** |

V1 never states its per-triangle layout, so the V1 column is reconstructed from V1's fields plus a raw-node estimate.

## What the size buys at run time

- **S5 (4 MB, favoured):** 126,000 V2 triangles = **15 rooms** of 8,400 triangles. That is the listener's neighbourhood with room to spare.
- **Atom store (1 MB):** **3.8 rooms**.
- **Refill time:** V1 loads a 1.1 MB HRTF "from ZAM in under 0.2 ms", so ZAM delivers at least 5.5 GB/s. Refilling all of S5 takes **≤0.76 ms**, under one 2.67 ms block. A level transition never costs a block of audio.

## Compatibility

- The AcoustX loader (X21) reads V1 `.ablx` files and converts them at load time. A title shipped with V1 bakes keeps working; it gains V2 speed but not transmission until rebaked.
- The bake tool emits V2 by default.
- V1 check: same file, same role ("an acoustic BLAS the Traversal Engine walks directly"), same per-surface fields, plus transmission.

## Sources

- V1: `Tile/Klangkerne` (.ablx fields), `Technology/Sonoral` (14–60 MB, 250:1, HRTF load), `Technology/AcoustX` (48 presets).
- Ylitie, Karras, Laine, "Efficient Incoherent Ray Traversal on GPUs Through Compressed Wide BVHs" (HPG 2017), cited by SoRT round 2.
