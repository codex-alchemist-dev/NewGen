# 04A: V1 framing, deep read of `Intel/Eventide/index.html` (follow-up to #154)

Every quote below was read in context on `origin/main` (Dec 15 2026). Line numbers are from the text extraction order of the page, not file lines. Speculative backing routes are marked **route**, and each has a "what must come true" line. Per the coordinator, V1 words are canon. The job is to back them, not to drop them.

## 1. Exact V1 words on 04A (Eventide index, spec table)

- "Four process nodes." (section heading) vs. "Eventide is the first consumer chip to leverage **three** distinct in-house Intel process nodes" (body). **Not a mismatch (audit).** The section shows four cards (04A, 06E, 14A-E and FOveros 2.0), so the heading counts FOveros 2.0. The body counts the three in-house nodes.
- "Intel 04A" / "Half-Nanometer Performance Node" (node name) vs. "0.4nm-class GAA w/ GaNSi gate material" (process generation). **Naming mismatch:** half-nanometer is 0.5 nm, the spec says 0.4 nm class.
- "The most advanced transistor node Intel has ever mass-produced"
- "Gate-All-Around nanosheet, 4-stack"
- "GaNSi advantage: Thermal conductivity 3× Si, near-zero tunnelling at sub-0.5nm"
- "Interconnect metal: Ruthenium local interconnect, MoSi² contact"
- "Power delivery: PowerVia 2.0 backside PDN + Hybrid Bonding"
- "3D stacking: Advanced Stacked Silicon Interconnect (ASSI) 2.0 — 0.4µm pitch hybrid bond"
- "Voltage scaling: 0.35V min operating; sub-threshold Vt control ±2mV"
- "Heat distribution: GaNSi substrate lateral thermal spreading; peak 850 W/m·K"
- "Tiles built on 04A: Compute, Kache Kore™, iGPU (Arc E1080), HNPU"

## 2. Stacking is already V1 vocabulary

V1 uses stacking as an existing term in several places, which supports Francis's point:
- Sonoral: "SoRT acoustic ray-tracing silicon **stacked** on the Klangkerne tile."
- ZAM: "compute logic with DRAM **stacks** on the FOveros 2.0 base tile."
- ASSI 2.0: "3D stacking … 0.4µm pitch hybrid bond."
- Eventide index tile diagram lists "FOveros 2.0 photonic" and "Hybrid Bonding" as shipped features.

## 3. Conflict to flag: Kache Kore "How Intel Beats x3D"

V1 frames Kache Kore **against** stacking:
- "AMD's 3D V-Cache stacks extra SRAM on top of the CPU die. Kache Kore™ is Intel's counter-strike — a dedicated 4 GB bLLC tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path."
- AMD column: "High cost: stacked silicon process." Kache column: "Intel 04A — cost-efficient at 0.4nm."
- "Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB."

So the V1 argument is that Kache is a flat, cost-efficient tile, and stacking is the AMD approach. Option C stacks Kache's SRAM, which reverses that claim. **This is a V1 framing conflict, not just a spec.** Two routes keep the words:
- **Route A (keep Kache flat):** Kache stays a flat 04A tile, as V1 says. Only the GRF-L4 and other SRAM stack. The 727 mm² reticle concern (option B) is then the cost. What must come true: a 414 mm² flat die on 04A is manufacturable, which it is not at 7x SRAM. **Not viable under B.**
- **Route B (stack it, reframe the claim):** Kache is stacked on a cheap base, and the framing becomes "stacked, but 40× the size and shared across every tile". The "high cost: stacked silicon" column becomes an AMD-only cost on a small cache. What must come true: a stacked 4 GB SRAM with hybrid bonding yield at its I/O count. This is the one that keeps option C. Needs Francis's wording call, so flag it.

## 4. Backing for the three claims the coordinator asked to keep

### 4a. "peak 850 W/m·K" (GaNSi lateral spreading)
- **Route:** a composite spreader. A GaN-on-diamond or diamond-interlayer stack, where CVD diamond (~1,000–2,000 W/m·K) does the lateral spreading and the GaN/Si layer carries the active devices. The 850 figure is then an **effective lateral value of the composite**, not a bulk property of GaN-Si.
- **Physics note:** 850 is below diamond's bulk value, so it is reachable only if the diamond layer is thick enough and well bonded. Bulk GaN-Si cannot reach 850 (silicon is ~150, GaN ~130).
- **What must come true:** wafer-scale CVD diamond at BEOL-safe temperature (~400 °C or below), a low thermal-resistance interface to the active layer, and the composite's effective value measured, not assumed.
- Matches the G2 (diamond spreader) item in README.md.

