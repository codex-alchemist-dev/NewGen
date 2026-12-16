# Eventide memory system V2: running notes (ZAM, memory controllers, Kache Kore)

Note-collecting doc. Francis takes up the memory V2 topic near the end of the V2 work. Until then this file only **records**: decided facts, open issues, notes forwarded by the coordinator from other V2 threads, and this thread's own questions. Nothing here is a design, a decision or a page plan.

Started 2026-12-16. Owner: the ZAM V2 notes thread. Additions arrive through the coordinator.

Sources read (read-only): `gpu/architecture/elementalist/` (targets, rubin-compare, headlines, xmx5, ai-pf-target), `nodes/` (04A, 06E, HEADLINES), `eventide/FRANCIS-DECISIONS.md`, `/mnt/project-files/research-overnight/` (v1-hub-tiles, tile-tech, missing-tiles), V1 `Intel/Eventide/index.html` and `Intel/Eventide/Tile/ZAM/` on main.

---

## 1. Decided facts (as recorded elsewhere; do not re-decide here)

### ZAM (on-package memory)
- **8 NewGen ZAM stacks on X9, ~42 TB/s peak** (Dec 15, replaces the HBM4E plan). Per stack ~5.25 TB/s, which matches the real Intel + SAIMEMORY ZAM (HB3DM) demo rate per stack. Source: elementalist/targets.md.
- **X9 ZAM capacity 2 TB = 256 GB/stack × 8** (Francis "double it", floorplan thread, Dec 15; was 1 TB).
- **One unified pool**, interleaved across every chip like dual channel; every client reaches all of it through the memory controller and FOveros 2.0. Never split per tile. (Francis, targets.md)
- **DVFS, stacks never gated** (Francis): DVFS keeps full capacity online. About half clock gives ~20 TB/s docked, bursts to 30+ TB/s; battery tier ~2–4 TB/s at 20–40 W.
- **~1.2 pJ/bit** (V2 input). V1's "−75% vs GDDR7" works out to ~1.1 pJ/bit, so V1 and V2 agree (research-overnight MEMORY-POWER.md).
- **Stack ladder by SKU:** X9 8, X7/U9/I9 6, mid 4, C/low-U 2, Atom LPDDR (targets.md).
- **Cells on Intel 06E-M** (DRAM derivative of low-leak 06E; chosen over 04A-M, Dec 15). **Long retention ≥10× JEDEC (≥640 ms from the 64 ms window) plus active power-down states** (Francis card, Dec 16; nodes/06E/DEC16.md §5). Reason given: V1's 0.5 W Supersaver floor needs both.
- **Periphery/controller logic on an Intel 06E base die** bonded under the arrays (CMOS-bonded-array precedent), 0.4 µm ASSI 2.0 hybrid bonding, FOveros 2.0 photonic I/O.
- **Kept from Elementalist V2:** lossless compression on every memory path (~1.3×); logic in the ZAM base die for blend, BVH refit and ray culling; XMX5 weight-stream engine ZAM → L3 → XMX5 with no-allocate streams so games keep L3/Kache; one model sharded across four tiles, each streaming its slice from the shared pool.
- **Reliability/security (node docs, Dec 16):** ECC + scrub on IGZO, ZAM and SRAM; upset counters to HWTD telemetry; gain-cell disturb judged weak (no shared plate), handled by scrub + ECC. Chip must work at external −55 to 125 °C (all nodes); 105 °C self-heating Tj cap via HWTD.

### Memory controllers
- **Two ZAM controller units, the second optional.** **The third controller (external DRAM) is one fixed unit on every SKU** (Francis, Dec 16 23:15 PH).
- **External DRAM (DDR, LPDDR, CAMM, LPCAMM) is standard OEM-fitted RAM**, not on-package, fully optional (required only on APUs with no ZAM). Francis: "Those arent pakcaged like ZAM. Theyre standard RAM that the laptop manufacturer adds." **Every SKU down to the cheapest supports up to 2 TB**; board and form factor set what is fitted.
- Overnight tile-tech dossier records "one MC on 14A-E, ZAM never on/under compute, ZAM bank at bottom edge" as kept floorplan context (floorplan now on hold).

### Kache Kore (GPU L4 / SoC bLLC)
- **SRAM hot tier on 04A** (V1 "4 GB bLLC fabricated on Intel 04A" stays true for it) **plus IGZO 2T0C gain-cell capacity tiers on 06E** (~3–4× SRAM capacity). V2 tiers apply to every family, sized by tier.
- **Kache stays central, never under the GPUs** (locked layout B6c, two stacked tiers in the central slot).
- **Heat-Aware Refresh Ladder** for the IGZO tiers: refresh interval set by measured temperature; clean lines re-fetched above a threshold, dirty lines get shorter refresh.
- 04A framing decided: keep "How Intel Beats x3D", 4 GB and "40× AMD V-Cache" (nodes/04A/KACHE-FRAMING.md).
- Separate from Kache: **512 MB stacked SRAM L3 per GPU tile** (shares the stack with GRF-L4).

---

## 2. Known open issues

