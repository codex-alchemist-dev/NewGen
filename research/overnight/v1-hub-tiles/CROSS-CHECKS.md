# V1 Eventide: cross-page consistency tables

Overnight research (not V2). Source: `main` @ e240fba, text extracts in `sources/`, plus `Intel/Eventide/SKU/skus.json` (107 SKUs).
Every number below appears on **more than one** V1 page or data file. Each row gives the value on each page and a verdict:

- **OK**: same everywhere, or the values describe different things and reconcile.
- **DRIFT**: small wording or rounding differences, the same intent.
- **CONFLICT**: two pages say different things about the same quantity. A V2 designer must pick one.

Verdicts are a reading of V1, not decisions. Francis decides.

---

## 1. Cores and caches

| Quantity | Values found (page → value) | Verdict |
|---|---|---|
| X9 total CPU cores | ThreadDirector "372 CPU Cores Orchestrated" and "All 372 cores" (day-in-the-life) · skus.json X9-599HKX rows 32+24+288+16+16 = **376** · tile-sizes.js 86/tile × 4 + 32 LP = **376** | **CONFLICT.** Only the TD page says 372. Data and geometry agree on 376. |
| X9 CPU clocks | Hub core cards: UHP boost 6.0 GHz (V8 "10 GHz" effective) · DP 2.1 / 5.2 · SPE 1.8 / 3.6 · UHE 1.6 / 4.8 · LPE 0.8 / 3.0 GHz · skus.json X9-599HKX rows: 2.4/6, 2.1/5.2, 1.8/3.6, 1.6/4.8, 0.8/3 | OK. All boost clocks and four base clocks match; the UHP base (2.4) appears only in the data. |
| Compute-tile core mix | tile-sizes.js "86 cores across 3 architectures" · skus.json per tile 8 UHP + 6 DP + 72 SPE = 86 | OK |
| CPU L3 per Compute Tile | Solar Eclipse, Sunset Cove, Venusmont pages "12 MB / tile · 48 MB total" · tile-sizes.js "12MB L3 on the X-line" · **tile-catalog.js "per-tile 24MB L3 slice"** | **CONFLICT** (catalog only). |
| LP Island L3 | Lunar Eclipse, Darkmont "8 MB (LP Island shared)" · skus.json `l3MB: 8` on every LP-only SKU | OK |
| X9 L3 total | skus.json `l3MB: 56` = 48 (4 Compute Tiles) + 8 (LP Island) | OK, it reconciles. |
| "96 MB L3" | Hub hex-dump decoration "L3 CACHE CONTENTS · 96MB · 1,572,864 CACHE LINES" · Elementalist "L3 per tile 24 MB (new) · L3 total (×4) 96 MB" (**GPU** L3) | OK once read as the **E1080 GPU L3**. ⚠ Correction to dossier 13 §6.5: the hub's 96 MB is the GPU L3, not a CPU L3 claim. The only real CPU-L3 conflict is the catalog's 24 MB. |
| E1080 L2 | Elementalist "L2 per tile 12 MB", "BUMP 8 MB → 12 MB per tile", "48 MB L2 across ×4 tiles" | OK. The numbers coincide with CPU L3 (12/48 MB), which invites confusion in V2 copy. |
| X9 L2 total | skus.json `l2MB: 388`. From core pages: UHP 32×4 MB + DP 24×6 MB + SPE 32 clusters×2 MB + UHE 16×3 MB + LPE 4 clusters×1 MB = 128+144+64+48+4 = **388** | OK, exact. |
| X9 L1 total | skus.json `l1KB: 20992`. From core pages: UHP 32×256 + DP 24×256 + SPE 32×128 (per 9-cluster) + UHE 16×128 + LPE 4×128 (per 4-cluster) = **20,992 KB** | OK, exact. |
| X9 L0 total | skus.json `l0KB: 7680`. Pages: UHP 96 KB/core, DP 128 KB/core, UHE 48 KB/core, **Venusmont "24 KB / core"**. Per core: 3,072+3,072+768+6,912 = **13,824 KB**. The 7,680 total only works if SPE L0 is 24 KB **per 9-core cluster** (32×24 = 768). | **CONFLICT** (Venusmont page vs SKU data). |
| Kache Kore size | Hub, CPU pages, Elementalist, ZAM: flat "4 GB" · Sonoral "up to 4 GB on top-spec Core x9" · skus.json `bllcGB` 0/1/2/3/4 by SKU | **DRIFT.** The data and Sonoral scale it; the hub reads as fixed. |
| Kache latency | Elementalist "~8 ns" (×4) · ZAM "~8 ns" · Elementalist RT "<8 ns" · ThreadDirector "sub-8ns" · **Sonoral "round-trip from SoRT 9 ns"** | DRIFT. 9 ns can be read as 8 ns + one SoRT hop. Pick one number for V2. |
| Kache vs AMD x3D | Hub "40× AMD V-Cache size" and "over 4,000 MB" vs "x3D tops out at 192 MB" | OK. 4,096/96 = 42.7× per CCD; 4,096/192 ≈ 21×. "40×" only works against **one 96 MB V-Cache die**. The 192 MB part (Ryzen 9 9950X3D2, real, Mar 2026) gives ~21×. Not wrong as worded, but the two sentences use different baselines. |
| Kache "−70%" | Hub "−70% DRAM round-trips" · CPU pages "−70% latency vs DRAM" · Hub "eliminating DRAM round-trips entirely for hot data" | **CONFLICT.** One figure is attached to two different quantities. |
| Kache node | Hub "Intel 04A" · Elementalist "fabricated on Intel 04A alongside the compute tiles" · catalog "04A/06E hybrid interposer" | CONFLICT (catalog only). |

