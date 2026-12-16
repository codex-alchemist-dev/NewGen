# Round 252: P4 third pass (UCIe partner-chiplet port on the photonic base)

Item: P4, rank 53, value 0.23, conf 0.7. Second pass: round198/211.

## Movable assumption
r198: multi-vendor silicon interop is proven only at 16 GT/s (UCIe-S, Mar 2026), so the partner port certifies at 16 GT/s first. A 2026 report of 32 GT/s silicon would raise the certified floor.

## Fresh source (G, vendor)
Cadence IP blog, "Cadence Tapes Out 32GT/s UCIe IP Subsystem on Samsung 4nm Technology" (10 Feb 2026), fetched: 32 GT/s UCIe subsystem taped out on Samsung SF4X; 4-32 Gbps range; "builds on silicon-proven 32GT/s and 16GT/s IP"; vendor claims "robust interoperability with any UCIe solution" (not independently verified); background recalibration from -40 °C to 125 °C. No pJ/bit or package type.

A search hit for Intel + Alphawave UCIe interop now redirects to Qualcomm's data-center page (Alphawave Semi appears to be part of Qualcomm); not used as evidence.

## Overlap check (read-only origin/v2-docs)
Kept FOveros 2.0 docs use UCIe-A **only as the electrical comparator** (DECISIONS P7: one line on pages; FOVEROS-2-V2.md: 0.25 pJ/bit, <2 ns bound). No kept partner port. **No overlap**, and P4 stays an extension that sits under FOveros 2.0 (locked), not a change to it.

## What it changes
- 32 GT/s is single-vendor silicon-proven; multi-vendor interop at 32 GT/s is still a vendor claim. Rule unchanged: **certify partners at 16 GT/s** (proven multi-vendor), offer 32/48 GT/s per partner.
- Reliability rule (Francis, 16 Dec): the partner die sits behind a demountable-free, permanently bonded port; the port itself adds no runtime cost to Eventide tiles and the background recalibration (-40 to 125 °C) matches the r211 DBG1 rule (stamp a sync epoch on every recalibration). Compliant. A.
- No re-rank.
