# Backing routes: the 5 boldest V1 GPU and RT claims

Research only, not V2. Each route is a chain of steps. G = grounded (real precedent or plain arithmetic), S = speculative (what has to come true). Marks: **Backed**, **Backed with a reading**, **Extend**.

General-knowledge RTX 5090 figures used below (not fetched this pass): 170 RT cores, 680 tensor cores, 680 TMUs, 2.41 GHz boost, 3,352 AI TOPS (FP4 with sparsity).

## 1. Photonic Ray Mesh (Elementalist)

V1 text: "Photonic Ray Mesh extends Foveros 2.0's tile arbitration — already unifying the raster framebuffer and command queue across ×4 E1080 tiles — to ray and BVH-node dispatch, so all four tiles trade work as one coherent RT engine. On the existing fabric: 448 Tbps, −70% latency vs copper, 0.08 pJ/bit."

| Step | | Basis |
|---|---|---|
| A photonic package fabric at ~100 Tbps class exists | G | Lightmatter Passage M1000: 114 Tbps total optical, 256 fibres × 448 Gbps, 8-λ WDM, 7,735 mm² package (BusinessWire, summer 2025) |
| 448 Tbps is ~3.9× M1000 | S | more λ per fibre (8 → 16–32) or more fibres; same lineage |
| Ray traffic fits easily | G (arithmetic) | a ray packet ≈ 48 B (origin 12, dir 12, t-range 8, id/payload 16). 100 Grays/s crossing tiles = 4.8 TB/s = 38.4 Tbps = **8.6% of 448 Tbps** |
| Energy is trivial | G (arithmetic) | 38.4 Tbps × 0.08 pJ/bit ≈ **3.1 W** |
| Ray forwarding between partitions works | G | ray-forwarding / treelet-queue research (Aila & Karras treelets 2010; distributed ray queues in multi-node renderers) |
| Latency hidden by ray queues | S | RT is already latency-tolerant (thousands of rays in flight per core) |

Mark: **Backed.** The bandwidth claim has ~10× headroom over the traffic it must carry. Extend: state the ray-packet size and cross-tile ray rate on the product, so the 448 Tbps has a visible job.

## 2. 26.8× RT (×4 E1080 vs RTX 5090)

| Step | | Basis |
|---|---|---|
| 26.8 = 6.7 × 4 | G (arithmetic) | page per-tile 6.7× effective, ×4 tiles |
| Raw per tile 4.2× | G (arithmetic) | 880 RTU5 × 2.5 GHz vs 170 × 2.41 GHz = **5.37× unit-clocks**; 4.2× raw means each RTU5 ≈ **0.78 of a Blackwell RT core per clock**, a conservative unit |
| Effective/raw = 1.6× | S | page credits HW BVH build/refit and ray sorting; precedent for sort gains: Intel Thread Sorting Unit (Xe-HPG), NVIDIA SER (Ada) ~1.2–2× in shader-divergent scenes |
| ×4 scales linearly | S | needs item 1 (Photonic Ray Mesh) and a shared BVH in one memory pool (ZAM) |

Mark: **Backed with a reading.** The unit count alone gives 5.4× per tile, more than the 4.2× raw claimed, so the per-tile number is modest. The ×4 linear scaling is the one S step. Extend: quote a scaling efficiency (e.g. ≥95% of 4×) tied to the ray mesh.

## 3. Four tiles act as "one GPU"

| Step | | Basis |
|---|---|---|
| Two-die GPU presented as one | G | NVIDIA B200: 2 dies, 10 TB/s NV-HBI, "unified single GPU" (nvidia.com Blackwell page) |
| Multi-die fused GPU in consumer silicon | G | Apple M-series Ultra: UltraFusion ~2.5 TB/s (general knowledge) |
| 8 compute dies as one device | G | AMD MI300X: 8 XCDs on Infinity Fabric (general knowledge) |
| V1 GPU bisection 3.2 TB/s | G (page) | below B200's 10 TB/s for 2 dies, while the platform fabric is 448 Tbps = **56 TB/s**; GPU bisection uses ~5.7% of it |
| Unified framebuffer + command queue | G (page) | already stated on Elementalist |

Mark: **Backed** for the concept (three shipping precedents). **Extend:** the 3.2 TB/s GPU bisection is the weakest number on the page; the fabric already carries 56 TB/s, so a larger GPU share would put Eventide above B200 per die-pair.

## 4. 67,830 TOPS (×4 E1080)

| Step | | Basis |
|---|---|---|
| 67,830 = 1,760 XMX5 × 9.635 × 4 | G (arithmetic) | 16,958 TOPS per tile |
| Per unit per clock | G (arithmetic) | 9.635 TOPS ÷ 2.5 GHz = **3,854 ops/clk/XMX5** |
| Blackwell reference | G (general knowledge) | 3,352 TOPS ÷ (680 × 2.41 GHz) = **2,045 ops/clk/tensor core** (FP4, sparse) |
| Ratio 1.88× per unit | S | page says XMX5 = "2× TOPS/unit vs XMX2 per clock", "INT2 / FP4 native sub-byte", sparsity "up to 1.8×" |
| Per tile vs 5090 = 5.06× | G (arithmetic) | 16,958 / 3,352 |

Mark: **Backed with a reading:** 67,830 reads as an FP4-with-sparsity count, the same basis as NVIDIA's 3,352. Read that way, each XMX5 is ~1.9× a Blackwell tensor core per clock, which the page's 2×-per-unit line supports. Extend: name the precision and sparsity basis next to the number (open question already logged).

## 5. "16 TMUs per core at 2× rate"

This figure is **not in V1**. V1 Elementalist has 4 TMUs/core: 880 TMUs/tile × 2.5 GHz = 2,200 GT/s per tile. The 16-at-2× figure comes from later design discussion; this file gives arithmetic only and does not touch those docs.

| Step | | Basis |
|---|---|---|
| Rate | G (arithmetic) | 220 cores × 16 × 2 × 2.5 GHz = **17,600 GT/s per tile** (8× V1) |
| vs RTX 5090 | G (arithmetic) | 680 × 2.41 = ~1,639 GT/s, so ~10.7× per tile |
| 2× sampler rate | S | double-pumped filter pipes; precedent: full-rate FP16/RGBA16F filtering moves (general knowledge); area is the cost |
| Feed | S | 17,600 GT/s × ~4 B compressed texel ≈ 70 TB/s per tile from L1/texture cache; must be cache-hit dominated (ZAM can't feed it) |

Mark: arithmetic **Backed**; the feed is the S step. V1's own 2,200 GT/s is ~1.34× a 5090 per tile and is **Backed** on unit count alone.

## Summary

| Claim | Mark | The one step that must come true |
|---|---|---|
| Photonic Ray Mesh | Backed | 448 Tbps ≈ 3.9× M1000 |
| 26.8× RT | Backed with a reading | ~linear ×4 scaling |
| 4 tiles = one GPU | Backed (Extend 3.2 TB/s) | bisection share of the 56 TB/s fabric |
| 67,830 TOPS | Backed with a reading | FP4 + sparsity basis, ~1.9× tensor core/clk |
| 16 TMUs at 2× (not V1) | arithmetic Backed | ~70 TB/s/tile texture cache feed |