## 2. Memory (ZAM / DDR6)

| Quantity | Values found | Verdict |
|---|---|---|
| ZAM name | Hub "Zettascale Attached Memory" · ZAM tile and catalog "Z-Angle Memory" | CONFLICT |
| ZAM max capacity | Hub "Up to 1 TB ZAM" · ZAM tile "Up to 1 TB" · **skus.json X9 "2 TB on-package ZAM"** · **tile-sizes.js "full 2 TB config (8× 256 GB modules)"** · **Elementalist "up to 2 TB on-package ZAM"** | **CONFLICT.** The pages say 1 TB; the data, geometry and GPU page say 2 TB. |
| DDR6 max | Hub, ZAM tile "Up to 1 TB" · skus.json "up to 1 TB DDR6" · **Elementalist "up to 2 TB DDR6"** | CONFLICT (Elementalist only) |
| Max unified | Hub "Up to 2 TB (ZAM + DDR6)" · hub memory banner "2 TB Max Unified" · ZAM tile "2 TB … 1 TB ZAM + 1 TB DDR6" · skus.json X9 = 2 + 1 = **3 TB** · **Elementalist "up to 4 TB"** | **CONFLICT, four values (2 / 3 / 4 TB).** |
| ZAM bandwidth | Hub, ZAM, Elementalist "2–3 TB/s per controller · 5–6 TB/s effective" · **hub memory banner "6 TB/s Bandwidth"** | DRIFT. The banner takes the top of the range; 2×(2–3) = 4–6, so "5–6 effective" is itself a narrowing. |
| ZAM controllers | Hub "2× dual-channel (base) · 3× (higher SKU)" · ZAM tile "3rd dual-channel … Role Staging + capacity … DDR6" · Elementalist "2× dual-channel" | DRIFT. The third controller is DDR6, not ZAM. |
| Kache "comparable to GDDR7" | ZAM and Elementalist: "~8 ns … comparable to dedicated GDDR7" | Same claim on both pages. Real GDDR7 load-to-use is hundreds of ns, so this **undersells** Kache (see dossier 10). |
| Memory on non-X families | Hub, Atom families "LPDDR6X primary memory (8-24 GB)" / "(12-28 GB)" · skus.json Atom up to **48/56 GB** | CONFLICT (hub family cards vs data) |
| ZAM on Core i500 | skus.json: DDR6 only, no ZAM · Klangkerne "HRTF loaded from ZAM" (all tiers) | Gap. Audio assumes ZAM that some SKUs lack. |

