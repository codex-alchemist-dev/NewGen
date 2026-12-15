# FOveros 2.0: "always faster than electrical" architecture (working draft)

Status: working draft, Dec 15 2026. Speculative items are labelled. Physics check by the coordinator is recorded below. Figures marked TARGET are design targets, not measurements.

## Core idea
Flight time is not the problem. Light moves at about 7 ps/mm in SiN and about 13 to 14 ps/mm in Si, which is negligible at 2 to 10 mm. The fixed cost of conversion (E-O, O-E, serialisation, framing, FEC, CDR) is what makes optical links slow. FOveros 2.0 removes that fixed cost and keeps the per-mm cost low.

## Graded items

| # | Item | Grade | What must be true |
|---|------|-------|-------------------|
| 1 | Receiverless O-E: Ge photodetector bonded onto the receiving gate (about 1 fF), photocurrent swings the logic node directly. No TIA, no CDR. Target 5 to 15 ps. | Grounded in principle (Miller-style receiver), speculative at scale | Bond capacitance held near 1 fF; detector responsivity and dark current good enough at the gate; logic node swing reliable at the target bit rate. |
| 2 | Direct-drive E-O: plasmonic or microring modulator driven straight from a CMOS gate, no driver chain. Target about 10 ps at more than 100 GHz. | Grounded in lab devices; speculative as a product | Modulator bandwidth and drive voltage compatible with core-voltage CMOS; thermal tuning and lock solved at package scale. |
| 3 | No SerDes: wide WDM at core clock, clock-forwarded and source-synchronous. No serialisation, framing or FEC in the hop. | Grounded in principle | Lane count high enough to keep the per-lane rate at core clock; skew across lanes and wavelengths held inside the sampling window; error rate met without FEC. |
| 4 | Low-index waveguides (SiN, n about 2) for about 7 ps/mm, against about 13 ps/mm for Si. | Grounded (group index of SiN) | Loss and bend radius acceptable for package-scale routing at the chosen wavelength. |
| 5 | Vertical hybrid-bond contacts, no conversion. Framed as part of the bond, not as an interconnect. | Grounded (hybrid bonding exists) | Bond pitch and contact resistance meet the vertical-link target. |

## Latency budget (coordinator model, TARGET)
- Optical lateral hop: about 25 to 30 ps fixed + about 7 ps/mm (SiN).
- Electrical lateral hop: UCIe-A PHY latency (about 1 to 2 ns TX+RX, coordinator target, not measured here) + about 50 ps/mm (optimally repeated on-package copper, 30 to 70+ ps/mm).
- Floorplan hop figures (2.6 to 2.9 ns) must be updated to sub-100 ps of link latency plus router time.

## Physics check (coordinator, Dec 15)
- "ALWAYS" holds for lateral tile-to-tile links if the fixed conversion cost is killed, not the flight time.
- Every lateral hop is over 1 mm, so FOveros 2.0 wins those hops. Vertical hybrid-bond contacts are the exception and are framed as part of the bond.
- The 1 Pbps and 10 fJ/bit figures are Francis's targets, labelled speculative.

## Caveats the reviewer should weigh (added by the research thread)
1. The electrical side is fixed at UCIe-A PHY (about 1 to 2 ns TX+RX, coordinator target) plus about 50 ps/mm of optimally repeated wire. An earlier draft compared optical fixed cost against wire delay only, which left out the PHY. With the PHY included, the crossover moves far beyond 1 mm, so the lateral win is more robust. The 1 to 2 ns figure is a target, not a measurement, and must be cited before it counts as grounded.
2. The optical 25 to 30 ps fixed budget is aggressive. It stacks receiverless O-E, direct-drive E-O and clock-forwarding skew. Each item needs a measured number before the sum counts as grounded.
3. A direct sub-mm electrical bridge with no PHY (wire only) is the strongest electrical competitor. It is outside the 1 mm lateral case and should be stated as such.
4. Shipping precedent today is CPO at under 10 ns per hop and 4.6 to 7 pJ/bit (Lightmatter, Ayar, Broadcom, NVIDIA, Intel OCI). The sub-100 ps target is a large jump and needs its own page of evidence.

## Open items
- Electrical PHY latency number to use in the comparison.
- Lane count and per-lane rate for the 1 Pbps target.
- Responsivity and bond capacitance for the receiverless O-E.
- Floorplan update for the hop figures.
