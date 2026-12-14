# Ceraluminesium V2 — decision log
Owned and kept by the coordinator. Updated every time something is decided. Newest entries go at the bottom of each section.

## Baseline (V1, already on the 1.0 page)
- V1 began as MgAl2O4-type spinel, then moved to a functionally graded material (FGM): Mg-alloy core → Al buffer → Al/Al2O3 cermets → doped sapphire skin, ~1.65 mm wall. The impedance and CTE grading, and the dopant colour through the full skin depth, are already V1 features.
- Supports hundreds of dopant permutations.

## V2 targets (Dom-tron, Dec 14 2026)
- The WHOLE chassis is Ceraluminesium (phones, laptops, headphones). No bezels and no other trim material.
- NewGen Drop Spec (draft): 100 drops from 5 m onto granite, covering every face, edge and corner, plus −30 °C cold-soak runs. Pass = ZERO cosmetic damage: no cracks, chips or dents. Staying in one piece is not enough.
- Outer skin is ALWAYS full doped sapphire at Mohs 9. Nothing may lower surface hardness.
- Fiction level: NewGen. Plausible and within known physics, never magic.

## Accepted
- Compression Shield: surface compression from CTE mismatch, sized below delamination. Exploring ways to push it past the normal limit (see Open).
- Nitinol superelastic undercoat under the whole skin, so impacts are absorbed reversibly with no dents.
- Self-bezel geometry: large continuous radii, with no sharp edges anywhere.
- Flawless Skin: CMP to atomic smoothness. Any seal must leave the skin 100% crystalline sapphire (see entry 1, Dec 14 late).
- Star Ceraluminesium (rutile asterism) is a PREMIUM OPTION for Ti-doped variants only, not the default.
- Proposed, not yet vetoed: Spinel Lock interlayer at the Mg core (stops the Mg + Al2O3 reaction), Cr3+/Ti3+ single-ion dopants, and pressure-infiltration processing (sinter the ceramic first, then infiltrate the Al).

## Vetoed
- Self-Sealing Skin (Mohs 9 already makes micro-scratches a non-issue).
- Nacre / brick-and-mortar skin (haze, and it toughens by micro-cracking).
- ZTA transformation-toughened layer, crack-stop interlayers, and metal-rich soft corners: all of these design for breaking or denting instead of NOT breaking.

## Findings from simulation
- Dec 6 DFT (LDA): Ti/Fe and Ni/Ti pairs are endothermic, at +1.8 and +1.3 eV per dopant (unrelaxed), so they risk clustering. Cr, Ce, Nd, Pr and Eu are untested.
- Dec 14 live atomic-gradient artifact: https://claude.ai/artifact/FVk2EuqXozXwhJ28RvYELt
- Dec 14 toolbox: ceraluminesium/tools/README.md. OpenRadioss is blocked until github.com is allowed.

## Open
- Ways to push surface compression past the normal limit.
- Drop simulation of the real layer stack against the Drop Spec.

## Dec 14 late
1. Flawless Skin seal = an ALD alumina film a few nm thick, then annealed so it regrows as epitaxial crystal (solid-phase epitaxy onto the sapphire). The finished surface is single-crystal sapphire with no foreign coating, so Mohs 9 is untouched.
2. V1 already had the impedance ramp, so it isn't a V2 idea.
3. Proposed ways past the compression limit: (a) Dopant Stuffing: Cr3+ (0.615 Å) and Ti3+ (0.67 Å) are larger than Al3+ (0.535 Å), so a surface-rich dopant profile wedges the lattice into compression (the sapphire analogue of ion exchange in glass). (b) Ion-implant compression: implant below the amorphization dose and anneal (published: implantation raises the fracture strength of sapphire). (c) Stack (a) and (b) on top of the CTE mismatch.

## Dec 15 — can V2 meet the Drop Spec? (coordinator estimate, hand calc)
- Assumptions: 220 g phone, 5 m drop gives 9.9 m/s and ~10.8 J. Corner hit on granite, ~0.5 mm stopping distance, peak force ~20 kN.
- With a 5 mm corner radius, Hertz contact gives peak pressure ~6–7 GPa. The ring-crack tensile stress at the contact edge is ~0.9 GPa.
- Plain sapphire (~0.4–1 GPa real strength) would crack. V2 can resist ~3+ GPa (flawless-skin strength) plus 0.5–1 GPa of stacked compression, a margin of ~3–4×. ON PAPER: PASS.
- Granite crushes first (~200 MPa compressive strength), which spreads the contact and helps us.
- Scratches: PASS. Only diamond, moissanite, cBN, B4C and SiC can scratch it.
- RISKS FOUND: (1) Nitinol at −30 °C: superelasticity needs T > Af, so Af must be tuned below about −40 °C, or the cold drops will DENT. Ni-rich NiTi and ternary alloys can reach this. (2) 100 repeated drops plus humidity: sapphire suffers slow crack growth; the ALD-regrown skin and compression help. (3) Internals (battery, display) are outside the material's scope.
- Design rules adopted: corner radius ≥ 5 mm; skin strength ≥ 3 GPa; total surface compression ≥ 0.5 GPa; Nitinol Af ≤ −40 °C.
- Next: run a real drop simulation of the layer stack to confirm.
