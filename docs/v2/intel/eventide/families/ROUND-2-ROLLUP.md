> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

# Eventide families: round 2 roll-up from the tile V2 rounds (PROPOSED)

Status: PROPOSED. Round 2, Dec 17 2026; source and check tags added in round 3. Docs only, product voice, no page plans. Every figure below comes from a merged tile V2 doc on `v2-docs` (named per row) or from V1. Where a tile figure is itself only proposed, it stays proposed here. Nothing in this file is decided unless it is marked Francis.

**Tags (round 3).** Each figure carries `[source · check]`. Check: **F** Francis decided; **C** coordinator ruled or agreed (written in the source doc); **U** proposed in a tile doc, no coordinator check written down; **A** estimate made in these family notes; **V1** the V1 page. The idle ledger now lives in [IDLE-LEDGER.md](IDLE-LEDGER.md).

## Standing rules applied

- **Druid can shut off (Francis, Dec 17, verbatim):** "druid does NOT have to stay awake… It can shut off when no 3d acceleration is needed." No figure here assumes an awake Druid. With no 3D work, HWTD cuts Druid's rail, and the desktop runs on 2D Kanvas.
- HWTD gates every feature. Nothing is "envelope gated" (Francis, Dec 17).
- Every chip idles below 1 W (Francis, Dec 16).

## 1. Which tile V2 figures reach which family

| Tile (source doc) | Core 500 | Core i500 | Core Ultra 500 | Core Xeon 500 | Atom 500 | Atom Ultra 500 |
|---|---|---|---|---|---|---|
| Elementalist (`elementalist/sku-pass.md` §6, `headlines.md`) | none | none | **one Elementalist on every part** (Francis direction, Dec 17) | E1080 ×1 / ×2 / ×4 | none | none |
| Druid (PR 469, merged) | D310–D390 | D310–D390 | HK and HX parts only (Dec 17 ruling) | D390 | D310–D390 | D330–D390 |
| 2D Kanvas (`2d-kanvas/SUMMARY.md`) | 1-core class | 1-core class | 1-core class; 8 cores on 16K-capable parts | 8 cores; 16 on X9 | 1 always-on core | 1 always-on core |
| Display (`tiles/display/README.md`) | refresh on demand | same | same | same; 16K@1200 Hz on X9-597HX/599HKX | phone-class panel figures | same |
| ZAM (`memory/ZAM-V2-ROUND1.md`) | 2 stacks | none (DDR6) | ZAM + external RAM | 6 (X7) / 8 (X9) stacks | open (conflict) | open (conflict) |
| HNPU (`tiles/hnpu/README.md`) | low config | none | 96–256 TOPS | 256 TOPS | none | none |
| LPNPU (`tiles/lpnpu/README.md`) | 88 TOPS | none (disabled in V1) | yes | 88 TOPS | 88 TOPS | 88 TOPS |
| GNA (`tiles/gna/README.md`) | yes | yes | yes | yes | yes | yes |
| BionzXR (`tiles/bionzxr/README.md`) | 0 cores | 0 | 2 / 3 / 4 / 4 | 8 | 0 | 1 |
| MFX (`tiles/mfx/README.md`) | yes | yes | yes | yes | yes (2 cores) | yes (2 cores) |
| IPU (`tiles/ipu/README.md`) | 0 MP | 32–64 MP | 64–160 MP | 201 MP | 48–128 MP | 64–160 MP |
| SoRT dies (`audio/sort/round-2-energy.md`) | 1 | 2 | 2 | 4 | 2 | 2 |
| Killer S1 (`tiles/killer-s1/NOTES.md`) | 1 | 1 | 1 | 1–2 | 1 | 1, or 2 on DX |

BionzXR, IPU and SoRT counts are the V1 SKU-page counts that the tile docs verified.

## 2. Performance by family (figures from the tile docs)

