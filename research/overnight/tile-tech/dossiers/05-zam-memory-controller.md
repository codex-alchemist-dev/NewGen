# 05 · ZAM and the memory controller tile

Overnight research dossier, product research only. **G** grounded, **S** speculation.

## V1 baseline (Tile/ZAM + hub)
- Two names in V1: the ZAM page says **"Intel Z-Angle Memory"**; the hub card says "Zettascale Attached Memory Controllers" and describes ZAM as "a near-memory solution combining compute logic with DRAM stacks on the FOveros 2.0 base tile". Both are V1 wording; not changed here.
- "the base configuration uses no DDR memory at all". "5–6 TB/s Total Bandwidth" (2× dual-channel controllers, "2–3 TB/s per controller"), "Up to 2 TB Unified" (1 TB ZAM + 1 TB DDR6/LPDDR6X on higher SKUs), "Inline ECC · Xeon 500 Class", controller on "Intel 14A-E".
- ZAM vs GDDR7: "+~3×" bandwidth, "−75%" power, "+~2.5×" BW density, raw latency "+40%" ("bandwidth-optimised, not latency-optimised"), masked by Kache "~8 ns".
- Controller: per-tile hardware priority ("GPU texture fetches get bandwidth priority; CPU cache-line fills get latency priority"), HWTD classification feeds the scheduler, per-channel sleep, write coalescing, HW coherency over FOveros "<2 ns signalling", Smart Memory Tiling, transparent page migration.
- DirectStorage 2.0: NVMe → DDR6 staging → ZAM → Kache, "Zero stutter", "Shader stall freq −95%".
- Decided in floorplan / Elementalist work (Francis kept): ZAM 1.2 pJ/bit, 8 stacks, ~42 TB/s peak, DVFS never gate; **X9 ZAM capacity updated to 2 TB = 256 GB/stack × 8** (Francis "double it"); ZAM cells on Intel 06E-M (low-leakage DRAM variant, long retention), base die 06E; ZAM base-die logic for blend, BVH refit, ray culling already kept by the Elementalist thread; compression on every path kept; one MC on 14A-E, ZAM never on/under compute; ZAM bank at bottom edge; floorplan runs show ZAM 115–134 °C at 2 kW with normal dock, 77–91 °C with chilled loop.

## Real-world lineage (big find)
Intel and SoftBank's Saimemory announced **Z-Angle Memory** for real in Feb 2026; the stack (HB3DM) was set for VLSI 2026: **9 layers (1 logic base + 8 DRAM), hybrid bonded, ~13,700 TSVs per layer, ~1.125 GB per layer ≈ 10 GB per module, ~0.25 Tb/s/mm² ≈ 5.3 TB/s per 171 mm² module**; market target 2029. Sources: [TPU HB3DM](https://www.techpowerup.com/news-tags/HB3DM), [TPU Feb 2026](https://www.techpowerup.com/345929/intel-and-softbank-subsidiary-saimemory-partner-on-next-gen-z-angle-memory), [TechRadar](https://www.techradar.com/pro/arms-owner-and-intel-say-their-z-angle-memory-hbm-rival-will-hit-the-market-in-2029-but-i-hope-it-wont-be-another-optane-3d-xpoint-one-that-caused-micron-to-lose-millions).

Check against decisions (sim: `sims/kache_tags_zam_refresh.py`):
- Bandwidth: decided 42 TB/s / 8 modules = **5.25 TB/s per module, matching real HB3DM almost exactly (G).**
- Capacity: decided 256 GB/stack is **~25× the first real HB3DM** (10 GB), but Intel's own stated ZAM target is **up to 512 GB per chip**, and the Elementalist thread already set the route (monolithic 3D DRAM layers, NEO 3D X-DRAM ~10× density precedent, 06E-M cells). So this is a stretch with Intel's own roadmap behind it, not an outlier. Still the biggest stretch in the memory story.
- V1's "2–3 TB/s per controller" is conservative vs real ZAM per module; no conflict.

## Speculation loops

