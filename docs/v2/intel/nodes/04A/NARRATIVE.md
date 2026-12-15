# 04A V2: narrative draft (for the page, not yet written)

Status: draft for the coordinator. Francis's framing: 04A is "an insane generational leap within Intel's A-series." 06E is "the world's first node built from the ground up for efficiency." Keep V1 superlatives: "The most advanced transistor node Intel has ever mass-produced" and the "world's most advanced mobile node" (Elementalist). Every claim below is tagged **G** (grounded, precedent exists) or **S** (speculative, must come true). Numbers come from README.md, STACKING.md and V1-FRAMING-DEEP.md.

## Lead
An insane generational leap inside Intel's A-series. 04A is the most advanced transistor node Intel has ever mass-produced, and Eventide is the first chip to put it in a package built to stack. (**G** for the naming and the stacking precedent; the "mass-produced" superlative is V1 canon.)

## Act 1: the node
- **0.4nm-class GAA, 4-stack nanosheets** (V1 spec card). **G** for GAA (18A ships RibbonFET); the 0.4 nm class is a V1 label, **S** beyond the published roadmap.
- **PowerVia 2.0 backside PDN** (V1). **G**: PowerVia shipped on 18A, TSMC A16 Super Power Rail is "ready for production in 2026".
- **0.35 V minimum operating voltage** (V1). **S**: needs SRAM Vmin at the same level (README.md G3).
- **Logic 85× vs 22 nm, SRAM 12.3× (per tier), 0.08 energy/op** (X9 model). **S**: the 85× logic needs CFET tiers past A3; the SRAM figure is only stated per SRAM tier (decision C).

## Act 2: stacking
- Stacking is native to 04A. Logic and SRAM stack through FOveros 2.0 (V1 "Advanced Stacked Silicon Interconnect (ASSI) 2.0"). **G** for SRAM on logic (AMD 3D V-Cache, TSMC SoIC, Foveros Direct); **S** for logic-on-logic on 04A (needs CFET, STACKING.md S3).
- Bond pitch: V1 says 0.4 µm. **S**: the best research is 1 µm die-to-wafer and 200 nm wafer-to-wafer for same-size dies (STACKING.md section 2; V1-FRAMING-DEEP 4c).

## Act 3: Kache Kore, "How Intel Beats x3D"
- AMD bolts one cache die onto a finished CPU as a costly add-on. Eventide stacks natively, logic and SRAM, on 04A.
- Kache Kore: 4 GB bLLC, shared across every tile, about 40× AMD's 3D V-Cache (V1 numbers, **G** as a ratio of V1's own figures).
- Stacked SRAM tier for Kache (KACHE-FRAMING.md). **S**: needs hybrid-bond yield at Kache's I/O count and a thermal path through the tier.

## Act 4: heat
- Heat is the hardest part. V1 says GaNSi lateral spreading at "peak 850 W/m·K" and "3× Si". **S**: these must come from a composite spreader (GaN-on-diamond or diamond-interlayer GaNSi) with an effective lateral value, not bulk GaN-Si (V1-FRAMING-DEEP 4a, 4b). **G** for the diamond spreader idea (GaN-on-diamond research; CVD diamond ~1,000–2,000 W/m·K).
- Stacked logic doubles W/mm² per footprint (STACKING.md section 3). One hot logic tier per footprint until a spreader is proven.

## Wording rules: each V1 term must be backed this way
- **"GaNSi"** is the GaNSi gate-stack and spreader system, not a bare gate material. Route: a GaN thermal layer integrated with the gate stack and the backside power layer, with a CVD-diamond spreader beneath. Speculative (**S**); needs the composite proven (V1-FRAMING-DEEP 4d).
- **"850 W/m·K"** is the effective lateral value of the composite, not a bulk GaN-Si property (V1-FRAMING-DEEP 4a). Speculative (**S**).
- **"3× Si"** is the composite's effective value (V1-FRAMING-DEEP 4b). Speculative (**S**).
- **"0.4 µm"** is the bond-pitch target for same-size wafer-to-wafer bonding, a stretch target past the 1 µm die-to-wafer research best (V1-FRAMING-DEEP 4c). Speculative (**S**).
- **AV2 encode badge** is a chip-level feature, not 04A. The media engines (MFX and BionzXR) sit on 14A-E and 06E. This is a factual correction, not a superlative.

## Open items
1. Stacking study numbers from the floorplan thread, for per-tier W/mm².
2. Elementalist's E1080 layer count: 3 layers, logic on SRAM, no logic-on-logic in the kept decisions. Splitting the logic is a new Francis decision (coordinator to ask when the heat numbers are in).