### Graphics
- **Core Ultra 500, Elementalist on every part.** Per-SKU GPU from `sku-pass.md` §6 (suffix order V / U / H / HK / HX):
  - U3: E310 / E310 / E380 / E390 / E580
  - U5: E380 / E390 / E560 / E580 / E770
  - U7: E390 / E560 / E750 / E770 / E1070 (176-core E1080 cut)
  - U9: E580 / E750 / E770 / E1060 (150-core cut) / E1080
  - Laptop FP32 in the GPU budget runs from about 16 TFLOPS (U3-537V, E310) to about 491 TFLOPS (U9-595HX, E1080 at about 2.18 GHz). `[Elementalist sku-pass §6 · C, under Francis direction]`
- **Core Xeon 500, E1080 tiles.** FP4 dense / sparse: ×1 76 / 148 PF, ×2 153 / 297 PF, ×4 306 / 593 PF. Four-tile X9 raster is about 30× RTX 5090 typical and about 45× compute-bound; ray tracing about 40× (`headlines.md`, approved hero line Dec 17). `[Elementalist headlines · F]`
- **Druid (not merged; PR 469).** D390 at 22 W: about 3.4× Arc B390 performance per watt, RTX 5060 Laptop-class raster with margin (about +18%). Cyberpunk 2077 1080p Ultra about 91 fps at 22 W (estimate). These figures apply only while Druid has 3D work. Otherwise it is off. `[Druid r2 · U]` (PR 469 has since merged)

### Desktop and display
- **2D Kanvas on every family.** Desktop power under 1 W in every measured case. Strict worst 0.85 W with 1 GB of Kache, 0.63 W with 2 GB. Composition at 4K120 with 4 layers costs under 0.16 W. `[2DKR r2–r3 · U]`
- **Typing input-to-photon at 120 Hz:** 6.0 ms. Scroll and drag at 1,000 Hz: 1.63 ms. `[2DKR r7 · U]`
- **Desktop day (8 h) vs a Druid that HWTD cuts and wakes every frame:** 4K 0.10 Wh vs 0.43 Wh (4.5×); 16K 1.12 Wh vs 7.69 Wh (6.9×). With the Q5 split, 2D Kanvas is 0.07 / 0.97 Wh. `[2DKR r12 · C]` (coordinator relayed these figures, Dec 17)
- **Page load, first byte to final pixel (13 measured pages):** 2D Kanvas 10.7 mJ vs Druid cut per paint 29.1 mJ (2.7×); 6.6× with the Q5 split (4.4 mJ). `[2DKR r12 · C]`
- **Panel drive with refresh on demand:** a static desktop is 0 W of panel drive. A laptop-class 3840×2400 panel costs 3.3 mW at 60 Hz. A phone-class 1080×2400 panel costs 0.93 mW at 60 Hz. A 16K panel costs 1.13 W at 1,200 Hz full-screen and 0.057 W at 5% damage. `[Display D1 · U]`

### AI
- **HNPU (Core Ultra, Xeon; low config on Core 500).** 256 TOPS INT2 at 6–8 W, 32–43 TOPS/W. With 2:4 sparsity: about 512 TOPS INT2 on pruned models. 8B model decode 25–50 tok/s at INT4 and 50–100 tok/s at INT2, at 100–200 GB/s effective. The bandwidth values are placeholders until the ZAM figure lands. `[HNPU r1 · C]` (area and bandwidth still estimates). Later rounds: about 665–745 tok/s with W4A8 and speculation, stretch about 2,000 tok/s (NPU-V2-SUMMARY) `[HNPU r4 · U]`
- **LPNPU (every family except Core i500).** 88 TOPS under 1.4 W, about 63 TOPS/W. Standby under 50 mW for the keyword and presence path. Four 22-TOPS micro-cores. 88 TOPS `[V1]`; standby `[LPNPU r1 · C]`, now a Sentinel at about 22 µW typical, 60 µW hot (NPU-V2-SUMMARY) `[LPNPU · U]`
- **GNA (every family).** 0.5 TOPS INT8 at 45 mW, about 11 TOPS/W. Idle under 1 mW. 45 mW and <1 mW `[V1]`; TOPS `[GNA P1 · U]`