1. **AI decode bandwidth.** XMX5 settled at ~305 PF FP4 dense (four tiles) against ~42 TB/s ZAM peak ≈ **~7,000 ops/byte**. Rubin R200: 50 PF / 22 TB/s ≈ **~2,300 ops/byte**. Decode (GEMV) is bandwidth-bound, so the compute is ~3× more starved per byte than Rubin's. At the ~20 TB/s docked point it is ~15,000 ops/byte.
2. **Kache bandwidth unset.** V1 never states one. Coordinator notes: it must beat ~24 TB/s to help; fabric ceiling ~125 TB/s; aim 60–100 TB/s. Real anchors (overnight KACHE-BANDWIDTH.md): AMD V-Cache gen 2 2.5 TB/s per CCD; MI300 Infinity Cache 17 TB/s (≈3.2× its HBM).
3. **ZAM retention above 85 °C unverified.** The 640 ms target has no stated temperature; gated on an 85–105 °C retention measurement. DRAM refresh overhead roughly doubles per +10 °C above 85 °C (all-bank upper bound ~10% ≤85 °C, ~21% 85–95, ~42% 95–105, ~84% 105–115 extrapolated). Earlier floorplan runs put ZAM at 115–134 °C on the normal dock, 77–91 °C with the chilled loop. The −55 to 125 °C operating requirement makes this sharper.
4. **ZAM power conflict.** Floorplan carries ~323 W for ZAM; the ~1.2 pJ/bit model gives ~150–190 W at 20 TB/s (and ~400 W at the full 42 TB/s). Needs one agreed figure and operating point.
5. **Capacity stretch.** 256 GB/stack is ~25× the first real HB3DM stack (~10 GB). Intel's stated ZAM target is up to 512 GB per chip. Routes researched overnight (not decided): monolithic multi-tier 4F² DRAM layers (~335 GB/stack in an 8-high, 4-tier shape), IGZO BEOL tiers.
6. **Small-SKU power.** Full-rate ZAM on Core 500 (32–37 W) is 2–7× its 5–15 W Performance TDP; fine only as burst. Atom LPDDR power is unbudgeted against a 2–3 W envelope (MEMORY-POWER.md).
7. **Idle floor.** Coordinator figure for ZAM idle today ~6.4 W, mostly refresh, vs V1's 0.5 W Supersaver floor (the reason for 06E-M + power-down). V2 notes give ZAM self-refresh 0.161 W per stack.

### V1 conflicts (V1 wording vs V2 facts)
- **Name:** hub says "Zettascale Attached Memory Controllers"; ZAM tile page and catalog say "Intel Z-Angle Memory". The real Intel + SAIMEMORY program is Z-Angle Memory.
- **Capacity:** ZAM page "Up to 1 TB" ZAM and "2 TB Max Unified — 1 TB ZAM + 1 TB DDR6"; skus.json X9 "2 TB on-package ZAM + up to 1 TB DDR6" (= 3 TB); V2 = 2 TB ZAM + up to 2 TB external on every SKU.
- **Bandwidth:** V1 "5–6 TB/s Total Bandwidth — 2× dual-channel ZAM", "2–3 TB/s per controller" (2×(2–3) = 4–6, stated "5–6 effective"); V2 ~42 TB/s peak.
- **Third controller:** V1 "+1× dual-ch DDR6", "Higher SKUs only — Core Ultra 500 and Xeon 500"; V2 = fixed on every SKU, any standard DDR/LPDDR/CAMM/LPCAMM.
- **"the base configuration uses no DDR memory at all"** and "primary memory for every Eventide SKU" vs V1 skus.json Core i500 "Up to 256 GB DDR6 (conventional — no ZAM)". V2 ladder lists "I9" with 6 stacks (likely a Core Ultra i9-class SKU; see Question 6).
- **Controller node:** V1 "Intel 14A-E Controller", labelled "efficiency process node" (06E is the efficiency node). V2 ZAM base die is 06E.
- **Near-memory compute:** hub says ZAM combines "compute logic with DRAM stacks"; tile page never names any compute. V2 kept blend/BVH/ray-cull logic in the base die.
- **Kache latency line:** "~8 ns … comparable to dedicated GDDR7" (GDDR7 load latency is hundreds of ns; undersells Kache).
- **DirectStorage 2.0 four-tier pipeline** (NVMe → DDR6 → ZAM → Kache) assumes DDR; base SKUs without external RAM have three tiers.
- **Partner credit:** hub credits Lightmatter on the memory tile; tile page credits none for ZAM itself.
- **Atom LPDDR6X:** data 8–48 / 12–56 GB vs hub cards 8–24 / 12–28 GB.

