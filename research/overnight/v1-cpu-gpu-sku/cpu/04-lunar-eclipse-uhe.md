# Dossier: Lunar Eclipse (UHE), V1

Source: `Intel/Eventide/CPU/LunarEclipse/index.html` (main e240fba). Verbatim: `../verbatim/CPU_LunarEclipse.txt`. Overview card "Low Power Island · UHE Core". See also project memory `lunar-eclipse-v2.md` (V2 notes; not V1).

## 1. V1 framing (verbatim)

- Eyebrow: "Low Power Island · Intel 06E · UHE Core · Architecture Deep Dive"; title "LUNAR / ECLIPSE".
- Tagline: "Last-generation P-core performance. E-core power consumption. The Lunar Eclipse UHE core on Intel 06E is the spiritual successor to Lunar Lake's efficiency-first philosophy, evolved to its logical conclusion: a core that makes the Compute Tile an optional upgrade, not the baseline."
- Badges: "Intel 06E · 0.6nm-class FinFlex GAA" · "+68% PPW vs Panther Lake LP-E" · "≥ PTL P-Core ST Performance" · "4.8 GHz Max Turbo" · "1.2W – 8W TDP Range" · "Compute Tile Optional — LP Island Handles All Typical Work"
- Stats: "4.8 GHz Max Turbo / ≥ PTL P-core single-thread" · "+68% PPW vs PTL LP-E" · "1.2W Min TDP Operating / Compute Tile off" · "−55% Min Operating Power vs Panther Lake LP-E"
- Section titles: "The LP Island Is First Choice, Not Fallback" · "The Lunar Lake Principle — Carried Forward" · "6-Wide Balance: Speed Without Waste" · "P-Core Performance at E-Core Power" ("the chart that defines …") · "Full System Cache Access" · "Efficiency Is an Architecture, Not a Compromise"
- Overview: "LUNAR ECLIPSE / Ultra High Efficiency · Next-Gen Lunar Lake Heir".

## 2. Spec table (L43–L75)

| Field | V1 |
|---|---|
| Core class | UHE — Ultra High Efficiency |
| Codename | Lunar Eclipse |
| Process node | Intel 06E · 0.6nm-class FinFlex |
| Base clock | 1.6 GHz |
| Max turbo | 4.8 GHz |
| Performance target | ≥ PTL P-core (ST) |
| TDP operating range | 1.2W – 8W |
| Idle power (gate off) | <0.2W |
| SMT | None |
| Pipeline decode width | 6-wide |
| L2 cache | 3 MB / core |
| Kache Kore™ access | Full — FOveros 2.0 photonic |
| TD dispatch priority | Class 0 — First Assignment |
| DVFS granularity | Per-cluster · multi-Vt ABB |
| Clock network | Resonant mesh · multi-Vt ABB |
| V8 HyperBOOST | Not supported |

ISA pills: present AVX2, VNNI, CET, 06E-DVFS, SSE4.2; absent AVX-512, AMX, P-SMT. Note: "AVX-512 excluded — 06E efficiency tradeoff."

## 3. Cache hierarchy (L121–L169)

| Tier | Size | Caption |
|---|---|---|
| L0 | 48 KB / core | "Instruction buffer — efficiency-optimized for LP Island workloads" (prose calls it "48 KB L0 extra-LLC") |
| L1 | 128 KB / core | "Private instruction + data cache per UHE core" |
| L2 | 3 MB / core | "Covers typical productivity working sets — browser, docs, comms" |
| L3 | 8 MB · LP Island shared | "Shared across UHE + LPE cores on LP Island (Intel 06E tile)" |
| L4 | Kache Kore 4 GB | "−70% latency vs DRAM"; miss → "ZAM / DDR6" |

## 4. Circuit tech claims (L85–L120)

- Resonant clock mesh: "on-die inductors that form LC oscillator circuits … Intel reports that the resonant mesh reduces clock network power by approximately 30%".
- Multi-Vt ABB, "<0.3 nA/µm" leakage floor, "<0.2W gate-off idle power and sub-nanosecond clock gating transitions".
- Per-cluster DVFS: "individual UHE clusters to operate at independent voltage-frequency points" (implies UHE comes in clusters; cluster size never stated).
- 6-wide rationale: "real-world instruction streams rarely sustain more than 5–6 useful instructions per cycle anyway".

## 5. PPW chart (SVG + prose)