## 3. AI compute

| Quantity | Values found | Verdict |
|---|---|---|
| HNPU peak | Hub, HNPU tile, Core Ultra, Xeon families, Druid "256 TOPS" | OK |
| HNPU per precision | HNPU tile table "180 TOPS (INT4); 64 TOPS (FP16)" · HNPU chart FP16 48T | CONFLICT (same page) |
| LPNPU | Hub, LPNPU, TD, Solar Eclipse, Lunar Eclipse, Darkmont, all families "88 TOPS", "<1.4W" | OK. Best-aligned number in V1. |
| Combined NPU | Hub "344 TOPS COMBINED", "Full 344 TOPS" = 256 + 88 | OK. Excludes Druid's ~553 TOPS XMX4E, the PSM "dedicated NPU" and GNA. |
| Druid XMX4E | Hub D390 "112 units · ~553 TOPS", tiers 80→395 and 48→237 · Druid page "~553 TOPS (D390, INT4)" | OK. A constant 4.94 TOPS/unit across tiers. Note that the LP iGPU out-TOPSes the HNPU (553 vs 256). |
| E1080 XMX5 | Hub "1,760 units · ~16,958 TOPS/tile", "7,040 units · ~67,830 TOPS" ×4; tier table 384 → 3,700 … 48 → 462 | OK. A constant 9.635 TOPS/unit; ×4 = 67,832. |
| Copilot+ multiple | HNPU "256 TOPS = 6.4× minimum 40 TOPS" | Arithmetic is right, but it compares INT2 against an INT8 bar (dossier 01). |

## 4. Power envelopes and AFFINITY

| Quantity | Values found | Verdict |
|---|---|---|
| Top envelope | Hub "2,000W" (×4) · TD "Up to 2,000W" · Xeon family "2000W Unleashed, docked" | OK |
| Bottom envelope | Hub "0.5–5W" Supersaver · TD "0.5W on a park bench" | OK |
| Day-in-the-life Unleashed | TD "1,850W overnight path-traced render" | OK, under the 2,000 W cap. |
| Performance profile | Hub "Typical TDP 55–95W" · TD "55 – 175 W" | **CONFLICT** |
| Performance+ | TD only, "175 – 300W" | Single-page. Francis keeps it. |
| Battery/Balanced name | Hub "EFFICIENCY" · TD "CASUAL" | CONFLICT |
| TD own power | TD "~2–3 W typical" vs Supersaver 0.5–5 W, "0.8W reading on the train" | Tension (dossier 14) |
| GNA power | Hub "sub-milliwatt" · GNA tile 45 mW active / <1 mW idle · TD "microwatt-class" · catalog "milliwatt-class" | **CONFLICT, four magnitudes** |
| HNPU power | HNPU table "~6–8 W sustained; ~12–14 W turbo" · HNPU escalation card "~6–12 W" | DRIFT |
| Druid | Hub tiers "2W – 15W", "1W – 8W", "3W floor" · Druid "3-5W during inference" | OK (different modes) |

## 5. Interconnect (FOveros 2.0)