### 4b. "3× Si" thermal conductivity (GaNSi advantage)
- **Route:** "3× Si" (~450 W/m·K) is reachable as an effective value for the same composite, but not as bulk GaN-Si. State it as a composite effective value. What must come true: same as 4a.

### 4c. "0.4µm pitch hybrid bond" (ASSI 2.0) and "0.4µm hybrid bond pitch" (KUROCOAT, XCD-LED)
- **Route (stretch target):** 0.4 µm is below the 1 µm die-to-wafer research best (CEA-Leti, ECTC 2026) but within the 200 nm wafer-to-wafer research demo (imec / EV Group). So 0.4 µm is reachable **only for wafer-to-wafer bonding of same-size dies**. The X9 floorplan already uses same-size dies (the round-8 Elementalist base die matches the logic die). That is the natural fit.
- Die-to-wafer (for dies of different sizes) stays at ~1 µm.
- **What must come true:** wafer-to-wafer hybrid bonding at 0.4 µm in production, with overlay and yield to match. Research only today.

### 4d. "GaNSi" (the name, repeated across V1)
- **Route:** define GaNSi in V2 as the material system behind 4a and 4b: a GaN/Si-compatible composite with a CVD-diamond lateral spreader. The name stays. The word "gate material" in V1 should read as the active device layer in the composite, not as a gate dielectric (gate stacks are high-k plus metal, see README.md section 1).
- **What must come true:** the composite is manufacturable at the 04A node's BEOL budget.

## 5. Superlatives (kept as is, per the coordinator)
- "The most advanced transistor node Intel has ever mass-produced"; "world-first", "first consumer chip"; "the world's most advanced mobile node" (Elementalist); "the fastest-clocking x86 core ever". No route needed. Note: "Four process nodes" vs "three" should be fixed in V1 wording, or Francis decides which.

## 6. Mismatches to decide (not a card unless unresolvable)
1. "Four process nodes." vs "three distinct in-house Intel process nodes." (Eventide index)
2. "Half-Nanometer Performance Node" vs "0.4nm-class." (Eventide index)
3. Kache Kore as a flat tile (V1 "How Intel Beats x3D") vs stacked Kache (option C). Routes A and B above.

## 7. "World's first" and "first" lines touching 04A (for Francis's framing, Dec 15)

- **"World-First AV2 Encode"**: Eventide index, badge in the "COMPUTE / INTEL 04A" context next to "Arc Elementalist Xe5 / 256 TOPS NPU". The label sits with 04A, but which tile carries the encode engine should be checked on its own page (media engine block, `Intel/Eventide/index.html` around the "world-first AV2 hardware encode" lines). This is the only explicit "world-first" I found in a 04A-tagged context.
- **"world's most advanced mobile node"**: Eventide Elementalist card ("the world's most advanced mobile node"). Keep, per the coordinator.
- **"The most advanced transistor node Intel has ever mass-produced"**: Eventide index spec card. Keep.
- **"For the first time, server-grade thread counts"**: Venusmont (04A SPE). "first time" framing, not "world's first".
- **"the core that reintroduces Hyper-Threading to Intel's P-core class for the first time since Lion Cove removed it"**: Sunset Cove (04A DP).
- **"the first iGPU to decisively surpass dedicated desktop flagships"**: Eventide index and Elementalist (04A).
- **"the fastest-clocking x86 core Intel has ever committed to silicon"**: Solar Eclipse (04A UHP).

Not 04A (for the record): "enabling a world-first scenario where the system draws as little as 1–5W" is about Darkmont LPE on 06E. "The world's first hexa-spectral medium format sensor" is ILCE-0, not 04A.

## 8. Rulings (coordinator, Dec 15 2026, after Francis)

1. **"Three" vs "four" process nodes: no conflict.** "Three distinct in-house process nodes" counts the silicon nodes 04A, 06E and 14A-E. "Four process nodes" counts FOveros 2.0 as the fourth, packaging node. Francis confirmed this today. Record both.
2. **"Half-Nanometer Performance Node" vs "0.4nm-class": keep both.** The first is the marketing era name, the second is the spec label.
3. **Kache Kore "How Intel Beats x3D": open, pending Francis's card.** Recommended reframe, keeping the title: AMD bolts one cache die onto a finished CPU as a costly add-on, while Eventide stacks everything natively, logic and SRAM, through FOveros 2.0 on 04A. Alternatives: keep Kache flat with the old wording (fails the reticle limit at option B), or drop the section.
4. **"World-First AV2 Encode": chip-level, not 04A.** The media engines (MFX and BionzXR) sit on 14A-E and 06E, so the badge belongs to the chip. Remove it from the 04A list in section 7.