PTL LP-E (Darkmont 14A) curve "needs roughly 8W to reach its peak performance level, which tops out at approximately 0.6×" (1.0 = PTL P-core ST). UHE crosses 1.0 "at approximately 4.8W". "UHE OPERATING ZONE (1.2–5W)", "0.4× and 1.0× P-core-equivalent performance". "+68% PERF-PER-WATT vs PTL LP-E at equivalent performance points"; "06E node's process-level efficiency (+54% PPW over 14A) accounts for the majority".

## 6. Gen-on-gen (vs PTL LP-E, Darkmont on 14A) (L170–L186)

ST performance +52% · Performance per watt +68% · Min operating power −55% · Process node PPW (06E vs 14A) +54% · Idle power (gate-off) <0.2W.

## 7. Feature cards (L187–L239)

Per-Cluster Granular DVFS · Resonant Clock Mesh · Multi-Vt Adaptive Body Biasing · TD Class 0 — First Assignment · FOveros 2.0 Photonic Access · Sub-Nanosecond Power Gating · CET Shadow Stack · LPNPU Co-Pilot Ready ("88 TOPS always-on LPNPU") · Sustained Productivity · Web Browsing · Video Conferencing · Battery-Critical Mobile ("1.2W minimum TDP").

## 8. Internal inconsistencies

1. **+52% ST vs PTL LP-E, yet ≥ PTL P-core.** The chart puts PTL LP-E peak at ~0.6× of PTL P-core. +52% over 0.6 = 0.91×, i.e. below P-core parity, contradicting "≥ PTL P-core (ST)" and the chart crossing 1.0. For parity, ST gain vs LP-E must be ≥ +67%.
2. **Node PPW**: +54% (this page, overview 06E card) vs Darkmont page "Node efficiency (06E vs 14A) +48%".
3. **"Class 0 — First Assignment" vs taxonomy.** Solar Eclipse says the TD has a "five-class dispatch taxonomy" with UHP = Class 1, DP = Class 2, SPE = Class 3. UHE = Class 0. Darkmont's class is never numbered (would be Class 4). Meanwhile this page says "Every thread begins its life on the LP Island", while the Darkmont page says "Darkmont handles everything it can before any other core wakes up" and the escalation goes LPE → UHE → Compute Tile. **Which core class gets first assignment is contradictory between the two LP Island pages.** The overview AFFINITY Supersaver profile ("Active silicon: LPE cores only") and Balanced ("UHE primary; LPE overflow") suggest it depends on profile.
4. **TDP range 1.2–8W**: the chart x-axis runs to 8W and says UHE crosses 1.0 at 4.8W; operating zone 1.2–5W. Consistent. But Atom phones (A5 etc.) run UHE at up to 3.4–5.0 GHz per the SKU ladder with phone TDP bases of 3–8W total.
5. **Clock overrides in SKUs**: Atom Ultra P9 runs UHE at 5.0 GHz (above this page's 4.8 GHz fixed max turbo). Core SKUs bin UHE turbo by suffix (4.2–4.8).
6. **"Lunar Lake … the LP island handled all typical user workloads … performance tile remaining powered off entirely"**: Lunar Lake's P-cores and E-cores are on the same compute tile; there's no separately powered "performance tile". See real-world note.
7. **UHE cluster size** never stated, though per-cluster DVFS is a headline.

## 9. Real-world statements to check

- Lunar Lake topology: 4 Lion Cove P-cores + 4 Skymont LP E-cores on one compute tile (TSMC N3B). The "LP island" is the 4 Skymont E-cores; there is no separate P-core tile that powers off. V1's description of Lunar Lake ("performance tile remaining powered off entirely") is a simplification at best. Flag, don't change.
- "Panther Lake LP-E core (Darkmont on Intel 14A)": PTL is Intel 18A. PTL LP-E cores have 4 MB L2 (doubled) per wccftech.
- "Cougar Cove on Panther Lake" as the last-gen flagship P-core: correct naming.

Sources: [wccftech PTL deep dive](https://wccftech.com/intel-panther-lake-deep-dive-18a-compute-tile-cougar-cove-p-cores-darkmont-e-cores/), [AnandTech Lunar Lake](https://at-web1.www.anandtech.com/show/21425/intel-lunar-lake-architecture-deep-dive-lion-cove-xe2-and-npu4/2).

## 10. Open questions

- Which is first assignment: UHE (this page) or LPE (Darkmont page)? Is it AFFINITY-profile dependent?
- Should the +52% ST be raised (to ≥ +67%) so parity with PTL P-core holds, or should "≥ PTL P-core" read "approaching"? Francis decides.
- UHE cluster size (2? 4?) for per-cluster DVFS.