### V1 wording to keep in mind (verbatim)
- ZAM tile: "Memory Architecture · Intel Z-Angle Memory · Deep Dive"; "Z-ANGLE / MEMORY"; catalog tagline "Memory, mounted vertically, on package."; key lines "bandwidth is the bottleneck, not latency", "photonic-proximity mounting", "world-level streaming with zero stutter".
- Badges: "FOveros 2.0 Substrate-Mounted" · "5–6 TB/s Total Bandwidth" · "Vertical-Stack AI-Optimized" · "Up to 2 TB Unified" · "Inline ECC · Xeon 500 Class" · "Intel 14A-E Controller".
- Kache (hub): "Cache Architecture · Intel 04A", "Kache Kore™", "How Intel Beats x3D", "beyond-Last-Level Cache", "cache-latency DRAM for the entire APU", "Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB — and it's shared across CPU, GPU, and NPU simultaneously.", "bLLC — 40× AMD V-Cache size", "−70% DRAM round-trips for hot worksets".
- Controller features (V1): HW priority per source tile (GPU bandwidth priority, CPU latency priority), HWTD workload feed, per-channel sleep, write coalescing, HW coherency over FOveros "<2 ns signalling", Smart Memory Tiling, transparent page migration.

---

## 3. Research ideas on file (overnight, NOT decided; listed so they are not lost or re-proposed)
From tile-tech dossier 05 and missing-tiles: thermal-aware per-bank refresh (Z2); ZAM decode engines / logic-layer PIM for LLM decode (Z3, C5); bulk-move/zero engines (Z4); hardware tier engine like Xeon 6 Flat Memory Mode (Z5); MC-side inline compression (Z6; note compression is already kept on every path); class-of-service lanes for display/audio/HWTD (Z7); IGZO-layer "Cool Stack" ZAM (Z1, an alternative to decided 06E-M cells); temp-compensated self-refresh + periphery-floor gating (PH1-Z); chipkill-class ZAM ECC + poison containment (R1–R7); hardware memory tagging with tags in Kache (B1); LLM context engine using IGZO Kache tiers as KV store (C1).

---

## 4. Forwarded notes from other V2 threads
_(Appended as the coordinator forwards them. Format: date · source thread · note.)_

- **2026-12-16 · Elementalist SKU pass** (`gpu/architecture/elementalist/sku-pass.md`, draft PR 328), sent at the coordinator's request. Open question: **how many ZAM stacks does each Elementalist host get?** Current ladder: X9 8, X7/U9/I9 6, mid 4, C/low-U 2, Atom LPDDR. Conflicts raised:
  1. The ladder gives "I9" 6 stacks, but V1 Core i500 has no ZAM (DDR6 up to 256 GB only). See Question 6 (likely a Core Ultra i9-class SKU).
  2. V1's SKU generator sets ZAM bandwidth by suffix (~3.6–5.5 TB/s), not by stack count; V2 gives ~5.25 TB/s per stack.
  V1 Elementalist hosts: U3-535HX (E580-gen, 150 cores), U5-555HX (E770-gen, 176 cores), U7-575HX (E980, 200 cores), U9-595HX (E1080 ×1), X7 (E1080 ×1–2), X9 (E1080 ×2–4). At peak ZAM, a 2-stack U3 gets ~0.20 B per 1k FP4 ops; X9 with 4× E1080 on 8 stacks gets ~0.14 (as stated by that thread; not re-derived here).

---

## 5. Questions (this thread's own; for the coordinator / for Francis when the topic opens)
1. Which ZAM power figure is the reference: floorplan ~323 W, or 1.2 pJ/bit × operating point (~150–190 W at 20 TB/s, ~400 W at 42 TB/s)? Which operating point is "docked typical"?
2. At what temperature must ZAM hold 640 ms? Does the −55 to 125 °C external range apply to ZAM retention and refresh, or is ZAM covered by the HWTD 105 °C cap?
3. Kache Kore total size with IGZO tiers (SRAM 4 GB hot tier + ~3–4× in IGZO?), and its bandwidth target against the 60–100 TB/s aim.
4. Is the AI decode gap (~7,000 ops/byte) to be closed by ZAM bandwidth, Kache (KV/weights), base-die decode compute, or accepted as a prefill-strong design?
5. Per-SKU ZAM capacity and bandwidth for the 6/4/2-stack rungs (V1 skus.json gives Core 500 32–72 GB, Core Ultra 64–512 GB, X7 1 TB).
6. Ambiguity to resolve later: "I9" in the V2 stack ladder (targets.md) probably means a Core Ultra i9-class SKU, not Core i500 (coordinator, Dec 16). V1 skus.json gives Core i500 DDR6 only, no ZAM. Confirm which family the I9 rung belongs to and whether Core i500 carries ZAM in V2.
7. Memory controller tile node in V2: 14A-E (V1, overnight floorplan note) or folded into the 06E base dies?
8. Name for page use: "Z-Angle Memory" (tile page, real program) vs "Zettascale Attached Memory" (hub).
9. External RAM speed grades the fixed third controller supports (V1: DDR6-9600+ / LPDDR6X-10400), and is CAMM/LPCAMM the same controller mode?
10. Does the 0.5 W Supersaver floor hold with 06E-M + power-down (vs ~6.4 W idle today, 0.161 W SR per stack × 8 ≈ 1.3 W)?
11. Per-host stack count for each Elementalist SKU (U3/U5/U7/U9/X7/X9), and whether SKU ZAM bandwidth follows stack count (~5.25 TB/s each) or V1's per-suffix figures (forwarded by the Elementalist SKU pass, Dec 16).
