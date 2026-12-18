# Elementalist V2 (Xe5 · Intel 04A) — design notes

> **LOCKED (Francis, Dec 17 02:27 PH): "Lock elementalist."** Elementalist V2 is locked. Any change now needs Francis's explicit go-ahead.

Working notes from the "Design Elementalist V2" thread. Mirror of the Claude Doc
"Elementalist: shader compile and GRF notes" (https://claude.ai/artifact/JAorWjUo6R6KrQ1BhoUSHA).
Only kept or proposed items are listed; dropped ideas are deleted.

Status tags: **Kept** (Francis agreed) · **Proposed** (recommended, not yet confirmed) · **Open** (still being worked).

**DECIDED (Francis, Dec 16 02:31 PH): every coordinator ruling and proposal in these Elementalist notes is approved and counts as Kept.** All three items settled (Dec 16):
1. ~~XMX5 TOPS basis~~ SETTLED (Francis card, Dec 16 23:14 PH): 16 full-size XMX5 per core (3,520 per tile), run wide-and-slow; AI figures re-derived in ai-pf-target.md.
2. ~~DDR6 capacity~~ SETTLED (Francis, Dec 16): external DRAM (DDR, LPDDR, CAMM, LPCAMM) is standard OEM-fitted RAM on the third memory controller, not on-package and fully optional (required only on APUs with no ZAM); the third controller is one fixed unit on every SKU (unlike the optional second ZAM controller), so every SKU down to the cheapest supports up to 2 TB; the board and form factor set what is actually fitted (Francis, Dec 16).
3. ~~AI headline precision~~ SETTLED (Francis card, Dec 16 23:14 PH): headline is dense FP4; INT4 stays as a row in the spec table.

| File | Topic |
|---|---|
| [shader-compile.md](shader-compile.md) | Real-world baseline, where compilation runs, compile-side levers |
| [grf.md](grf.md) | Register file, dynamic pool, GRF-L4 backing tier |
| [shader-performance.md](shader-performance.md) | Wave width, scalar path, multi-port issue, compaction |
| [ipc.md](ipc.md) | Xe5 IPC research items |
| [xve.md](xve.md) | Xe5 core layout and XVE for gaming |
| [rtu5.md](rtu5.md) | RTU5 ray tracing unit |
| [api-feature-audit.md](api-feature-audit.md) | DX9 → DX12U / Vulkan feature audit for hardware opportunities |
| [targets.md](targets.md) | V1 target check and the feed-gap fixes (pixel, texture, memory) |

Order of work: shader compile → shader performance → IPC → XVE → RTU5 → feed gaps → rest of Elementalist → Elementalist as a whole.
- `clocks.md`: clock targets, GPU V8 HyperBOOST, front-end clock domain
- `xmx5.md`: XMX5 decisions
- `quantum-inspired.md`: p-bits, tensor networks, annealer, randomness
- `multi-tile.md`: fabric, replication, frame split, multicast, tile sleep
- `whole-chip.md`: whole-chip pass (targets vs power)
- [headlines.md](headlines.md): V2 headline numbers (raster, RT, AI TOPS, IPC) + V1 contradictions settled
- [rubin-compare.md](rubin-compare.md): E1080 x4 vs Rubin R200 / RTX 6090, gaps and fixes
- [ai-pf-target.md](ai-pf-target.md): XMX5 road to 100-120 PF FP4 dense (methods, gaming effect)
- [game-compression.md](game-compression.md): game asset compression vs Rubin, DirectStorage 1.4 / Vulkan decompression, formats + API surface
- [final-sweep.md](final-sweep.md): final sweep status, confidential computing + partitioning gaps, per-tile area delta
- [gaming-extras.md](gaming-extras.md): Gaussian splat engine + L3 shading cache
- [tile-area.md](tile-area.md): E1080 area re-optimisation (SRAM base die, register split): ~400 -> ~305 mm2
- [die-plan.md](die-plan.md): proposed die and harvest plan for every Arc E GPU (not decided)
- [perf-compare.md](perf-compare.md): every Arc E SKU vs NVIDIA, AMD, Apple, Qualcomm, perf and PPW ratios (draft)
- [sku-pass.md](sku-pass.md): V2 across every Arc E- SKU (draft): cores, tiles, stack, clocks, FP4 TOPS, ZAM, power, battery; XMX5 leakage check
- [v1-reconcile.md](v1-reconcile.md): full V1 read-through, V1 facts fixed (L2 12 MB, bin buffer, L0d, KPA), page corrections, surrounding-page edits
- [V1-AUDIT.md](V1-AUDIT.md): verbatim V1 audit (Elementalist + hub, family and SKU pages): every V1 technology and fact, carried / superseded / gap / conflict, gaps written in (Dec 18)
- [open-questions.md](open-questions.md): the 12 V1 conflicts on Francis's list, no recommendation (Dec 18)
