# Kache Kore round 7: sourced latency split, GPU hit, 488k context under load (PROPOSED)

> **REJECTED (Francis, Dec 18, 11:03 UTC).** Every proposal in this file is rejected. Only Francis's own decisions stand (tiers, central placement, sizes, Heat-Aware Refresh Ladder; see `V1-AUDIT.md` §4). The verbatim V1 audit is `V1-AUDIT.md`.

Status: PROPOSED, Dec 18 2026. Docs only, product voice, no page plan. `kache_round7.py` prints every number here (output in `kache_round7.out`). It reads CACTI 7 runs saved in `cacti/` (config and output for each). This round answers the coordinator's second review on Dec 18. Tags: `S` sourced, `A` assumption made here.

## 1. Where the hit time goes, sourced

Sources:
- **CACTI 7** (HP Labs; built here from the Software Heritage archive; 22 nm is its smallest node). The run is one Kache bank: 12 MB, 16-way, 64 B lines, global wires (`S`).
  - Access is 2.29 ns on 18.7 mm².
  - Data side: array core 0.72 ns plus in-bank H-tree wire 1.49 ns.
  - Tag side: array core 0.11 ns, compare 0.017 ns, H-tree 0.62 ns.
  - Global repeated wire: **105 ps/mm** delay-optimal, or 137 ps/mm with CACTI's own 30% H-tree penalty.
  - A 1 MB bank built the same way: data core 0.35 ns.
- **On-chip transmission line:** Chang, Yue and Wong (Stanford), VLSI Symposium 2002, "Near Speed-of-Light On-Chip Electrical Interconnect". They measured 278 ps over a 20 mm line in 0.18 µm, which is about 14 ps/mm all-in (`S`). Its use for caches comes from Beckmann and Wood, "TLC: Transmission Line Caches", MICRO 2003 (`S`).
- **Scaling to V2** (`A`):
  - The V2 bank is 0.72 mm² (round 6), so in-bank wire length scales by √(0.72 / 18.7) = 0.196.
  - Array-core delays stay at the 22 nm values. That is conservative.
  - Wire speed per mm stays at the 22 nm value. Wires do not get faster at smaller nodes.
- V2 bank, after scaling: tag lookup 0.25 ns, data read 1.01 ns, near-port 1 MB-class bank 0.48 ns.

The sourced no-lever CPU hit is 3.95–4.45 ns, against round 2's 4.10 ns. The total held, but the split moved:

| Part | Round 2 (unsourced) | Sourced |
|---|---|---|
| Miss detect and queue | 0.50 | 0.50 (`A`, unchanged) |
| FOveros hops, CPU circuit path | 0.20 | 0.20 |
| **Tag lookup** | **1.00** | **0.25** (CACTI tag core + compare + scaled H-tree) |
| **On-die route, 2 × 8 mm** | **1.10** (69 ps/mm) | **1.68–2.19** (105–137 ps/mm, CACTI) |
| Bank read | 1.00 | 1.01 (CACTI data core + scaled H-tree) |
| Requester fill | 0.30 | 0.30 |

Round 2 overstated the tag and understated the wire. Wire is the biggest term, which is why the levers below cut wire.

## 2. Hits with each lever (ns)

| Levers | CPU | GPU, packet path | GPU, circuit path (H5) |
|---|---|---|---|
| Sourced, no levers | 3.95–4.45 | 5.31–5.82 | 4.31–4.82 |
| H1 Alloyed Tags | 3.71–4.22 | 5.08–5.59 | 4.08–4.59 |
| **H1 + H2 Near-Port Banks** | **2.45–2.58** | 3.82–3.94 | 2.82–2.94 |
| H1 + H2 + H3 Early Probe | 2.20–2.33 | 3.57–3.69 | 2.57–2.69 |
| H1–H4 fast near-port bank | 1.67–1.80 | 3.04–3.16 | **2.04–2.16** |
| H1 + H6 Express Lines, any bank | 2.25 | 3.62 | 2.62 |

