# Round 250: A4+PW2 third pass (on-package 48 V input stage)

Item: A4+PW2, rank 51, value 0.42, conf 0.8. Second pass: round197/209.

## Overlap with kept decisions (said plainly)
Read-only check of origin/v2-docs (FRANCIS-DECISIONS.md, 04A DECISIONS-LOG, 14A-E REPLACEABLE-EDGE-TILES.md):
- **Kept (Francis, 16 Dec 19:33 PH):** per-island on-package regulators under each 04A/06E island, "fed from a higher-voltage low-current rail", thick backside rails as margin. Based on Intel C2VR (>90 %, 10 A/mm2).
- **Kept (16 Dec 19:46 PH):** regulator phases N+1, service-replaceable regulator edge tiles; regulator input "up to 2.4 V".
- So the **last conversion step is already decided**. A4 no longer proposes any per-tile or per-island conversion. What is still missing in the kept docs (grep found no 48 V or input-stage entry) is **the stage that makes the ≤2.4 V rail from the laptop/dock input**. A4 narrows to exactly that. Its r142/r197 output target of ~1.4 V is superseded: the output is now the kept regulators' ≤2.4 V input.

## Movable assumption
First-stage efficiency. r197 used ~88 % for 48 -> ~1.4 V. With the output now ≤2.4 V and the kept regulators doing the last step, the right comparison is a 48 V -> intermediate-bus stage.

## Fresh source (G)
Intal and Ebong (UNC Charlotte), "GaN Power Devices and Converter Architectures for AI Data Centers" (arXiv 2606.25281, Jun 2026), fetched (first 100k chars): unregulated LLC-DCX at 900 W continuous, **98.4 % (4:1, 48 -> 12 V) and 98.0 % (8:1, 48 -> 6 V)** peak. No ~2 V intermediate-bus figure.

## What it changes
- Proposed A4 shape: 48 V -> 6 V fixed-ratio GaN DCX (~98 % peak, G) -> 6 -> 2.4 V stage (A, ~95 %) -> kept per-island regulators (>90 %, kept). Chain ≈ 0.98 x 0.95 x 0.90 ≈ **84 %**, about the same as r197's central case, but with most loss now in the kept regulators, not in A4.
- r197's "~600 W package conversion heat at 2 kW" stays the right order of magnitude (A); the share A4 owns falls to roughly 140-200 W.
- Reliability rule: N+1 phases and replaceable regulator tiles are kept; A4's input stage is an edge choke point, so it belongs on a replaceable edge tile too (consistent with the kept rule, A).
- **No re-rank**, but scope narrowed: A4 now = "48 V -> ≤2.4 V input stage for the kept regulators". Status stays E (extends kept decisions).