### Loop 1 · Heat vs refresh (the floorplan ZAM temperatures meet DRAM physics)
DRAM refresh overhead (all-bank upper bound, 32 Gb-class die, tRFC ≈ 410 ns):

| Temperature | tREFI | Bank-busy |
|---|---|---|
| ≤85 °C | 3.9 µs | 10.5% |
| 85–95 °C | 1.95 µs | 21% |
| 95–105 °C | 0.98 µs | 42% |
| 105–115 °C (extrapolated) | 0.49 µs | 84% |

So the floorplan's 115–134 °C ZAM case is not just a reliability issue, it eats bandwidth. The chilled dock loop (77–91 °C) keeps ZAM in the ≤21% band.

**Option Z1 · IGZO-layer ZAM, "Cool Stack" (S, alternative to the decided 06E-M cells).** The decided 06E-M cells already target long retention. As a further option, replace some or all DRAM layers with **IGZO capacitor-less cells**, the same family Francis already chose for Kache's tiers. IGZO's wide bandgap gives ~10³ s retention (imec), orders of magnitude above DRAM's 64 ms, so refresh overhead stays near zero even hot, and IGZO is BEOL-stackable, which helps the 128 GB/module capacity gap. Must be true: IGZO read/write speed at ZAM bandwidths (achieved writes are ns-class) and density at 3D scale. Cross-pollinates a decided Eventide technology.

**Invention Z2 · Thermal-aware refresh steering (G).** Per-bank temperature sensors on the ZAM logic base; refresh only where hot, with same-bank refresh hiding it behind traffic (DDR5/LPDDR5 already do per-bank refresh). Cheap and real.

### Loop 2 · Flesh out V1's "compute logic with DRAM stacks"
V1 already says ZAM is near-memory with compute logic. Real HB3DM has a logic base die. Proposed content for that logic:

**Invention Z3 · ZAM Decode Engines (S, grounded parts; adds to the already-kept blend/BVH/ray-cull base-die logic).** GEMV + attention engines in each module's logic base for LLM token decode, which is bandwidth-bound: every token reads all weights once. With 1 TB and 42 TB/s, a 400 B-parameter FP4 model (200 GB) can be read ~210×/s in the stack instead of crossing the fabric. Precedent: Samsung HBM-PIM, SK hynix AiM, AttAcc (ASPLOS 2024), PAPI (2025). The HNPU keeps prefill (compute-bound); ZAM does decode. Ties to HNPU dossier.

**Invention Z4 · Bulk-move and zero engines (G).** RowClone-style in-DRAM copy/initialize and ECC scrub in the base die; DSA-class descriptors from any tile.

