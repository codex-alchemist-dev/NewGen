# Round 144: assumption audit of P4 (UCIe partner-chiplet port on the photonic base)

Research only. Proposed; Francis decides. Not V2.

## What P4 is (r5, re-scoped in r18)
One exposed UCIe port on the FOveros 2.0 photonic base, so a partner die can join the package. Examples are a NewGen member's sensor-AI die or radio die. It reuses the UCIe IP already in the approved 14A-E roster ("UCIe 1.1 at 48G ... Hosted on: Klangkerne and PSM interconnect to the photonic base"; v2-docs nodes/14A-E/tech-roster.md, read-only). Status E.

## V1 check (grep of Intel/Eventide/**, style and script stripped)
- UCIe: 0 hits. "Chiplet": 0. "Partner chiplet" / "custom chiplet": 0. The only "third-party" hit is IPU lens-mount profiles. V1 has no open die port. This is a true gap.
- **Consistent with the photonic rule (Francis D9: all tile-to-tile data on light; copper for control and power only).** The partner die's UCIe link is the short die-to-base electrical hop, the same way the approved roster bridges Klangkerne and the PSM into the photonic base. Once in the base, the data travels on the FOveros 2.0 fabric. P4 adds no copper tile-to-tile data path.

## Real-world status (web-checked this round)
- **UCIe 3.0, 5 Aug 2025:** data rates rise from 32 to 48 and 64 GT/s for UCIe-S (2D) and UCIe-A (2.5D). It adds a manageability framework (chiplet firmware update in the package, open-drain pins that signal events such as power loss) and enhanced runtime recalibration for lower link power (ServeTheHome). (G)
- **Intel Foundry Chiplet Alliance:** "enabling an ecosystem that supports interoperable and secure chiplet implementations", for both commercial and military customers (Intel page, modified Mar 2026; members not listed in the text). (G for existence)
- Note, not a correction: the approved roster's "UCIe 1.1 at 48G" is Cadence's IP wording for 18A. In the consortium's spec numbering, 48 GT/s is a UCIe 3.0 rate. For a **partner** port, the useful target is UCIe 3.0 compliance, because that is what third-party dies will implement. Whether a 1.1-labelled 48G PHY interoperates with 3.0 at 48 GT/s isn't stated in the fetched sources (A). Francis's call whether to name the version.

## Arithmetic (A)
- UCIe-S x16 at 48 GT/s is ~96 GB/s per direction. UCIe-A x64 at 48 GT/s is ~384 GB/s.
- A sensor-AI or radio partner die needs ~1-10 GB/s, so one x16 standard module is enough. The base converts it onto the photonic fabric.

## What changes
- Confidence 0.6 -> 0.7. UCIe 3.0's manageability (firmware update, event pins) answers r18's main worry about servicing a third-party die, and Intel now runs an alliance for secure, interoperable chiplets. Value rises to 0.23, rank 53. The reason comment is on the rank_all.py line.

## Trade-offs, stated up front
1. Third-party dies must pass the decided FOveros 2.0 known-good stack gate (#3). A bad partner die scraps a whole X9 package, so yield risk sits with NewGen.
2. Security: a foreign die on the fabric is an attack surface. The port needs a PSM-enforced isolation boundary (IOMMU-class, keyed by the PSM), and the Alliance's "secure chiplet" scope is the precedent.
3. One port reserves base area and escape on every package that offers it. Proposed for X9, Xeon and Core Ultra first (reach 1.5 of 6).
4. Page framing stays FOveros-first. FOveros DECISIONS P7 allows UCIe as a one-line comparator only.

## Open question for Francis
Q: Should the photonic base expose one UCIe 3.0 partner port (PSM-isolated, known-good-stack gated) so NewGen members' dies can join Eventide packages?

> **Update (round 198):** The first live multi-vendor UCIe-S silicon interop (Intel + Cadence, Cameron Creek, 16G) was shown at Chiplet Summit, Mar 2026. Proposed: certify the partner port at 16 GT/s interop (x16 is ~32 GB/s per direction, 3-30x the need), with 48/64 GT/s optional. No re-rank. See round198/211-P4-SECOND-PASS.md.