| Quantity | Values found | Verdict |
|---|---|---|
| Aggregate bandwidth | Hub "448 Tbps" (×4) · Elementalist "448 Tbps" (×2) | OK |
| Energy/bit | Hub and Elementalist "0.08 pJ/bit" | OK |
| Latency gain | Hub "−70% vs copper" (Foveros 1.0) · Elementalist "−70% latency vs copper" and, in the gen-on-gen table, "−65% vs EMIB (prior gen)" | DRIFT. Two baselines. |
| GPU tile-to-tile | Elementalist "<2 ns", "3.2 TB/s bisection" | Single page. 3.2 TB/s = 25.6 Tbps, about 6% of 448 Tbps. Not contradictory. |
| Kache streaming | Elementalist and TD "<8 ns / sub-8ns zero-copy" | OK |
| Spelling | Hub, CPU pages, Elementalist (mostly) "FOveros 2.0" · Elementalist (once), TD, ZAM, Klangkerne, Killer, catalog "Foveros 2.0" | DRIFT. Francis's canonical name is **FOveros 2.0** (FiberOptic-VEROS). |
| What it covers | Hub "every tile-to-tile data path … photonic" · Elementalist "Compatible tiles: Xe5 GPU only" · Druid "direct 06E↔04A bond" · Klangkerne SoRT 0.4 µm hybrid bond under the FOveros name | CONFLICT on scope (dossier 17) |

## 6. Platform I/O and display versions

| Quantity | Values found | Verdict |
|---|---|---|
| Thunderbolt | Hub and I/O tile "Thunderbolt 6" · catalog "Thunderbolt 5" · IPU, BionzXR, hub Sony card "Thunderbolt 5" for cameras | CONFLICT (catalog). Camera "TB5" can be read as camera-side capability. |
| PCIe | Hub, I/O, Display "PCIe 6.0" · catalog "PCIe 7.0/6.0", Display catalog "eDP 2.0 over PCIe 7.0" | CONFLICT (catalog) |
| USB4 | Hub, I/O "USB4 Gen 5 (80 Gbps)" · catalog "USB4 Gen 4×2" | CONFLICT. Neither is a real name; real is USB4 v2 / "USB 80Gbps". |
| eDP / HDMI | Hub, Display "eDP 1.6", "HDMI 2.2" · catalog "eDP 1.5", "HDMI 2.1 FRL" | CONFLICT (catalog) |
| Max display | Hub "16K at 1200Hz on a single cable" · I/O "16K@60 over TB6" · Display "16384×9600 @1200 Hz" | CONFLICT on which cable (dossier 07) |
| Wi-Fi radio | Killer "Wi-Fi 7" · LPNPU SONAR "WiFi 6 / 6E" | CONFLICT |

## 7. Audio

| Quantity | Values found | Verdict |
|---|---|---|
| Motion-to-ear | Sonoral "6.4 ms" · Klangkerne "6.5 ms full-RT · 2.9 ms raw" | DRIFT (0.1 ms) |
| SoRT area | Klangkerne and Sonoral "7.2 mm²" · tile-sizes.js 7.2 mm² · Klangkerne 18 mm² | Open: 4 SoRT × 7.2 = 28.8 mm² vs the 18 mm² Klangkerne die (V2 floorplan note) |
| Audio API | Hub "Intel × B&O Sound API" · Klangkerne "Sonica™" | CONFLICT (naming) |
| Klangkerne node | Hub "14A-E" · Klangkerne "14A-E + 04A" (SoRT on 04A) | DRIFT. Hub omits SoRT. |

## 8. Media

| Quantity | Values found | Verdict |
|---|---|---|
| AV1 8K240 | Hub prose "AV1 decode at 8K240" · hub spec "Encode Peak … 8K240 AV1" · BionzXR "8K240 AV1 Encode" | CONFLICT (encode vs decode) |
| MFX max | MFX "Max Resolution 8K @ 60fps" · MFX table AV1/AV2 "8K120" | CONFLICT (same page) |
| MFX encode list | MFX tile H.264/H.265 · hub adds AV1 | CONFLICT |
| BionzXR area | BionzXR "42 mm²" · tile-sizes.js render ≈ 54 mm² | DRIFT |
| BionzXR cores | Xeon family "8× BionzXR" · Core Ultra "up to 4" · Atom Ultra "Single BionzXR core (tiny)" · MFX "8 high-performance cores" | OK per tier. MFX's "8" holds only on X500. |

