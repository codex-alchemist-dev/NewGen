# Round 215: G1 third pass (dual-frequency GNSS on the Killer S1)

Rank 11. Research only, proposed; Francis decides.

## The assumption that could move
r160 proposed an L6 (Galileo E6 / QZSS) option for G1, at +0.5-1 mm² of RF front end (A), justified by "free decimetre-to-centimetre correction data" received over the E6 signal.

## New evidence
- European GNSS Service Centre, "What is Galileo HAS?": HAS gives "free of charge access, through the Galileo signal (E6-B) and by terrestrial means (Internet)" to PPP corrections (orbits, clocks, biases) for Galileo E1/E5a/E5b/E6 and GPS L1/L2C. Initial Service declared 24 Jan 2023 with "reduced coverage and performance"; Phase 2 (Full Operational Capability, Service Level 2) has no date on the page.

## What changes
- The corrections also come over the Internet. So a connected phone or laptop gets HAS-class precision with only L1+L5 RF plus a data link; the E6 RF band only adds value **offline** (no data), or for the E6 ranging signal itself as a third frequency.
- That narrows the L6 option: worth it on SKUs that may be offline (Atom/phone in the field, Ford-lineage vehicle use, NTN-only areas via tile-tech W2), not across every SKU. The +0.5-1 mm² stays A.

## Verdict
- G1 itself unchanged: confidence 0.9, rank 11. The L6 option is re-scoped to offline-capable SKUs; the default route is L1+L5 RF + HAS-over-Internet.
