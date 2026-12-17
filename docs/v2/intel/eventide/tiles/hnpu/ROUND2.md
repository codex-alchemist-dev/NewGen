# HNPU — V2 round 2: more technology, harder numbers

Status: PROPOSED, docs only, nothing decided. Follows V1: the HNPU stays "the primary AI compute engine" on Intel 04A, 256 TOPS headline, 32 MB scratchpad, HWTD escalation. Every item below adds to that; none changes it.

**Superseded figures (round 10 audit).** Later rounds replace these; use the newer figure:
- §1 INT4/INT2 tok/s assume the INT4/INT2 rates. They hold only when those rates are read as W4A8/W2A8 (`ROUND7-70B-TTFT.md` §0).
- §5 self-speculation figures → `ROUND4`–`ROUND6` (EAGLE-3 τ 6.23, matched heads, adaptive tree).
- §8 → ZAM In-Stack Decode: 70B at about 2,100 tok/s rated and about 3,540 stretch with TME-MK on (`ROUND8-Z4-RECONCILE.md` §1).
- 4k prefill of 0.71 s → 0.57 s / 0.24 s (`ROUND7-70B-TTFT.md` §2).
Read before writing: round 1 (`README.md`), kept Elementalist XMX5 items (`gpu/architecture/elementalist/xmx5.md`, `targets.md`), memory notes (`memory/NOTES.md`), X9 floorplan model (`packaging/floorplan-x9/tiles_x9.json`, `out/tile-node-table.md`).

## 0. Correction to round 1 (area)

Round 1 gave an HNPU area "estimate" of about 70–90 mm². That was wrong and is withdrawn. The X9 floorplan model (currently on hold for re-runs) already sizes the HNPU at **7.1 mm² on 04A** (22 mm² of MAC and vector logic at an N3B anchor, scaled by the 04A 85× logic factor, plus 32 MB of SRAM at the 12.3× SRAM factor, ×1.15 overhead). That gives **36 TOPS/mm²** (INT2). All area figures below use the floorplan model.

New V1-vs-V2 flag: the floorplan's 2 kW "unleashed" scenario books the HNPU at **20 W**. V1 says "~12–14 W turbo". One of the two needs to move. Logged for Francis.

## 1. ZAM Direct: the weight port (extends round-1 P1)

Mechanism: a dedicated HNPU read port into the ZAM controllers, with V1's "HW priority per source tile" giving the HNPU a guaranteed share. Weights stream into the 32 MB scratchpad in double-buffered blocks; hot layers and KV stay in tile SRAM. Page wording, as the coordinator ruled: "7B–13B models run from on-package ZAM, with hot layers and KV in tile SRAM."