## 9. Nodes and tile placement

| Tile | Hub node list | Tile page / catalog | Verdict |
|---|---|---|---|
| Thread Director | 14A-E (hub TD card) | 04A (TD page, catalog) | CONFLICT |
| Kache Kore | 04A | catalog "04A/06E hybrid interposer" | CONFLICT |
| 2DKR | 14A-E | LPNPU page "same LP Island" (06E) | CONFLICT |
| MFX | 14A-E, hub labels it "LP Island" | MFX tile 14A-E | DRIFT (label) |
| GNA | not named in 14A-E list | catalog 14A-E; GNA page "Klangkerne tile" | Gap |
| SoRT | not in 04A list | Klangkerne "04A" | Gap |
| ZAM controller | not in 14A-E list | ZAM tile "Intel 14A-E Controller" | Gap |

## 10. Counts, names and dates

| Quantity | Values found | Verdict |
|---|---|---|
| Year | Hub header and footer "2028" · GNA timeline "Eventide (2026)" · Klangkerne, Sonoral, AcoustX footers "NewGen Conglomerate · 2026" | DRIFT. Footers are a site copyright year; the GNA timeline is a real conflict. |
| Tile domains | Hub "12 Discrete Tile Domains" · catalog 19 tile types | CONFLICT (counting rule unstated) |
| Families | Hub "four tiers" · six families (Core 500, i500, Ultra 500, Xeon 500, Atom 500, Atom Ultra 500) | CONFLICT |
| OS | PSM "Alloy OS" · hub "Eventide OS" · AFFINITY "NewGen's custom OS" · Klangkerne "Alloy OS" | CONFLICT |
| DP / SPE / LPE expansions | DP "Dense Performance" (hub) / "Data Path" (TD, LPNPU) · SPE "SPammable E-Core" / "Spatial Processing Engine" / "Scalar Parallel Engine" · LPE "Low Power Efficiency" / "Low Power Execution" | CONFLICT |
| PSM expansion | Hub "Platform Security & Management" · I/O "Power & Security Management" | CONFLICT |
| Killer chip | Killer, hub "S1" · catalog "two X1 chips" | CONFLICT (catalog) |
| LP Island counts | Hub Atom "0-2× UHE + 6-8× LPE" · skus.json up to 3 UHE, 5–6 LPE · Atom Ultra hub "2× UHE" vs data 2–4 | CONFLICT |
| SKU suffixes | Hub suffix reference omits **T** · skus.json uses T | Gap |

---

## Summary: where the conflicts come from

1. **tile-catalog.js is the biggest outlier.** It is the lone dissenter on Thunderbolt, PCIe, USB4, eDP, HDMI, the CPU L3, the Kache node, the Killer chip name and the TD node. It reads like an earlier spec revision that was never resynced with the hub.
2. **The Elementalist page runs ahead of everyone on memory** (2 TB ZAM + 2 TB DDR6 = 4 TB). skus.json and tile-sizes.js side with it on 2 TB ZAM. The hub and ZAM pages still say 1 TB.
3. **The Thread Director page carries its own copies** of several hub numbers: 372 cores, CASUAL, 55–175 W, 04A. In each case the TD page is the odd one out against hub plus data, except the node, where TD and catalog outvote the hub.
4. **The SKU data is the most internally consistent source.** L1 and L2 totals rebuild exactly from the core pages; L3 = 48 + 8. The one mismatch is the SPE L0 per-core vs per-cluster rule.
5. **The well-aligned numbers** (LPNPU 88 TOPS / <1.4 W, HNPU 256, 448 Tbps, 0.08 pJ/bit, 2,000 W, XMX TOPS/unit) are the ones a V2 page can reuse without a decision.