### Loop 3 · Controller
**Invention Z5 · Hardware tier engine (G, Intel lineage).** Xeon 6 "Flat Memory Mode" already tiers DDR + CXL memory in hardware at cacheline granularity ([Intel paper](https://cdrdv2-public.intel.com/886601/advantages-managing-cxl-memory-tier-in-hardware-technical-paper.pdf)). Eventide's "transparent page migration" between ZAM and DDR6 gets the same mechanism with access counters in the MC, so no OS involvement. Grounds V1's "Tier placement · HW scheduler" line in shipping Intel tech.

**Invention Z6 · Inline compression (S, grounded parts).** MC-side compression for GPU/NPU streams (IBM MXT and Qualcomm Centriq shipped memory compression); typical effective bandwidth gain 1.3–2× on compressible data. Metadata cached in Kache.

**Invention Z7 · Class-of-service channels (S).** V1's per-tile priority extended to a fixed latency lane for display, audio and HWTD traffic so a 4×E1080 frame can never starve Klangkerne or scan-out (matches V1's "Intel Need Technologies" QoS idea on the I/O tile).

## Verdicts (proposals, Francis decides)
| # | Item | Type | Strength |
|---|---|---|---|
| — | 256 GB/stack vs first real HB3DM 10 GB; Intel targets 512 GB/chip | finding | Stretch, but on Intel's roadmap |
| Z1 | IGZO-layer Cool Stack | S | Option vs decided 06E-M cells |
| Z2 | Thermal-aware refresh | G | Strong, cheap |
| Z3 | ZAM Decode Engines | S (G parts) | Strong, fits V1 "compute logic" |
| Z4 | Bulk-move engines | G | Medium |
| Z5 | Hardware tier engine | G | Strong |
| Z6 | Inline compression | S | Medium |
| Z7 | Class-of-service lanes | S | Medium |

## Addendum · Routes to the fixed 256 GB per stack (coordinator ask, 18:50 UTC)
Fixed: 2 TB = 8 × 256 GB; die footprint 13.84 × 12.0 mm = 166 mm². Target = **12.3 Gb per mm² of stack footprint**. Sim: `sims/zam_256gb_routes.py`.

New real data (VLSI 2026 T17-5, SAIMEMORY + Intel + PSMC + AP Memory, via [Mynavi](https://news.mynavi.jp/techplus/article/vlsi2026-5/)): 9-layer stack (1 logic + 8 DRAM), **~3 µm of silicon per DRAM die**, fusion-bonded "via-in-one" TSVs, ~13.7K per die, 1.125 GB per layer, 0.25 Tb/s/mm². Same session: Samsung **16-layer VS-DRAM** (monolithic stacked cells, GAA cell transistors, Peri-on-Cell bonding) and SK hynix **4F² vertical-gate DRAM** bonded to periphery. Density assumption below: planar commodity array ~0.45 Gb/mm² (public estimates for 1β/1γ-class DDR5; not verified from a paywalled source).

| Route | Gb/mm² per die | GB per die | Dies for 256 GB | Array height |
|---|---|---|---|---|
| A · more layers at real HB3DM density | 0.053 | 1.1 | 235 | ~940 µm |
| B · commodity-class planar array (0.75 array eff.) | 0.34 | 7.0 | 37 | ~150 µm |
| C · 4F² vertical-gate planar (SK hynix) | 0.51 | 10.5 | 25 | ~100 µm |
| D · monolithic 3D die, 16 cell tiers (Samsung VS-DRAM) | 7.6 | 157 | 2 | ~12 µm |
| E · IGZO 4F² BEOL, 8 tiers/die (Cool Stack) | 3.2 | 67 | 4 | ~20 µm |

Thermal through the stack is a non-issue even for tall stacks: at 24 W/stack (14.5 W/cm²) the bond+silicon column adds 0.25 K (8 layers), 1.1 K (34), 7 K (228). Heat is a lateral/package problem (floorplan), not a stack-height problem.

**Recommended route · "8-high, 4-tier ZAM" (S, every part has 2026 silicon precedent).** Keep the real HB3DM shape Francis's stack already mirrors (1 logic base + 8 DRAM layers, ~3 µm dies, same TSV count so the ~5.3 TB/s per stack is untouched), and make each DRAM layer a **4-tier monolithic 4F² die** (Samsung VS-DRAM tiers + SK hynix 4F² cell): 0.45 × 1.5 × 0.75 × 4 ≈ 2.0 Gb/mm² → **~42 GB per layer → ~335 GB per stack**, 30% margin over 256 GB for yield/sparing. Peri-on-Cell bonding puts row/column periphery on the 06E base side (matches the decided 06E base die and 06E-M cells).
- Option: same 8 layers with IGZO tiers (route E) if retention-at-heat wins over speed; 4 IGZO tiers per layer gives ~34 GB/layer ≈ 270 GB.
- Why not route A/B: 37–235 dies multiplies TSV yield loss and per-layer bonding steps; bandwidth does not grow with layer count, only capacity does.
- Hybrid-bond pitch: not the limiter. 13.7K TSVs per die is trivial vs V1's ASSI 2.0 0.4 µm pitch (~6 M bonds/mm²); fine pitch matters for Peri-on-Cell bonding, which needs sub-µm (Samsung/SK hynix already fusion-bond cell to periphery).
- Must come true: monolithic 4-tier DRAM yield at ~3 µm thinning; refresh at stack temperature (06E-M cells / IGZO); sparing via the logic base (spare rows/tiers remapped, standard in HBM).
