# Dossier: Darkmont (LPE), V1

Source: `Intel/Eventide/CPU/Darkmont/index.html` (main e240fba). Verbatim: `../verbatim/CPU_Darkmont.txt`. Overview card "Low Power Island · LPE Core". Memory note: Elementalist V2 notes say Darkmont is "unchanged" in V2 and shader compiles become a HW TD job class on Darkmont (V2, not V1).

## 1. V1 framing (verbatim)

- Eyebrow: "Low Power Island · Intel 06E · LPE Core"; title "DARKMONT — LOW POWER EFFICIENCY".
- Tagline: "0.18W per core. The always-on heartbeat of the Eventide APU — handling background tasks, notifications, and ambient intelligence while the rest of the chip sleeps."
- Badges: "0.18W / CORE" · "INTEL 06E LP ISLAND" · "PTL E-CORE REBIN" · "−80mV UNDERVOLT BIN" · "SUB-µW IDLE / CLUSTER" · "LOWEST POWER x86 CORE IN PRODUCTION"
- Stats: "0.18W Min Power / Core / Lowest in lineup" · "1–5W System Active Draw / LPE island only" · "3.0 GHz Max Turbo on Intel 06E node" · "−72% Min Power vs PTL E-Core / Same IPC class, fraction of power"
- Parts: "Part 1 — The Always-On Philosophy / The Core That Never Sleeps" · "Part 2 — What Darkmont Handles / The Always-On Workload Map" · "Part 3 — Pipeline Architecture & Power States / Rebinned for Minimum Power" · "Part 4 — Comparison, Cache Hierarchy & Gen-on-Gen / Darkmont in Context" · "Part 5 — Architectural Features / Efficiency by Design"
- Key lines: "entire clusters of Darkmont cores consume less power than a single status LED." · "thermal silence" · "the laptop is indistinguishable from being powered off." · "Darkmont exists to be small, cold, and always ready." · LPNPU + Darkmont = "the 'ambient intelligence layer'".
- Overview: "DARKMONT / Low Power Efficiency · Rebinned E-Core on 06E"; "enabling a world-first scenario where the system draws as little as 1–5W total under active light use."

## 2. Spec table (L44–L82)

| Field | V1 |
|---|---|
| Architecture base | PTL E-Core (Darkmont) rebin |
| Process node | Intel 06E (Low Power) |
| Tile | Low Power Island |
| Base clock | 0.8 GHz |
| Max turbo | 3.0 GHz |
| Undervolt bin | −80mV certified |
| Min power / core | 0.18W |
| System active draw | 1–5W (LPE island) |
| L2 cache | 1 MB / 4-core cluster |
| Idle power | sub-µW / cluster |
| Power gate latency | <1ns |
| SMT | None |
| V8 HyperBOOST | Not supported |
| Kache Kore access | via FOveros 2.0 |
| LPNPU co-pilot | Connected |

ISA pills: present SSE4.2, AVX2, VNNI, CET; absent AVX-512, AMX, P-SMT, TBM 5.0.

## 3. Workload map (L83–L113), "power draw when handled exclusively by the LPE island"

Background Sync ~0.3W · Email Checking ~0.2W · Music Playback ~0.4W · Clock / Timers ~0.18W · Wake-on-Voice ~0.5W · Notifications ~0.2W · Thermal Management ~0.18W · System Telemetry ~0.25W.

## 4. Power states (L114–L139)

"ACTIVE (0.18W) · CLOCK-GATE (<0.01W) · POWER-GATE (sub-µW)"; "Core spends >90% of time in gate-off states · <1ns transition latency · zero software-visible penalty". "+22% IPC over the identical architecture on Panther Lake's 14A node … comes entirely from 06E's superior transistor characteristics".

## 5. Comparison table (verbatim, L169–L194)

| Spec | LPE Darkmont (06E) | LPE Darkmont (PTL 14A) | UHE Lunar Eclipse (06E) |
|---|---|---|---|
| Min power / core | 0.18W | 0.65W | 1.2W |
| Max turbo | 3.0 GHz | 2.8 GHz | 4.8 GHz |
| IPC (relative) | 1.22× | 1.0× | Different arch |
| L1 cache | 128 KB / 4-core | None | 128 KB / core |
| L2 cache | 1 MB / 4-core | 1 MB / 4-core | 3 MB / core |
| L3 cache | 8 MB (LP Island shared) | None | 8 MB (LP Island shared) |
| Primary role | Always-on heartbeat | Background E-core | Efficiency P-core |
| Undervolt bin | −80mV | None | None |

