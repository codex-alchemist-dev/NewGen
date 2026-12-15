# 04A: V1 framing (verbatim)

Every quote below was checked against `origin/main` at the time of writing. Each one is a claim or tagline the V1 pages make about 04A, written as it appears. Francis says framing and exact words matter as much as specs, so V2 keeps this language consistent or says on purpose where it changes.

## Quotes by file

### `Intel/Eventide/index.html`
- "The most advanced transistor node Intel has ever mass-produced"
- "0.4nm-class GAA w/ GaNSi gate material"
- "Thermal conductivity 3× Si, near-zero tunnelling at sub-0.5nm"
- "GaNSi substrate lateral thermal spreading; peak 850 W/m·K"
- "Advanced Stacked Silicon Interconnect (ASSI) 2.0 — 0.4µm pitch hybrid bond"
- "Most cost-efficient node on package; reduces BOM on non-critical tiles"
- "World-first photonic tile interconnect in a consumer package"
- "Eventide is the first consumer chip to leverage three distinct in-house Intel process nodes"
- "The most architecturally ambitious APU Intel has ever built."

### `Intel/Eventide/CPU/SolarEclipse/index.html`
- "The fastest-clocking x86 core Intel has ever committed to silicon."
- "Designed from the ground up to push frequency ceilings that the laws of physics said were impossible"
- "The Intel 04A node is an equal partner in this design."
- "GaNSi · peak 850 W/m·K"
- "GaNSi nanosheet, 4-stack"
- "only core in the Eventide lineup"

### `Intel/Eventide/CPU/Venusmont/index.html`
- "Nine cores fit where one used to stand."
- "a paradigm shift in x86 density"
- "9× Core Density per UHP Area"

### `Intel/Eventide/GPU/Elementalist/index.html`
- "The centerpiece is Kache Kore: a 4 GB bLLC"

### `Intel/Eventide/GPU/Druid/index.html`
- "The headline metric is −35% power per transistor compared to Intel 04A"

### `Sony/ILCE-0/index.html`
- "04A — world's most advanced"
- "Intel 04A · performance node"

### `Sony/XCD-LED/index.html`
- "Lithographically defined at Intel 04A (0.4nm-class GaNSi GAA)."
- "04A substrate achieves 850 W/m·K lateral thermal spreading."
- "KUROCOAT can be fabricated as a separate tile at 0.4µm hybrid bond pitch"
- "0.4nm-class, +62% perf/mm² vs 14A, 850 W/m·K lateral thermal spreading."

### `Intel/Eventide/CPU/LunarEclipse/index.html`
- "the thermal burst architecture requires the GaNSi substrate of the 04A node, not available on the 06E LP Island."

## Claims that need a decision before V2 copies them

1. **"peak 850 W/m·K" (GaNSi lateral spreading)**, on Eventide index, Solar Eclipse, and XCD-LED. Diamond is far higher than silicon (~150 W/m·K); copper is ~400. A GaN-Si substrate at 850 W/m·K is not a grounded material property. V2 should not repeat it without a source.
2. **"0.4µm pitch hybrid bond" (ASSI 2.0, Eventide index)** and **"0.4µm hybrid bond pitch" (KUROCOAT, XCD-LED)**. This is finer than the 1 µm research best we found (CEA-Leti, ECTC 2026) and far below TSMC SoIC (6 µm) and Foveros Direct (9 µm). It is a V1 framing claim, not a roadmap fact. V2 needs Francis's call on whether it stays as a NewGen claim, marked speculative.
3. **"GaNSi gate material" / "GaNSi nanosheet"** repeated across pages. Same issue as the GaN-Si note in README.md section 1.
4. **"push frequency ceilings that the laws of physics said were impossible"** (Solar Eclipse). Framing only. Keep the spirit, but the physics claim behind it rests on items 1 and 3.
5. **"first consumer chip to leverage three distinct in-house Intel process nodes"**, **"World-first photonic tile interconnect in a consumer package"**, **"The most advanced transistor node Intel has ever mass-produced"**. These are superlatives. They are V1 framing, and V2 should match or soften them with Francis.

## Stat pattern to keep consistent
- Perf/area and power claims are always stated relative to a named node: "+62% perf/mm² vs 14A" (XCD-LED), "−35% power per transistor compared to Intel 04A" (Druid), "9× Core Density per UHP Area" (Venusmont).
- Venusmont uses the same die-footprint comparison wording on the page itself: "DIE AREA COMPARISON · SAME 04A FOOTPRINT".

Method: pages scanned were all of `origin/main` containing "04A", "0.4nm", "GaNSi" or "Intel 04A" (136 files). SKU pages repeat the same boilerplate and were checked once, not individually. The Venusmont, Darkmont, LunarEclipse, Sonoral, ThreadDirector and generator scripts (`scripts/`, `assets/tile-*.js`) were scanned for line text but not every line was read in depth. A fuller read of the 45 Eventide index lines is still open.