- **CPU:** round 6's 2.38 ns for H1 + H2 becomes **2.45–2.58 ns** sourced. The ~2.5 ns headline holds.
- **GPU toward the CPU figure:** on the same levers, the GPU sits 0.37 ns above the CPU on a circuit path. That gap is photonic flight over the 36.6 mm B6c GPU-to-Kache distance (floorplan summary). It is 1.37 ns on the packet path. Two steps close it:
  1. **H5:** GPU Kache traffic takes a reserved circuit path. This removes the 0.5 ns router stage each way.
  2. **GPU-corner near-port banks with the H4 macro:** B6c puts every E1080 at a Kache corner. The GPU-hot set sits in the fast banks at that corner.
  With H1–H5, the GPU hit is **2.04–2.16 ns**, at or below the CPU's 2.45–2.58 ns on H1 + H2. The GPU reaches the CPU figure.
- **H6 Express Lines (new, proposed):** transmission lines on the thick top metal, from each port to each bank cluster, as in TLC (MICRO 2003). Any bank, near or far, is then 2.25 ns from the CPU. The cost is metal: TLC's lines are 2–3 µm wide with 2–3 µm spacing, in stripline between reference planes. About 600 lines per port (a 64 B line plus address) is about 2.4–3.6 mm of width per direction per port (`A`). Near-Port Banks already give most of the gain for the hot set, so H6 is an option for Francis, not the default.

## 3. The 488k context: precision, and what happens under Druid load

- **Precision: FP4.** This is the kept XMX5 paged FP4 KV format: 32 KB per token for an 8B model (Llama-3-8B shape). At FP8, the same 16 GB holds 244k tokens.
- **Correction to round 6:** 488k does not need all 16 GB of Kache. The fastest placement is the balanced split from round 5, which keeps **10.7 GB** of the 16 GB of KV in Kache and the rest in ZAM. That gives **4,500 tok/s**. Round 6's 3,000 tok/s was for all KV in Kache, which is slower.
- **Room under load** (X9, 16 GB). Pinned in every case: the 64 MB idle-kept set (glyph tier inside it), the HNPU 3B pin (1.6 GB) and the LPNPU 1B slice (0.7 GB). (Round 8: X9 only. Core i500 has no NPU and no pins; see ROUND8-FAMILY-AUDIT.md §4.)

| Concurrent load | KV room | KV kept in Kache | Speed | Memory energy per token | Eviction |
|---|---|---|---|---|---|
| **Druid** (render targets ~0.25 GB `A`, plus 16 MB of L2 parking) | 13.4 GB | 10.7 GB | 4,500 tok/s | ≤121 mJ | **None** |
| Elementalist game, 6 GB working set (`A`) | 7.6 GB | 7.6 GB | 3,400 tok/s | ≤142 mJ | 3.0 GB demoted to ZAM |
| Elementalist game, 10 GB working set (`A`) | 3.6 GB | 3.6 GB | 2,570 tok/s | ≤169 mJ | 7.0 GB demoted to ZAM |

For comparison, all KV in ZAM is 2,100 tok/s and 194 mJ.

- **Druid does not evict the KV.** Its Kache use is small: render targets in Kache (Druid V2 ×1.03) and up to 16 MB of L2 victims per cut (D25).
- **Demotion costs no write-back.** KV pages are written through to ZAM at prefill (the overnight r180 rule, proposed). Demoting a page drops it, and the token rate falls back along the balanced-split curve. It never drops below the all-ZAM baseline.
- HWTD orders demotion by page value. The oldest middle-of-context pages go first, and the attention-sink and recent-window pages stay. This uses the kept XMX5 page tables.

## 4. Open

1. Array-core delays at 04A (kept at 22 nm values here) need a 04A SRAM macro figure. Wire speed per mm is the bigger term and is sourced.
2. The Druid render-target footprint (0.25 GB) and the game working sets (6–10 GB) are assumptions. A per-title trace would set them.
3. H6 metal cost needs the Kache top-metal stack, which is not drawn yet.
