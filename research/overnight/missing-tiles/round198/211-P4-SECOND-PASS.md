# Round 198: P4 second pass (UCIe partner-chiplet port on the photonic base)

> **Update (round 252):** Third pass: Cadence taped out 32 GT/s UCIe on Samsung SF4X (Feb 2026), building on silicon-proven 32G IP, but multi-vendor 32G interop is still a vendor claim. Certify partners at 16 GT/s. Kept FOveros docs use UCIe-A only as a comparator, so no overlap. No re-rank. See round252/284-P4-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 53, value 0.23, conf 0.7 (raised in r144). Status E.

**Extension framing kept:**
- P4 reuses the approved 14A-E UCIe IP (Klangkerne/PSM to photonic base).
- The partner die's UCIe hop is the short die-to-base electrical link, and data then rides the FOveros 2.0 fabric. That is consistent with the all-photonic tile-to-tile rule.
- On pages, UCIe appears only as a one-line comparator (FOveros DECISIONS P7).

## V1 re-check
Re-grepped Intel/Eventide/** (style and script stripped) for UCIe, chiplet and partner/third-party/custom die (counts printed in this round's run). Zero, consistent with r144: V1 has no open die port. G.

## New evidence
- **UCIe Consortium, "Chiplet Summit 2026: UCIe momentum across a growing ecosystem"** (Mar 5 2026):
  - Intel and Cadence showed **"the industry's first live UCIe-S interoperability demonstration"** on Intel's "Cameron Creek" test chip with **16G UCIe-S PHY IP**. Alphawave Semi also had UCIe demos.
  - UCIe 3.0 (48/64 GT/s) won Chiplet Summit Best in Show for Connectivity & Interoperability.
  - Named members include Arm, Marvell, Cadence, Synopsys, Siemens, Eliyan, Intel and Google.
  - G.

## What it changes
- As of Mar 2026, **live multi-vendor silicon interop is proven at 16 GT/s (UCIe-S), not yet at 48 GT/s.** A partner port that must work with *other companies'* dies should therefore be specified to interoperate at the proven rate first.
- Bandwidth is not a problem at 16 GT/s: UCIe-S x16 at 16 GT/s is **~32 GB/s per direction** (A, arithmetic), against r144's 1-10 GB/s need for sensor-AI or radio partner dies. That is 3-30x headroom.
- This also answers r144's version note. The approved roster's 48G PHY can train down to the interop-proven rate for partners, so NewGen needn't wait for 48G multi-vendor interop to offer the port. A (UCIe rate fallback is standard practice; not re-sourced here).
- **No re-rank.** Interop maturity supports the existing 0.7. Reach (1.5 of 6) and value are unchanged.

## Rule (proposed)
- One UCIe-S x16 partner port per offering package (X9, Xeon, Core Ultra first).
- **Certified at 16 GT/s multi-vendor interop**, with 48/64 GT/s (UCIe 3.0) optional by partner.
- PSM-enforced isolation, and the FOveros 2.0 known-good-stack gate (r144) applies to the partner die.

## Still open
Francis Q (r144): expose the partner port?
