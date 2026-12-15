# V1 Eventide: names, spellings and expansions across pages

Overnight research (not V2). This lists every brand term, acronym expansion and spelling variant found in the hub, tile, technology, family and GPU/CPU page text plus `tile-catalog.js` / `tile-sizes.js` (main @ e240fba).
Counts are raw occurrences in `sources/*.txt` and the two JS files. "Dominant" means the most frequent form. **Canon** is marked only where Francis has ruled (project memory); everything else is Francis's call.

## 1. Spelling variants (same thing, different spelling)

| Term | Forms found (count, top files) | Note |
|---|---|---|
| FOveros 2.0 | **FOveros 2.0** 60 (HUB 16, LunarEclipse 8, TD 7, ZAM 6, catalog 6…) · Foveros 2.0 14 (Klangkerne 5, catalog 5, Elementalist 2, Sonoral 1, TD 1) · FOVEROS 2 (caps headings) | **Canon: "FOveros 2.0" = FiberOptic-VEROS** (Francis). The 14 "Foveros 2.0" instances are V1 drift. Plain "Foveros" is reserved for Intel's real copper Foveros. |
| 2D Kanvas renderer | **2DKR** 31 · 2DKanvas 12 (family pages, catalog) · Kanvas2D / 2D Kanvas 13 (TD 5, HUB 3) · catalog id `kanvas2d` | One product, three spellings. Family pages use only "2DKanvas". |
| BionzXR | **BionzXR** 64 · BIONZ XR 2 (hub, Sony heritage context) | Sony's real mark is "BIONZ XR". V1 uses "BionzXR" as the Eventide product and "BIONZ XR" for the Sony lineage. That's a defensible split. |
| LP GPU | LPiGPU 11 (HUB 8, Display 3) · LP iGPU 10 (Druid, families, catalog) | Same block (Arc Druid). |
| Big GPU | HPiGPU 5 (Display 3, HUB 1, HNPU 1) · "Arc E1080" 68 · "Elementalist" | Display page also calls it "High-Performance **Discrete** GPU" / "dGPU" (dossier 07 §6.10). |
| Thread Director | "Thread Director" 87 · "HW-TD" 5 (HUB 4, TD 1) · "Hardware Thread Director" | "HWTD" (used in V2 work) never appears in V1. |
| AFFINITY | **AFFINITY™** 40 · "Affinity" 2 (hub family cards: "Full Affinity system", "Full Affinity + vPro") | Caps form dominant. |
| XCD-LED | XCDLED 9 (Display 8) · XCD-LED 2 · XCD-DIAC 1 · "Direct In-Array Color micro-LED" | The NewGen product is **XCD-LED** (its own page); the Display page mostly misspells it. |
| Killer chip | Killer S1 10 · "X1 chip(s)" 2 (KillerS1 page 1, catalog 1) | X1 is the OPPO phone chip; S1 is Eventide's. |
| QuickSync | "QuickSync" 35 · "Quick Sync" 0 | Intel's real mark is "Quick Sync Video". V1 is consistently "QuickSync". |
| V8 HyperBOOST | "V8 HyperBOOST" 43, no variants | Consistent. |

## 2. Acronym expansions that disagree

| Acronym | Expansions (page) |
|---|---|
| **bLLC** | "**beyond-Last-Level Cache**" (hub, Kache section) · "**bandwidthLLC**" / "bLLC (bandwidthLLC)" (Elementalist) |
| **DP** (core class) | "Dense Performance" (hub) · "Data Path" (TD, LPNPU) |
| **SPE** | "SPammable E-Core" (hub) · "Spatial Processing Engine" (TD) · "Scalar Parallel Engine" (catalog) |
| **LPE** | "Low Power Efficiency" (hub) · "Low Power Execution" (TD, LPNPU) |
| **PSM** | "Platform Security & Management" (hub) · "Power & Security Management" (I/O) |
| **ZAM** | "Zettascale Attached Memory" (hub) · "Z-Angle Memory" (ZAM tile, catalog). **The real Intel + SAIMEMORY program is "Z-Angle Memory"** (web-checked; see 00-INDEX) |
| **SONAR** | "Intel SONAR" (Killer) · "Signal Observation and Nearfield Analysis Radar" (LPNPU) |
| **BVH** | bounding volume hierarchy (RTU5, SoRT, TD) · "Basis Vector Hierarchy" (BionzXR VRV1) |
| **UHP / UHE** | consistent: Ultra High Performance / Ultra High Efficiency |

## 3. One thing, several names

| Concept | Names used |
|---|---|
| Operating system | "Alloy OS" 13 (PSM 7, Klangkerne 6) · "Eventide OS" 2 (hub) · "NewGen's custom OS" (AFFINITY/TD) |
| Audio software stack | "Sonica™" runtime (Klangkerne only, 10) · "Intel × B&O Sound API" (hub) · "Sonoral™" (implementation) · "AcoustX" (open spec) |
| Battery mid profile | "EFFICIENCY" (hub) · "CASUAL" (TD) |
| Kache Kore role | "bLLC" · "L4" · "Shared Cache Interposer" (catalog codename) · "Central cache for all tiles" |
| Power management owner | Thread Director (hub, TD) · PSM / "PUNIT" (hub PSM card, 1 mention) · PSM "AFFINITY power sequencing" (catalog) |
| Chip family | "Core Ultra 500 / Xeon 500 Series" (hub header) vs six families · Sonoral's "Laptop-class" tier (not a family name) · "Core x9" (Sonoral) vs "Core™ Xeon® 9" (hub) |
| NewGen display | XCD-LED (product) vs the Display page's "5-channel RGB+C+Y" description (6-primary RGBMCY is NewGen canon via Puretone™ on the CRT-VR/XCD-LED pages) |

## 4. Branding marks (™/®) usage
- ™ is applied consistently to **Kache Kore™, AFFINITY™, Sonoral™, Klangkerne™, Sonica™**. (Puretone™ does not appear in any V1 Eventide page; it is CRT-VR/XCD-LED canon.) Other names (BionzXR, 2DKR, SoRT, ZAM, FOveros 2.0, HyperBOOST) carry no mark in V1. A V2 brand sheet would decide one rule.
- "Core™ Xeon® 9" is the X9 family name on the hub and TD page. Family file names use "CoreXeon500".

## 5. Suggested single forms for a V2 brand sheet (options, not decisions)
These are listed only so Francis can tick or change them. The dominant V1 form is proposed by default:
FOveros 2.0 (canon) · 2DKR (long form "2D Kanvas Renderer"?) · BionzXR · LP iGPU · Arc E1080 / Elementalist · Thread Director (HWTD internally) · AFFINITY™ · XCD-LED · Killer S1 · ZAM = Z-Angle Memory (matches the real program) · bLLC = ? (beyond-LLC or bandwidth-LLC) · DP/SPE/LPE expansions = ? · OS name = ? · audio API name = ?
