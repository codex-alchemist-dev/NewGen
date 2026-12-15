# Foveros 2.0: initial research on E-O/O-E latency vs electrical links (Dec 15 2026)

Status: first pass, web sources only. Physics check pending from the coordinator.

## Sourced facts
- UCIe targets single-digit ns die-to-die latency. Energy targets: 0.5 pJ/bit standard package (up to 25 mm), 0.25 pJ/bit advanced package (up to 2 mm). Bandwidth density about 5.2 Tbps/mm advanced, 0.9 Tbps/mm standard. Source: ecrionix.org UCIe primer.
- Photonic CPO platforms: Broadcom, NVIDIA and Lightmatter switch-class parts sit under 10 ns per hop. Ayar Labs about 10 ns per chiplet hop. Intel OCI under 10 ns plus time of flight. MOSAIC a few ns with no DSP/FEC. Energy: 4.6 to 7 pJ/bit today. Avicena LightBundle about 1 pJ/bit. Source: simpletechtrend review of Nature Electronics 2026 CPO.
- Monolithic-integration endpoint below 100 fJ/bit is a post-2030 projection, not a measurement (same review).
- Lightmatter Passage M1000: 114 Tbps aggregate optical bandwidth, 256 fibers at 448 Gbps, 56 Gbps NRZ, 8-lambda WDM. No energy, latency or reach figures. Vendor spec, no measured test conditions (lightmatter.co press release).
- 112G SerDes: 1 to 2.3 pJ/bit (same review).

## Coordinator-kept figures that the sources do NOT support yet
- 1 Pbps tile-to-tile: about 9x the M1000 aggregate figure. Needs a source or a stated architecture.
- 10 fJ/bit: 10x below the review's post-2030 monolithic endpoint (100 fJ/bit). Treat as speculative.
- 2.6 to 2.9 ns hop: above the UCIe single-digit-ns target and well above the sub-ns electrical PHY at 2 mm reach. This is the gap that matters for "always faster".

## Physics framing (for the coordinator to check)
- Optical hop latency = time of flight + E-O (driver, modulator) + O-E (photodiode, TIA) + serialisation + any CDR/FEC/DSP.
- Time of flight in a Si waveguide at group index about 4.2 is about 14 ps/mm. Flight is not the problem at 2 to 10 mm.
- The electrical reference is not wire flight either. At package reach it is the PHY pipeline and serialisation, which is sub-ns at 2 mm.
- Conclusion: "always faster at every distance" cannot be met by shrinking flight. The fight is over the fixed conversion and framing overhead. The bar at the shortest reach is roughly the electrical PHY latency, so the target must be set per reach, not as one number.

## Routes, graded
1. No DSP, no FEC, no CDR, NRZ direct-drive microring with forwarded clock. Grounded in MOSAIC-class claims (few ns). Sub-ns is speculative.
2. Wider WDM, lower lane rate: serialisation falls with lane count. Grounded in principle. Needs a lane-count vs latency model.
3. Remove E-O-E from pass-through hops: keep light across tile-to-tile paths and convert only at the endpoints. Grounded as a topology idea. Speculative for latency below 1 ns.
4. Co-integrate modulator drivers and TIAs in the bonded die stack (hybrid-bonded, sub-um). Speculative. Needs wire lengths below 10 um to pay off.
5. Electrical below a break-even distance, optical above it. Grounded but breaks "ALWAYS". Recommend this is put to Dom-tron as a choice.

## Next
- Coordinator to check the physics above and rule on the 1 Pbps, 10 fJ/bit and 2.6 to 2.9 ns figures.
- Repo copy under docs/v2/intel/foveros-2/ on branch v2-docs is NOT done yet. Needs a PR after coordinator OK.
