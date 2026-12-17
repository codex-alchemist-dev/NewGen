# HNPU — V2 round 3: open inputs closed from merged docs

Status: PROPOSED, docs only. Closes the round-2 open inputs that the merged V2 docs can answer. Sources: `memory/ZAM-V2-ROUND2.md` (PR 531), `FRANCIS-DECISIONS.md`, `nodes/04A/ELECTRICAL.md`, `caches/kache-kore/README.md`.

**Superseded figures (round 10 audit).** Later rounds replace these; use the newer figure:
- §2 70B at about 2,500 / 4,900 tok/s is the TME-MK-off figure. The headline is now about 2,100 rated and about 3,540 stretch with memory encryption on (`ROUND8-Z4-RECONCILE.md` §1).

## 1. Energy per token, recomputed (coordinator check)

Round 2 said 58 mJ per token. That was wrong: it added a 0.6 pJ/bit controller term on top of ZAM's per-bit figure, which already includes the base die and controller (ZAM round 2 §3). Corrected in ROUND2.md §1.

Llama 3.1 8B INT4 reads 4 GB = 32 Gbit of weights per token.

| ZAM energy figure | mJ per token | at 25 tok/s | at 250 tok/s |
|---|---|---|---|
| 1.2 pJ/bit (V2 decided) | 38 | 0.96 W | 9.6 W |
| **0.57 pJ/bit (ZAM round 2 rated, proposed)** | **18** | **0.46 W** | **4.6 W** |
| 0.32 pJ/bit (ZAM round 2 stretch) | 10 | 0.26 W | 2.6 W |

At 128k context (8B INT4 plus 4.3 GB FP4 KV, 8.3 GB per token) and 0.57 pJ/bit: about 38 mJ per token.

## 2. Near-memory decode, aligned with ZAM Z4 In-Stack Decode

ZAM round 2 proposes Z4: a GEMV engine in each stack's base die, 64 TB/s per stack internal peak, power-bound to about **88 TB/s sustained across X9 (rated)** or **173 TB/s (stretch)**, at 0.41 or 0.21 pJ/bit. The HNPU side of it: the HNPU owns the model, splits each layer's weights across the stacks, sends activations in and gathers results. The GEMV engines are ZAM's; the HNPU is the client. My round-2 §8 figures (42 TB/s) are replaced by Z4's:

| Model (INT4) | Rated 88 TB/s | Stretch 173 TB/s |
|---|---|---|
| Llama 3.1 70B (35.3 GB) | **about 2,500 tok/s** | about 4,900 tok/s |
| Qwen3-30B-A3B (1.65 GB active) | about 53,000 tok/s | about 105,000 tok/s |
| Llama 3.1 8B, striped over 8 stacks | about 22,000 tok/s | about 43,000 tok/s |

- Energy: 70B INT4 at 0.41 pJ/bit in-stack is about 116 mJ per token (rated), 59 mJ (stretch).
- These are X9 figures. Smaller packages scale by stack count.
- Single-user decode at these rates is far above reading speed; the use is batch serving and agent loops, where many requests share each weight pass.

## 3. Other inputs

- **HNPU voltage.** Francis's Dec 17 voltage ladder sets the 04A normal range at 0.25–0.5 V. Round 2's 0.45 V anchor sits inside it. The 0.5 V top of the range, on the same model, gives **about 300 TOPS at about 10 W**, inside V1's "~12–14 W turbo". This would put a turbo figure above V1's "256 TOPS Peak", so it is flagged as a V1 change for Francis, not proposed as a spec.
- **HNPU ZAM port.** ZAM round 2 rates 8 TB/s per stack external (proposed; decided is 5.25). The 1 TB/s HNPU port is 12.5% of one rated stack or 19% of a decided one. Kept at 1 TB/s.
- **Kache read energy.** Not in the merged docs. The Kache doc lists fabric demand of about 10 TB/s (analysis) and no energy figure. The link share is now known: FOveros 2.0 is 0.01 pJ/bit (decided), so the 0.2 pJ/bit assumption is almost all SRAM read. Still open.
- **Kache bandwidth.** Still unset in V1 and V2. The 4 TB/s HNPU slice fits under the 10 TB/s fabric-demand analysis.

## 4. Sent to Francis by the coordinator (not decided here)
- HNPU turbo: V1 12–14 W vs the floorplan's 20 W.
- The 0.5 V, ~300 TOPS turbo point (§3), if he wants a figure above 256.