Proposed port: **1 TB/s** guaranteed on Core Ultra and above (a fifth of one V2 ZAM stack at ~5.25 TB/s; inside V1's 5–6 TB/s total). **0.25 TB/s** in battery mode. Final figure waits on the ZAM V2 thread.

Decode is bandwidth-bound, so tokens/s = port bandwidth ÷ active weight bytes:

| Model | Precision | Active weights | 0.25 TB/s | 1 TB/s | 4 TB/s (Kache, §3) |
|---|---|---|---|---|---|
| Llama 3.1 8B | INT4 | 4.0 GB | 62 tok/s | **250 tok/s** | 1,000 tok/s |
| Llama 3.1 8B | INT2 | 2.0 GB | 125 | **500** | 2,000 |
| Phi-4 14B | INT4 | 7.3 GB | 34 | 136 | 544 |
| Qwen3-30B-A3B (MoE, 3.3B active) | INT4 | 1.65 GB | 152 | **606** | 2,424 |
| Llama 3.1 70B | INT4 | 35.3 GB | 7 | 28 | does not fit Kache |

Compute never limits decode: 8B at 250 tok/s needs about 4 TOPS, under 2% of the array.

Energy per token from ZAM (corrected in round 3): 8B INT4 is 32 Gbit per token. At the decided 1.2 pJ/bit that is **about 38 mJ**; at the ZAM round 2 rated 0.57 pJ/bit, **about 18 mJ**. (Round 2 first said 58 mJ; that added a separate 0.6 pJ/bit controller term, but the base die and controller are already inside the ZAM per-bit figure.) At a 25 tok/s chat pace, about 0.46 W at the rated figure.

## 2. Long context: FP4 paged KV

Borrowed from the kept XMX5 "paged FP4 KV" item, so the HNPU and GPU share one KV format.
- Llama 3.1 8B at 128k context: KV is 17.2 GB at FP16 and **4.3 GB at FP4**.
- Decode at 128k then reads weights plus KV each token: (4.0 + 4.3) GB at 1 TB/s gives **about 120 tok/s**.
- Prefill (time to first token), compute-bound at 50% of 180 TOPS INT4: **0.18 s for a 1,000-token prompt, 0.71 s for 4,000 tokens**.

## 3. Kache-resident models (extends the overnight "LLM context engine on Kache" research item; not a new block)

V1: Kache Kore is "over 4,000 MB ... shared across CPU, GPU, and NPU simultaneously". An 8B INT2 model (2.0 GB) fits in half of it; 8B INT4 (4.0 GB) fills it.
- Proposed HNPU-to-Kache port: **4 TB/s**. Kache V2 bandwidth is still unset (aim 60–100 TB/s in memory notes), so 4 TB/s is a small slice.
- Result: **8B INT2 at about 2,000 tok/s**, 8B INT4 at about 1,000 tok/s (table above). Bandwidth cost and pinning rules: ROUND3-REVIEW.md §1.
- Energy: assuming about 0.2 pJ/bit for the SRAM hot tier plus the FOveros 2.0 link, about **6 mJ per token**, roughly 9× less than from ZAM. The 0.2 pJ/bit is an assumption for the coordinator to set.
- HWTD decides what lives in Kache. The HNPU only asks.

## 4. Sparsity stack (extends round-1 P2)

| Layer | Mechanism | Gain | Basis |
|---|---|---|---|
| Weights | 2:4 structured sparsity (round 1) | 2× MACs; weights 75% of dense at INT4 | Kept for XMX5 (NVIDIA since Ampere) |
| Activations | Zero-skip on activations | about 1.67× at 40% zeros | Imported from V1 XMX5 activation-sparsity skipping |
| Decode | Training-free activation sparsity (skips weight columns, so fewer bytes are read) | about 1.5× decode speed at 40–50% sparsity | TEAL (2024) reports 1.53–1.8× decode |

Headline proposal (revised in ROUND3-REVIEW.md §2): **256 TOPS dense, 512 effective TOPS** with 2:4 sparsity. The earlier "about 850" is withdrawn: activation sparsity speeds decode by reading fewer weights, not by adding compute TOPS. Llama 3.1 8B INT4 decode with decode-time sparsity: **about 375 tok/s** at the 1 TB/s port.

## 5. Self-speculative decoding

Draft heads on the HNPU itself (EAGLE- and Medusa-style), verified in one weight pass. Published speed-ups for 7–8B models are about 3×.
- Llama 3.1 8B INT4 at 1 TB/s: 250 tok/s → **about 750 tok/s**.
- Speculation and decode sparsity do not fully stack. The combined figure is not claimed.
- Uses spare compute (decode uses under 2% of the array), so it costs no new silicon.

## 6. Efficiency curve on the 04A Vmin ladder (clock model replaced in ROUND3-REVIEW.md §4; TOPS/W unchanged)

Model: dynamic energy scales with V², clock with (V − Vt), LVT Vt about 0.15 V (04A ELECTRICAL.md), anchored at V1's 256 TOPS at about 7 W. The nominal 0.45 V is an assumption; V1 gives no HNPU voltage. Leakage is not included.

| Rail | TOPS (INT2) | Power | TOPS/W |
|---|---|---|---|
| 0.45 V (V1 sustained) | 256 | 7.0 W | 37 (V1 says ~35) |
| 0.35 V | 171 | 2.8 W | 60 |
| 0.30 V | 128 | 1.6 W | 82 |
| 0.25 V (04A floor) | 85 | 0.72 W | **118** |

With 2:4 sparsity on top, the 0.25 V point reaches **about 236 effective TOPS/W**. HWTD picks the point; AFFINITY is only an input to HWTD.

## 7. Scalable NPU cores (refines round-1 P3)

Eventide principle: "scalability through cores". Proposed: **32 NPU cores of 8 TOPS INT2 each**, each with 1 MB of the 32 MB scratchpad, about 0.22 mm² per core on the 7.1 mm² tile.
- HWTD gates core by core. At the floorplan's 0.5 W CPU-scenario budget, about 4 cores run at the 0.30 V point.
- More cores means more throughput with no scheduler change.

## 8. Near-memory decode in the ZAM base die (superseded in round 3: aligned with ZAM Z4 In-Stack Decode; see ROUND3.md §2)

GEMV lanes in each ZAM stack's base die do the decode matrix-vector products where the data lives. The HNPU owns the model and hands each stack its slice; nothing leaves the stack but activations.
- 8B INT4 across 2 stacks (about 10.5 TB/s inside the stacks): **about 2,600 tok/s**.
- Llama 3.1 70B INT4 across X9's 8 stacks (about 42 TB/s): **about 1,190 tok/s**.
- This is the boldest item here and the most dependent on others. The base-die logic was kept for the GPU as a proposal.

## 9. Questions for the coordinator
1. HNPU ZAM port: 1 TB/s (0.25 TB/s on battery)?
2. Kache hot-tier read energy for §3 (0.2 pJ/bit assumed) and the HNPU slice of Kache bandwidth.
3. HNPU turbo: V1 12–14 W or the floorplan's 20 W?
4. HNPU nominal voltage for §6 (0.45 V assumed).
5. 32 × 8 TOPS cores, or 16 × 16 (round 1)?
6. Does §8 go to the ZAM V2 thread as a request?