### Media and camera
- **BionzXR.** Encode costs 2.3 nJ/px. Sustained AV2 8K60 is about 4.5 W. VRV2 encode is 2 ms or less at 1080p120 (V1: under 6 ms). Families: Xeon 8 cores, Core Ultra 2–4, Atom Ultra 1. `[BionzXR r1 · U]`; core counts `[V1]`
- **MFX (every family).** Decode costs 0.25 nJ/px for AV1 at 8K120 (1.0 W). Four 1080p60 calls plus one 4K60 stream cost about 0.40 W. `[MFX r1 · U]`
- **IPU.** 8.5 W active and 0.3 W standby `[V1]`. HWTD cuts the IPU with the camera closed; see IDLE-LEDGER.md. Max input per family is in the table above.

### Audio (SoRT and Klangkerne)
- **Ray paths per 2.67 ms block, with S5 + L0 + sorting + compressed nodes:** Core 500 522,000; two-die families 1.04 M; Xeon 2.09 M. That is about 85× V1 at V1's power. `[SoRT r2 §5 · C]` (SoRT round 3 has since raised this to about 94×, Atom about 43×)
- **Peak audio power, combined:** Core 500 412 mW (same as V1); two-die families 758 mW; Xeon 1,450 mW. Headphone drive is extra. Idle 1.8 mW or less. `[SoRT r2 §5 · C]`
- **Atom:** without the S5 cache, Atom's BLAS sits in DRAM and gets 0.8× V1. With S5, the measured locality trace gives about 33×. This answers the V1 conflict in which Atom has no Kache yet its BLAS is described as living in Kache. `[SoRT r2 · C]`

### Memory
- **ZAM capacity (V1 SKU pages; the family pages give none, so these stay working figures. Francis, Dec 18: where the two differ, the family pages win):** Core 500 32–72 GB, Core Ultra 64–512 GB, X7 1 TB, X9 2 TB (Francis: 256 GB per stack × 8). `[V1; X9 · F]`
- **ZAM bandwidth:** X9 8 stacks about 42 TB/s (Elementalist V2). A two-stack C-series part is about 10.5 TB/s, which is a V1 change from "5–6 TB/s" and is open for Francis. `[Elementalist · F for X9; C-series · U]`
- **ZAM energy at 1.2 pJ/bit:** X9 peak about 403 W. A battery tier at 2–4 TB/s is about 19–38 W. `[1.2 pJ/bit · F; totals · A]`
- ~~**Kache latency (V1 SKU pages):** 12 ns on Core 500, 9 ns on Core i500, Core Ultra and Xeon.~~ Dropped (Dec 18, family pages win): the Kache tile page's ~8 ns stands. `[V1]`

## 3. Power by family

### Idle ledger against the 1 W rule (always-on parts, per tile doc)

| Always-on item | Idle figure | Source | Families |
|---|---|---|---|
| PSM (CSME, EGP vault, counters) | ≤15 mW | PSM-2 | all |
| Killer S1 radio + Bluetooth | ≤20 + ≤5 mW | S1-2 | all (×2 on DX and dual-chip Xeon) |
| I/O, four idle TB6 ports | ≤40 mW | IO-1 | laptop families |
| LPNPU keyword and presence path | <50 mW | LPNPU P1 | all but Core i500 |
| GNA | <1 mW | V1 | all |
| Klangkerne + SoRT | ≤1.8 mW | SoRT §5 | all |
| 2D Kanvas | <0.1 W (V1 idle) | V1 | all |
| Display, static panel | 0 W of drive | D1/D2 | all |
| Druid | 0 W, rail cut with no 3D work | Francis ruling | all with Druid |
| **Sum** | **about 0.23 W** | | before ZAM self-refresh and Kache retention |

