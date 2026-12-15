# Dossier: Venusmont (SPE), V1

Source: `Intel/Eventide/CPU/Venusmont/index.html` (main e240fba). Verbatim: `../verbatim/CPU_Venusmont.txt`. Overview card "Compute Tile · SPE Core".

## 1. V1 framing (verbatim)

- Eyebrow: "Compute Tile · Intel 04A · SPE Core · Architecture Deep Dive"; title split "VENUS / MONT".
- Tagline: "Nine cores fit where one used to stand. The Venusmont SPE — Spammable Performance E-Core — is a paradigm shift in x86 density, bringing server-class thread counts to a mobile chassis by stacking extreme core density on Intel 04A with full AVX-512 and VNNI2 support intact."
- Badges: "Intel 04A · 0.4nm-class GAA" · "9× Core Density per UHP Area" · "288+ Cores in X500 SKU" · "AVX-512 + VNNI2 Full Width" · "4-Wide Decode · Area-Optimized" · "No P-SMT · No V8 HyperBOOST"
- Stats: "9× Cores Per UHP Area / same Intel 04A die footprint" · "288+ Max Cores in X500 / 4 compute tiles populated" · "+320% Core Density vs PTL E-Core" · "+280% MT Throughput vs PTL / same thermal envelope"
- Section titles: "The Server Farm in Your Chassis" · "Same Area. 9× Cores." · "Narrow. Dense. Massively Parallel."
- Key lines: "raw thread count is itself a performance metric" · "massively parallel tasks rarely benefit from deep speculation within individual cores" · "Venusmont is deeply aware of its domain." · "make -j288 is no longer hypothetical."
- **Name expansion differs**: page tagline "Spammable Performance E-Core"; spec table "SPE — Spammable E-Core"; overview "SPammable E-Core · Extreme Density".

## 2. Spec table (L39–L67)

| Field | V1 |
|---|---|
| Core class | SPE — Spammable E-Core |
| Codename | Venusmont |
| Process node | Intel 04A · 0.4nm-class GAA |
| Core density ratio | 9× per UHP Solar Eclipse area |
| Base clock | 1.8 GHz |
| Max turbo | 3.6 GHz |
| SMT | None |
| Pipeline decode width | 4-wide (area-optimized) |
| L0 cache | 24 KB / core shared |
| Shared L2 per cluster | 2 MB / 9-SPE cluster |
| Power state | Per-core fine-grained gate |
| Max cores in X500 SKU | 288+ (4 compute tiles) |
| TD dispatch class | Class 3 — Parallel Density |
| V8 HyperBOOST | Not supported |

ISA pills: present AVX-512, VNNI2, AVX-VNNI, CET; absent AMX, P-SMT, TBM 5.0.

## 3. Cache hierarchy (L112–L139)

| Tier | Size | Caption |
|---|---|---|
| L0 | 24 KB / core | (SVG: "L0: 24 KB / CORE (SHARED IN CLUSTER) · small L0 acceptable at 4-wide rate") |
| L1 | 128 KB / 9-cluster | "Shared instruction + data L1 across all 9 SPE cores in cluster" |
| L2 | 2 MB / 9-cluster | "9 cores share 2 MB — primary bulk cache for cluster-wide working sets" |
| L3 | 12 MB / tile · 48 MB total | "4 tiles × 12 MB" |
| L4 | Kache Kore 4 GB | "−70% latency vs DRAM"; miss → "ZAM / DDR6" |

## 4. Gen-on-gen (vs Panther Lake E-core) (L140–L149)

Core density +320% · MT throughput +280% · Perf/W (parallel) +38% · Max thread count +900%+. Overview card repeats density/MT/Perf-W.

## 5. Scaling illustration (verbatim)

"8T — light batch tasks / 32T — 3D rendering frame / 64T — simulation sweep / 128T — parallel compile / 288T — full saturation", captioned "Illustrative scaling curves — not claimed benchmark results".

## 6. Internal inconsistencies

1. **"L0 24 KB / core shared"**: per-core and shared at once. The SKU generator interprets it as 24 KB per 9-core cluster (`speTotal * (24/9)` in total L0), i.e. 2.7 KB/core effective, while the page caption says 24 KB per core.
2. **9× density vs full-width AVX-512 "sized identically to those in the DP core"** (L~107). The page says only the integer front-end and OOO engine are simplified. A full DP-size AVX-512 unit per Venusmont core while nine cores fit in one UHP footprint is very hard; V1 gives no area budget. Not a contradiction in words, but the claim stack needs a mechanism in V2 (e.g. shared/time-multiplexed 512-bit units per cluster).
3. **Per-tile vs total cores**: "288+ (4 compute tiles)". SKU model: Xeon = 72 SPE per Compute Tile (8 clusters), X9 = 288, X7 (2 tiles) = 144; Core Ultra = 9/18/27/36 (1–4 clusters). "+" implies more than 288 exists, but no SKU exceeds 288.
4. **Overview tier text**: Core Xeon 500 card "288+ SPE cores", Core Ultra "Limited SPE cores", overview SPE card "The X500 SKU can house hundreds of SPE cores". Consistent.
5. **"Hardware threads" wording**: "288+ simultaneous hardware threads" for SPE alone; total X9 threads per generator = 32 UHP + 24 DP×2 + 288 SPE + 16 UHE + 16 LPE = 400 threads (368 cores).
6. **Name expansion** of SPE differs in three places (see framing).
7. Max thread count "+900%+" vs PTL: PTL max 16 cores; 16 × 10 = 160. Only meaningful if "vs PTL E-core count" (PTL has 8 E + 4 LP-E = 12). 288/12 = 24×. The base isn't stated.

## 7. Real-world statements to check

- PTL E-core Darkmont: 9-wide decode (3×3 clustered), 416-entry OOO window, 4 MB L2 per 4-core cluster (wccftech PTL deep dive). So Venusmont (4-wide) is narrower than the core it claims to beat by +280% MT; that's fine as invention through density, but "+320% density vs PTL E-core" should be read as cores per area.

## 8. Open questions

- Is a "cluster" (9 SPE) really one UHP-area unit including its L1/L2? Generator comment says "one cluster … occupies roughly the die area of a single UHP/DP core."
- Should AVX-512 be per-core full width, or shared per cluster? V1 explicitly says per-core identical to DP.
- What does "+" in "288+" mean (spare/redundant clusters, future SKU)?
