# Eventide V2: new-page pitches (round 2)

Status: **PROPOSED** for Francis. Nothing here is decided. Docs only: no page plans, no section layouts. Page planning is Francis's job. Each pitch gives content: what the page is, why it earns its own page, the V2 technologies it features, the new technologies it introduces with figures, and the sources it draws on.

Scope: pages that V1 Eventide never had. Every V1 technology is listed as V1 and is not pitched as new. Pitches that touch kept V2 decisions say so.

## Method

- Read: V1 Eventide hub, all tile pages, the three GPU pages, the Technology pages (Thread Director, Sonoral, AcoustX), the five CPU pages, the six family pages, and the SKU pages (grep for every term before calling it missing).
- Read on `v2-docs`: FUTURE-V2-PAGES.md, FRANCIS-DECISIONS.md, EVENTIDE-INVENTORY.md, the Elementalist docs (`api-feature-audit.md`, `gaming-extras.md`, `targets.md`, `tile-area.md`, `die-plan.md`), the Display tile V2 doc (`tiles/display/README.md`), the 2D Kanvas V2 summary, the Lunar Eclipse `ppw-ledger.md`, and the 14A-E and 06E node notes.
- Round 2: every external figure was looked up and is linked in its pitch. Every computed figure shows its arithmetic.

## Pitch index (round 2 order)

| # | Pitch | Kind | Overlaps a kept decision? |
|---|---|---|---|
| 1 | Xe-sync (Francis's name for the advanced VRR) | New feature page | Uses kept display-tile items (flip metering, hardware XeLL, late warp) and Display V2 D1–D4, D10 |
| 2 | Refresh on Demand | New feature page for a V1 feature | V1 names it on the Thread Director page; uses Display V2 D1–D12 and 2D Kanvas K1, K7, K8 |
| 3 | Intel gaming features, V2 additions | New feature page | Built from kept Elementalist V2 items; V1 XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+ are not re-pitched |
| 4 | Efficiency: phone battery life in a laptop | New story page | Lunar ledger, kept 06E figures |
| 5 | Accelerator tile (QAT, DSA, IAA, DLB) | Tile page for V1 technologies | DSA on every SKU (Francis, PR 396) |
| 6 | Platform sensor hub | New tile | Extends kept Island Sense Mesh |
| 7 | Hardware memory tagging | New ISA feature | Tags share kept ECC; cost item |
| 8 | LLM context engine | New Kache Kore peripheral | Kept IGZO Kache tiers |
| 9 | Vision and XR processing tile | New tile | Feeds kept late warp |
| 10 | Post-quantum security engine | New PSM block | Runs the decided TPM 2.0 v1.85 and CNSA 2.0 (14A-E roster S2, S3) |

## Round 2 changes

1. **512 MB GPU cache: corrected my round 1 error, not the Elementalist doc.** There is no conflict with V1. V1 Elementalist's hierarchy is L2 12 MB per tile, L3 24 MB per tile, and Kache Kore 4 GB as the L4. The kept V2 decision replaces the 24 MB tile L3 with a 512 MB stacked L3 per tile (`targets.md`, `tile-area.md`, `die-plan.md`, `v1-reconcile.md`). Kache Kore's 4 GB stays as the L4 behind it. Round 1 wrongly called these one cache. `gaming-extras.md` is correct and was not changed.
2. **Xe-sync and Refresh on Demand rewritten in depth** (XS1–XS10, R1–R5), with linked precedent and computed figures.
3. **Every other pitch deepened** with sourced figures.
4. **Corrections of round 1 facts:**
   - V1's PSM key vault holds **AES-256** master keys, not P-256 ECC keys. "Government deployable" is on the V1 PSM page, not a Xeon 500 claim.
   - ML-DSA-87 against ECDSA P-256: signatures are **72×** larger; the round 1 "40×" is the public-key ratio.
   - PQC engine area: Adams Bridge (Caliptra) is about 0.046 mm² at 5 nm, so the round 1 range of 0.3 to 0.8 mm² was high.
   - CNSA 2.0 dates are now from the NSA FAQ (primary text), as the 14A-E roster S3 required.
   - Sensor hub: Intel already had one (ISH, since Cherry Trail), so the pitch is a return of Intel lineage.
5. **Refresh on Demand is a V1 feature.** The pitch is a page for it, not a claim that it is new.

## Flags for the coordinator

1. The Display tile V2 doc (`tiles/display/README.md` §1) says "Refresh-on-demand is not in V1". V1 has it on the Thread Director page ("The display pipeline drops below the industry's 1Hz floor — to zero"). Not edited here; the Display thread owns that file.
2. Memory tagging and the PQC engine are cost items under the zero-cost security rule. They are Francis's call.
3. Xe-sync XS1 and Refresh on Demand both rest on Display V2 D2 (panel hold storage), which needs Sony/ASUS panel-side confirmation.

Pitch documents: [PITCHES.md](PITCHES.md)