Read: the listed always-on tiles take about a quarter of the 1 W budget. **Superseded in round 3** by [IDLE-LEDGER.md](IDLE-LEDGER.md): the tile rounds since then cut 2D Kanvas to 0.26 mW retained (2DKR r13) and the LPNPU to an about 22 µW event-driven Sentinel (LPNPU SENTINEL), add ZAM (10.6–45.0 mW at the base floor, 2.2–11.5 mW at the ZAM r4 stretch floor), the Kache hot tier and cut-tile residuals, and itemise wake latencies. Druid is not 0 W: its deep-cut residual is about 1.0–1.7 mW (Druid r3). Source and check tags for this table: PSM-2 `U`, S1-2 `U`, IO-1 `U`, LPNPU P1 `C`, GNA `V1`, SoRT §5 `C`, 2D Kanvas `V1`, Display D1/D2 `U`, Druid `F` (ruling).

### Active envelopes that the tile docs add
- **Core Ultra HX (Francis, Dec 16):** PBP about 55 W. MTP U3 125 / U5 160 / U7 200 / U9 250 W. Peaks 165 / 210 / 265 / 330 W. `[F]`
- **Core Ultra U / H / HK / V:** V1 generator Balanced = tier base × suffix multiplier. Only HK reaches docked Unleashed (650 W chip). `[V1]`
- **Xeon E1080 ×4 at base clock:** GPU 1,200–1,500 W. That fits the V1 2,000 W docked envelope. `[Elementalist · C; envelope V1]`

## 4. Area by family (tile estimates)

| Tile | Area | Source (check) |
|---|---|---|
| 2D Kanvas | about 16 / 19 / 39 / 66 mm² at 1 / 2 / 8 / 16 cores | 2DKR rounds 2–3 (U) |
| HNPU (256 TOPS) | 70–90 mm² (estimate) | HNPU §6 (C: ruled as estimate) |
| LPNPU (88 TOPS) | 20–30 mm² (estimate) | LPNPU §6 (C: ruled as estimate) |
| GNA | 1–3 mm² (estimate) | GNA §6 (U) |
| BionzXR (8 cores) | 42 mm² (V1) | BionzXR V1 (V1) |
| Display | 20.2 mm² V1 box; 32.1 mm² floorplan | Display C13 (U) |
| SoRT die | 7.2 mm² each (V1) | SoRT (V1) |
| Druid L2 (16 MB) | about 2.0 mm² | Druid round 2 (U) |

Package outlines (V1): Atom 12 × 10 mm; Core 500, Core i500 and Core Ultra 35 × 30 mm; Xeon 58.5 × 51 mm. The Atom outline is tight. The earlier V1 research put Atom tiles at about 130–145 mm² against about 89 mm² usable, which needs a stacked build. That question stays open for Francis.

## 5. Changes to round 1 caused by these figures

- **Core Ultra GPU (hub conflict 7) is superseded.** Francis directed Elementalist on every Core Ultra part (Dec 17). E980 is retired. U7-575HX carries E1070. The V1 lines "Up to ×1 Arc® Elementalist E1080 (X-suffix only)" and "Arc® Druid LP iGPU always present" no longer match V2. The family point ("Everything, at once") stays.
- **Atom BLAS in Kache (coordinator brief).** Answered by SoRT S5, as above.

## 6. Open for Francis (new in round 2)

1. ZAM and Kache standby power, so the idle ledger can close. (Round 3: ZAM figures added from ZAM r3; Kache hot tier estimated in IDLE-LEDGER.md.)
2. C-series ZAM: two stacks at about 10.5 TB/s, or V1's 5–6 TB/s.
3. 2D Kanvas core count for Core 500, Core i500 and Core Ultra non-16K parts: 1 or 2 cores.
4. Atom package area: a stacked build or a smaller tile set.
5. Core i500 HX suffix: V1 says HX means "higher end GPU", but i500 has no Elementalist.