## 6. Cache hierarchy (L195–L224)

L1 128 KB / 4-core cluster ("Cluster-shared instruction + data L1") → L2 1 MB / 4-core cluster → L3 8 MB LP Island shared → L4 Kache Kore 4 GB ("Full bLLC access from LP Island — no bandwidth penalty") → DRAM. No L0.

## 7. Gen-on-gen (vs PTL E-core, Darkmont on 14A) (L225–L241)

Min power / core −72% · System idle draw −60% · IPC (same Vf) +22% · Node efficiency (06E vs 14A) +48% · Gate-off leakage sub-µW.

## 8. Feature cards (L242–end)

−80mV Factory Undervolt · Sub-Nanosecond Power Gating · Sub-µW Idle Per Cluster · Per-Cluster DVFS Granularity · LPNPU Wake-on-Voice · Predictive App Dispatch · CET Shadow Stack · FOveros 2.0 Photonic Access · Background Apps & Sync · Audio Playback ("~0.4W total CPU draw") · Always-On Voice & Presence · Connected Standby ("sub-2W system draw").

## 9. Internal inconsistencies

1. **Same architecture, +22% IPC.** "Darkmont's pipeline is architecturally identical … the same decode width, the same execution backend" yet "+22% IPC at the same voltage and frequency" from the node alone. A node can't raise IPC at the same frequency; it could only raise frequency or lower power. But the comparison table also gives the 06E part a new 128 KB shared L1 and an 8 MB L3 that the PTL part "None" lacked, which *would* raise IPC. The page attributes the gain to the node, not the caches. Same "+22% IPC vs 14A at same frequency" appears in the overview 06E node card ("IPC advantage").
2. **Node efficiency +48% here vs +54% PPW on Lunar Eclipse/overview.**
3. **PTL column "L1 None"**: every real core has an L1. Likely meant "no shared cluster L1".
4. **First-assignment conflict** with Lunar Eclipse (see UHE dossier §8.3).
5. **Min power 0.18W/core vs "sub-µW idle"**: fine (active vs gated). But overview AFFINITY "Supersaver: Active silicon LPE cores only … Typical TDP 0.5–5W" while this page says 1–5W system active draw, and Atom pages give a 0.05W idle floor.
6. **Overview LPE card "Primary use case: BG tasks, video, calls"** and "Video playback, Zoom calls, web browsing … within the LPE's sustained operational envelope" vs Lunar Eclipse page assigning video conferencing and web browsing to UHE.
7. **Cluster count**: SKU model gives 2–8 LPE (Core 500 2–5, Core Ultra 4, Xeon 16, Atom 5–8). Core Ultra/Xeon counts of 16 = 4 clusters; Core 500 C3 has 2 LPE (half a cluster), C9 has 5 (1.25 clusters); Atom A3 6, P7 8. Non-multiple-of-4 counts conflict with "1 MB / 4-core cluster".
8. **TBM 5.0 struck** here (fine), but V1 lists Darkmont's ISA as "VNNI" while real Darkmont supports AVX-VNNI (naming only).

## 10. Real-world statements to check

- **PTL Darkmont L2 = 4 MB per 4-core cluster** (and PTL LP-E L2 doubled to 4 MB), not "1 MB / 4-core" (wccftech PTL deep dive). V1's PTL column is a real-world error.
- **PTL is 18A**, not 14A.
- **PTL E-core max turbo**: V1 says 2.8 GHz; real PTL E-cores are ~3.8 GHz on top parts (H-series). Not verified this session; check before raising.
- Darkmont decode is 9-wide (3×3); V1 just says "PTL E-core width" (no conflict).
- "LOWEST POWER x86 CORE IN PRODUCTION" is a superlative claim; fine for product voice.

Sources: [wccftech PTL deep dive](https://wccftech.com/intel-panther-lake-deep-dive-18a-compute-tile-cougar-cove-p-cores-darkmont-e-cores/), [Tom's Hardware PTL](https://www.tomshardware.com/pc-components/cpus/intel-takes-the-wraps-off-panther-lake-first-18a-client-processor-brings-the-best-of-lunar-lake-and-arrow-lake-together-in-one-package).

## 11. Open questions

- Keep "+22% IPC from node" wording, or attribute it to the new cluster L1 + LP L3 (which the comparison table already shows)?
- Is LPE or UHE the first-assignment class (and does Supersaver vs Balanced decide)?
- Should LPE counts in SKUs be whole clusters of 4?
