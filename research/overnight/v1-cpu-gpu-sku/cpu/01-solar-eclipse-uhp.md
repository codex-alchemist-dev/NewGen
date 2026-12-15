# Dossier: Solar Eclipse (UHP), V1

Source: `Intel/Eventide/CPU/SolarEclipse/index.html` on main (e240fba). Verbatim extract with line numbers: `../verbatim/CPU_SolarEclipse.txt` (cited as L###). Overview card: `../verbatim/Overview.txt` ("Compute Tile · UHP Core").

## 1. V1 framing (verbatim)

- Eyebrow: "Compute Tile · Intel 04A · UHP Core · Architecture Deep Dive"
- Tagline (hero): "The fastest-clocking x86 core Intel has ever committed to silicon. Designed from the ground up to push frequency ceilings that the laws of physics said were impossible — made achievable by the thermal properties of Intel 04A's GaNSi gate material and the architectural intelligence of V8 HyperBOOST."
- Hero badges: "Intel 04A · 0.4nm-class GAA" · "8-Wide Decode Front-End" · "V8 HyperBOOST · Exclusive" · "6.0 GHz Max Turbo (TBM 5.0)" · "4 MB Private L2" · "No SMT — By Design"
- Hero stats: "6.0 GHz Max Turbo / TBM 5.0 · single core" · "8W Decode Width / widest on compute tile" · "4MB L2 Per Core / + 96 KB L0 extra-LLC" · "+67% Peak Clock vs PTL / vs Panther Lake P-Core"
- Section titles: "The Case for Width and Speed" · "The 8-Wide Machine" · "Feed the Front-End" · "Class 1 — Frequency-Bound Dispatch" · "V8 HyperBOOST / 10 GHz. All 8."
- Key lines: "The Solar Eclipse has one job. Everything about it is optimized for that job." · "No Intel core since the late Alder Lake era has pushed the frequency boundary as an explicit design goal." · Overview: "No SMT — threads are power, not sharing." · "it does not react to throttle events, it prevents them."
- Overview card name: "SOLAR ECLIPSE / Ultra High Performance · P-core Evolution"; "The UHP is Intel's fastest-clocking x86 core ever. Built wide for heat dispersion, it sacrifices peak IPC density in favor of raw frequency headroom."

## 2. Full spec table (verbatim, L39–L75)

| Field | V1 value |
|---|---|
| Core class | UHP — Ultra High Performance |
| Codename | Solar Eclipse |
| Process node | Intel 04A · 0.4nm-class GAA |
| Transistor type | GaNSi nanosheet, 4-stack |
| Power delivery | PowerVia 2.0 backside PDN |
| Base clock | 2.4 GHz |
| Max turbo (TBM 5.0) | 6.0 GHz |
| V8 HyperBOOST effective | 10 GHz (sustained burst) |
| SMT | None — by architectural decision |
| Decode pipeline width | 8-wide |
| L0 extra-LLC cache | 96 KB / core |
| L2 private cache | 4 MB / core |
| Burst duration (V8) | 8–40 ms / cycle window |
| Octet grouping | 8-core V8 firing sequence |
| TD dispatch class | Class 1 — Frequency-Bound |
| Physical core size | Large (thermal spread layout) |
| Voltage floor (04A) | 0.35V minimum operating |
| Thermal conductivity | GaNSi · peak 850 W/m·K |

ISA pills (from HTML classes): **exclusive** V8 HyperBOOST, TBM 5.0; **present** AVX-512, AMX, VNNI2, TSX-NI, CET, ENQCMD, CLDEMOTE. No absent pills.

Overview card adds: "Burst Duration ~8–40ms / cycle", "HW scheduler use: Pre-distributed", "Core size: Large (thermal)", "L0 extra-LL cache 96 KB/core".

## 3. Cache hierarchy (verbatim, L97–L136)

| Tier | Size | V1 caption |
|---|---|---|
| L0 | 96 KB / core | "First-level instruction buffer — feeds 8-wide decode under high-freq load" |
| L1 | 256 KB / core | "Private instruction + data cache — second tier above L2" |
| L2 | 4 MB / core | "Covers most per-thread working sets — reduces L3 and bLLC fabric accesses" |
| L3 | 12 MB / tile · 48 MB total | "Shared across all UHP + DP + SPE cores on Compute Tile — 4 tiles × 12 MB" |
| L4 | Kache Kore™ bLLC 4 GB · APU-shared | "Shared across all CPU, GPU, and NPU tiles — −70% latency vs DRAM" → miss to "ZAM / DDR6" |

## 4. Pipeline (prose + SVG labels)

- 8-wide decode, "deliberately streamlined out-of-order engine rather than the ultra-deep ROB and extensive execution port array of the DP", µOP cache + Loop Stream Detector ("hot loops bypass decode → thermal relief during sustained workloads").
- SVG: "INST FETCH | TBM 5.0 thermal-aware", "BRANCH PREDICTOR | indirect + cond. hybrid", "8-WIDE DECODE | widest on chip ↑", "REORDER BUFFER | OOO · thermally-limited", "FP / VECTOR PORTS | AVX-512 · AMX · VNNI2", "RETIRE / WRITEBACK | architectural state commit · V8 burst window tracking".
- No ROB size, no port count, no branch predictor size given anywhere in V1.

## 5. Gen-on-gen claims (vs Panther Lake P-core, Cougar Cove) (L137–L147)

| Metric | V1 |
|---|---|
| Peak single-core clock | +67% |
| IPC — single-thread | +18% |
| ST burst (V8 HyperBOOST) | +210% |
| Perf / mm² on 04A | +62% |
| Active power reduction | −48% |

(+62% / −48% are the same numbers the overview gives for the 04A node vs 14A.)

## 6. Thread Director (L148–L183)

"Class 1 — Frequency-Bound in the Hardware Thread Director's five-class dispatch taxonomy"; "sub-100ns arbitration latency"; "monitors every core's thermal headroom continuously via Turbo Boost Max 5.0 telemetry"; LPNPU "88 TOPS always-on" predicts dispatch class "before they become runnable", "the target UHP core has pre-staged its TBM 5.0 frequency target accordingly." Feature cards: Class 1 Dispatch · TBM 5.0 Telemetry · LPNPU Co-Pilot · Sub-100ns Arbitration. Workloads: Competitive Gaming · Video Export · Build & Compilation · Real-Time Signal Processing.

## 7. V8 HyperBOOST (L186–L249)

- Badges: "Ford Motor Company Collab" · "UHP Solar Eclipse Exclusive" · "External PSU + Cooler Required".
- "operates all 8 UHP Solar Eclipse cores in a hardware-scheduled sequential burst pattern … maintaining effective 10 GHz throughput across sustained, frequency-bound single-threaded and near-single-threaded workloads."
- "Ford's powertrain thermal engineering contributed critical insights on heat distribution and sustained-power management under cyclic maximum load."
- Stats: "10 GHz effective throughput", "8 UHP cores in V8 sequence", "8–40 ms per burst window cycle".
- "V8 HyperBOOST is a Unleashed-profile feature only." "The Hardware Thread Director automatically disables V8 HyperBOOST when running on battery."
- Firing diagram: 1 FIRE, 2 COOL, 3 COOL, 4 FIRE, 5 WIND, 6 FIRE, 7 WIND, 8 COOL; "FIRING SEQ: 1-4-6-3-8-5-7-2 (offset thermal spread)".
- Table: Max turbo (any 1 core) 6.00 GHz · V8 HyperBOOST clock 10.00 GHz · Burst window 8–40 ms per cycle · Scheduler HW Thread Director · Thermal data source TBM 5.0 real-time · Power requirement External PSU + cooler.
- Overview calls it "V8 HyperBOOST 1.0".

## 8. Internal inconsistencies (V1 vs V1)

1. **"Widest" decode.** Hero stat says 8-wide is "widest on compute tile", and the pipeline SVG says "widest on chip ↑", but Sunset Cove (same Compute Tile) is 10-wide, and the Solar Eclipse prose itself says "This is not the widest on-chip — the DP Sunset Cove core has a 10-wide decode".
2. **"8W Decode Width"** hero stat reads as 8 watts; the same pattern appears on Sunset Cove ("10W"). Almost certainly meant "8-W(ide)".
3. **V8 needs exactly 8 UHP cores, but SKUs vary.** V8 is described as "all 8 UHP cores" / "octets". The SKU generator gives UHP counts of 2, 4, 6, 8 per Compute Tile and 16 or 32 on Xeon (8 per tile × 2 or 4 tiles), and still prints "all 8 UHP (Solar Eclipse) cores" and the 1-4-6-3-8-5-7-2 sequence on every unlocked SKU with UHP (e.g. U3-536HK has 2 UHP, I3-535HK has 4). See SKU dossier.
4. **V8 clock is binned per suffix in SKUs** (HK = 9.9 GHz, HKX = 10.0 GHz) while this page says "10 GHz" as a fixed architectural number.
5. **L3 size.** This page: 12 MB per Compute Tile, 48 MB total "4 tiles × 12 MB". Overview hexdump decoration: "L3 CACHE CONTENTS · 96MB". Elementalist page: GPU L3 96 MB ×4. The 96 MB banner is ambiguous (possibly the GPU figure). Separately, the V2 floorplan thread uses 24 MB L3 (V2, not V1).
6. **"−70% latency vs DRAM"** (cache L4 caption) vs Lunar Eclipse prose "roughly 70% lower than DDR6 DRAM round-trip latency" vs overview Kache section "−70% DRAM round-trips for hot worksets" (a count, not a latency) vs FOveros "−70% tile-to-tile latency vs Foveros 1.0 copper". Same number, four different meanings.
7. **TBM 5.0 ownership.** Solar Eclipse marks TBM 5.0 as "exclusive". Sunset Cove's pipeline SVG says "INST FETCH | TBM 5.0 · dual-thread", and the overview says TBM 5.0 does "continuous per-core voltage-frequency profiling" (all cores). Darkmont and Venusmont list TBM 5.0 as absent; Lunar Eclipse and Sunset Cove don't list it.
8. **+67% peak clock vs PTL.** 6.0 GHz / 1.67 = 3.6 GHz, which isn't a PTL P-core turbo. 10 GHz / 6.0 GHz = 1.67, so the +67% matches V8 vs this core's own turbo, not vs PTL. (See real-world note.)

## 9. Real-world statements in V1 to check (searched Dec 15 2026)

- "Lion Cove and Cougar Cove … pursued IPC efficiency obsessively: narrower and more intelligent decode": Cougar Cove is reported as **8-wide decode** (wccftech PTL deep dive), so "narrower" is questionable, and Solar Eclipse's 8-wide equals Cougar Cove's width.
- "No Intel core since the late Alder Lake era has pushed the frequency boundary as an explicit design goal": Raptor Lake Refresh (i9-14900KS, 6.2 GHz) came after Alder Lake. Wording "late Alder Lake era" may be meant to include Raptor Lake; flag for Francis, don't change.
- Panther Lake's top P-core turbo is **5.1 GHz** (Core Ultra X9 388H, Intel CES 2026 materials / wccftech leak). 6.0 / 5.1 = +18% peak clock, not +67%.
- Panther Lake is built on **Intel 18A**, not 14A (all PTL sources). V1 throughout says "Panther Lake's 14A". This is a V1 real-world error to raise with Francis (do not fix silently).

Sources: [wccftech PTL deep dive](https://wccftech.com/intel-panther-lake-deep-dive-18a-compute-tile-cougar-cove-p-cores-darkmont-e-cores/), [Tom's Hardware PTL 18A](https://www.tomshardware.com/pc-components/cpus/intel-takes-the-wraps-off-panther-lake-first-18a-client-processor-brings-the-best-of-lunar-lake-and-arrow-lake-together-in-one-package), [wccftech 5.1 GHz](https://wccftech.com/intel-panther-lake-core-ultra-series-3-cpu-final-clocks-skus-leak-maxes-out-at-5-1-ghz/amp/).

## 10. Open questions for Francis

- Is V8 a per-tile octet (8 UHP per Compute Tile, so 4 octets on X9) or one octet per package? What do SKUs with 2/4/6 UHP do under V8 (smaller "V4/V6" sequences, or no V8)?
- Is "+67% peak clock vs PTL" meant as V8 10 GHz vs PTL, or turbo 6.0 vs PTL?
- Real Ford V8 firing orders: Coyote 5.0 = 1-5-4-8-6-3-7-2 (confirmed, [rerev](https://rerev.com/firing-orders/ford/5-0l/)); classic 5.0 HO = 1-3-7-2-6-5-4-8 (general knowledge). V1's 1-4-6-3-8-5-7-2 doesn't match either; is it meant to be an Intel-specific order "inspired by" Ford, or should it be Ford's actual order?
- ROB size, ports, branch predictor: V1 is silent; the V2 CPU-core thread will need numbers.
