# Eventide V2: new-page pitches (round 4, REJECTED)

> **ALL PROPOSALS REJECTED (Francis, Dec 18 2026, second ruling).** Every unapproved proposal in this folder is REJECTED. Decisions Francis picked himself (marked KEPT or DECIDED) still stand. No new rounds. The verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md).

> **REJECTED pitch (Francis, Dec 18 2026).** Francis rejected all current V2 pitches because many figures assumed Atom SKUs use ZAM. V1 fact: Atom 500 and Atom Ultra 500 have no ZAM and no Kache Kore; they use LPDDR6X. Core i500 has no NPU and no ZAM; it uses DDR6. Every figure below stays for history only until the family audit (FAMILY-AUDIT.md) and the tile threads' corrected figures rebuild it.

Status: **PROPOSED** for Francis. Nothing here is decided. Docs only: no page plans, no section layouts. Page planning is Francis's job. Each pitch gives content: what the page is, why it earns its own page, the V2 technologies it features, the new technologies it introduces with figures, and the sources it draws on.

Scope: pages that V1 Eventide never had. Every V1 technology is listed as V1 and is not pitched as new. Pitches that touch kept V2 decisions say so.

## Method

- Read: V1 Eventide hub, all tile pages, the three GPU pages, the Technology pages (Thread Director, Sonoral, AcoustX), the five CPU pages, the six family pages, and the SKU pages (grep for every term before calling it missing).
- Read on `v2-docs`: FUTURE-V2-PAGES.md, FRANCIS-DECISIONS.md, EVENTIDE-INVENTORY.md, the Elementalist docs (`api-feature-audit.md`, `gaming-extras.md`, `targets.md`, `tile-area.md`, `die-plan.md`), the Display tile V2 doc (`tiles/display/README.md`), the 2D Kanvas V2 summary, the Lunar Eclipse `ppw-ledger.md`, and the 14A-E and 06E node notes.
- Round 2: every external figure was looked up and is linked in its pitch. Every computed figure shows its arithmetic.

## Pitch index

| # | Pitch | Kind | Overlaps a kept decision? |
|---|---|---|---|
| 1 | Xe-sync (Francis's name for the advanced VRR) | New feature page | Uses kept display-tile items (flip metering, hardware XeLL, late warp) and Display V2 D1–D4, D10, D13, D15, D21–D23, D25, D26; 2D Kanvas rounds 12–13 |
| 2 | Refresh on Demand | New feature page for a V1 feature | V1 names it on the Thread Director page; uses Display V2 D1–D16, D19 and 2D Kanvas K1, K7, K8, rounds 12–13 |
| 3 | Intel gaming features, V2 additions | New feature page | Built from kept Elementalist V2 items; V1 XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+ are not re-pitched |
| 4 | Efficiency: phone battery life in a laptop | New story page | Lunar ledger, kept 06E figures |
| 5 | Accelerator tile (QAT, DSA, IAA, DLB) | Tile page for V1 technologies | DSA on every SKU (Francis, PR 396) |
| 6 | Platform sensor hub | New tile | Extends kept Island Sense Mesh |
| 7 | Hardware memory tagging | New ISA feature | Tags share kept ECC; cost item |
| 8 | LLM context engine | New Kache Kore peripheral | Kept IGZO Kache tiers |
| 9 | Vision and XR processing tile | New tile | Feeds kept late warp; one predicted pose for Display D12/D22 and Klangkerne round 6 |
| 10 | Post-quantum security engine | New PSM block | Runs the decided TPM 2.0 v1.85 and CNSA 2.0 (14A-E roster S2, S3) |

## Round 4 changes

1. **D25 is agreed.** 2D Kanvas round 13 (PR 554) accepts Priority Band Insert for damage groups that fit in one band. The flag is dropped.
2. **Keypress at a 1,000 Hz scan is now about 0.14 ms**, with 2DKR speculative echo and Event Scan, or about 0.29 ms through the app. Used in Xe-sync (D25 line, XS10) and Refresh on Demand (R4). Round 12's 0.76 ms is superseded.
3. **Efficiency:** round 13 brings 2DKR retained power to 0.26 mW, office work at 4K to 0.46 mW (13× under a Druid cut per frame) and a page load to 1.06 mJ (26×). The 0.10 Wh day from round 12 is kept and marked an upper bound.
4. **Name option:** "speculative echo" stays as the technique name in these docs. "Instant echo" is listed as a page-facing name option for Francis.
5. **Quick Scan link modes (coordinator review):** XS3 now names the link mode for each resolution (PCIe 6.0/7.0 lane widths, iDP-Pack from D27, iDP-Light from D17, compression ratio) and lists where Quick Scan takes a longer scan (lossless-only 16K on PCIe, narrow Lane Ladder on battery, third-party panel maximum).
6. **Gaming key claims (coordinator ask):** pitch 3 now carries laptop key claims from Druid round 5 (PR 576), set next to Quick Scan: 163 fps XeSS Quality, 399 fps at MFG ×4, 10.7–13.8 ms input-to-photon, MFG input-to-photon 12.0 / 13.3 / 14.6 ms by extrapolation and 19.5 / 22.1 / 24.7 ms by interpolation at ×2 / ×3 / ×4 (Druid §J, PR 588; the old 18.2 ms is superseded), about 60 ms on B390 today.
7. **Efficiency deepened (own pick):** E2 now uses ZAM V2 rounds 2–4 (idle 2.2–45 mW by SKU, replacing the 6.4 W early estimate). E3 now uses Thread Director round 4 (root 0.04–0.3 mW idle, replacing 50–100 mW). New E4 static-screen ledger: the chip side draws about 2.5–46 mW with a still page (static display path ≈ 41 µW after Display round 6–7), so panel watts decide the hours.
8. **Sensor hub and DLB (own pick):** the sensor hub gets a ≤ 0.5 mW always-on budget against MediaTek TINY precedent (under 1 mW, halved in 2015). DLB gets the ISCA 2024 findings (host enqueue cost; AccDirect −10% host CPU power, +14–50% throughput) as the case for placing DLB in HWTD. Intel publishes no absolute DLB rate, so it stays to size.
9. **HEADLINES.md added (coordinator ask):** one sheet with the strongest claim per pitch, its latest merged figure, source PR and what has to come true. Display round 6–7 figures folded in: static display path ≈ 41 µW (tile power-cut) and D40 Quick Scan fences.
10. **Reconciliations (coordinator):** (a) The LLM row and pitch 8 now lead with HNPU rounds 5–7 (PRs 590, 598, 611). The 1,500 tok/s / 2.05× long-context figure is kept as research, with its origin named (overnight run C1, missing-tiles round 18, commit 41a47de). The pitch area now uses HNPU round 7 (0.35–0.6 mm²). (b) The Hot window uses Display's proposed default Hot ×1, ≈ 4.3 mW. The 9.7 mW was Display's first ×4 version. Display's own power-table note still says ≈ 9.7 mW (flagged to coordinator).
11. **NPU round 8 and runtimes (coordinator):** pitch 8 adds the 70B Z4 line with TME-MK on (about 2,100 rated / 3,540 stretch, replacing 2,500 / 4,890) and the LPNPU always-on assistant (about 0.45 mW, under 100 ms, proposed fifth LPNPU role pending Francis), from PR 633. The efficiency pitch and HEADLINES row 4 add the families runtimes from PR 637 (open then, since merged): 109 / 93 / 56 h on 16 in / 70 Wh, up to 183 / 151 / 87 h on 14 in / 99 Wh.
12. **Self-audit (coordinator ask, Dec 17).** Checked all three files for stale figures, V1 quotes, product voice and page plans.
    - Stale figures, now fixed:
      - Klangkerne head turn: 1.3 ms → about 0.36 ms wired (round 8 Stream profile).
      - Keypress: 0.14 ms is per echoed key; the mean by font is 0.15–0.18 ms (2DKR round 14, Inter echoes 74%).
      - Gaming ×4 extrapolation: 14.6 ms is now the conservative figure. 12.4 ms with D19 band-raced rendering, 8.5 ms with XeLL just in time, esports 2.75–3.6 ms (Druid round 8 §M).
      - Every other superseded number appears only in "replaces" context.
    - V1 quotes: every V1-attributed quote was checked against the V1 page text. Three are corrected to V1's exact wording: "No upper refresh cap.", "Frame-locked and preemptive." and "A Day In The Life". The other V1 quotes match. Quotes from precedent and V2 docs are attributed to those sources, not to V1.
    - Product voice: one "target" was changed to "goal". "Speculative" appears only as a technique name (speculative echo, speculative decoding), per the coordinator ruling. There is no "envelope gated", no "Foveros 2.0" spelling, and no TRL, concept or fictional labels.
    - Page plans: none. There are no section layouts, acts or page structure. "Layout" appears only as the 96-bit data layout (C7).
13. **Runtimes round 4f (families thread, PR 656):** row 4 and the efficiency pitch now show 109 / 105 / 63 h (16 in, 70 Wh) and 183 / 172 / 98 h (14 in, 99 Wh), with chip power 73 / 162 / 199 mW and 1.7–4.8× a flagship phone. The MFX M2 option (Francis, V1 change) takes video to 114 h and 189 h. PR 637 has merged, so that condition is dropped.
14. **NPU round 11 (coordinator):** row 8 and pitch 8 now lead with 8B at about 1,000–1,150 tok/s at W4A8 on the HNPU alone (PR 676). Floor 665–745, stretch W4A8 2:4 at about 1,400–1,700, moonshot INT2 2:4 at about 2,000. The 70B In-Stack Decode stretch is about 11,400 tok/s (ZAM round 11). The rated line stays at 2,100.
15. **Call runtime round 4g (families thread, PR 681):** the call path falls to 19.8 mW (Media round 8, PR 673) and the camera sensor is sourced (OV02C, 82.2 mW). Call runtime is now 86 h on 16 in / 70 Wh and 139 h on 14 in / 99 Wh, at 146 mW chip. The phone range is now 2.3–4.8×. Added a condition: the ROI encode and the 0.25 V call path hold (Media C1–C4).
16. **PRs 676 and 681 merged:** the "PR merges" conditions are dropped from rows 4 and 8 and from the pitches.
17. **"What has to come true" updated:** the D25 item is replaced by the OS text-input registration that speculative echo needs, and a single-band update within 10–50 µs.
18. **Hub round 4h (coordinator, PR 704):** row 4 and the efficiency pitch now show 112 / 109 / 88 h (16 in, 70 Wh) and 190 / 178 / 142 h (14 in, 99 Wh), chip power 57 / 143 / 131 mW, and 2.3–5.0× a flagship phone. E4 drops the 2.5–46 mW static-page sum for the families thread's single deep-idle figure, 4.6–13.7 mW at 40 °C. The MFX M2 hours are marked not yet re-run. Row 4's conditions now lead with the panel figures, the 90% conversion path and the board lines.
19. **Hub rounds 4i–4j (coordinator, PR 714):** row 4 and the efficiency pitch now show 111 / 106 / 87 h (16 in, 70 Wh) and 191 / 174 / 143 h (14 in, 99 Wh), with the panel lines tied to Display round 10's own rows and a brightness range (178 / 112 / 71 h at 100 / 200 / 350 nits). Deep idle with ZAM M1 (Francis): 4.6–13.0 mW at 40 °C, 4.7–13.8 mW at 85 °C. Rows 4, 6 and 8 are flagged: their media or NPU figures are pending the new per-tile reports, because Francis rejected the combined media and NPU reports.
20. **REJECTED (Francis, Dec 18):** all pitches are rejected because many figures assumed Atom SKUs use ZAM. The family audit is in [FAMILY-AUDIT.md](FAMILY-AUDIT.md): V1 family facts, V1 page conflicts, findings per pitch, and the rebuild order.
21. **HEADLINES.md is a figure sheet:** its column now reads "What the figures show". It sets no headline or tagline and assumes no V1 wording carries over; it keeps corrected figures and new technology only.
22. **All proposals rejected; V1 audit (Francis, Dec 18):** every unapproved proposal is marked REJECTED. [V1-AUDIT.md](V1-AUDIT.md) quotes every V1 fact the pitches touch (hub, cores, GPUs, tiles, Thread Director, families, 107 SKU pages, Sony XCD-LED), lists 29 misses or contradictions, and lists the V1 technologies each pitch must carry, naming the replacement where V2 supersedes one.

## Round 3 changes

1. **Where the 512 MB GPU L3 is decided.** Elementalist `targets.md`, section "Feed-gap fixes (all kept by Francis, Dec 15 2026)": "512 MB stacked SRAM L3 per GPU tile". The Elementalist `README.md` records that every ruling in those notes counts as Kept (Francis, Dec 16 02:31 PH) and that Elementalist is locked (Dec 17 02:27 PH). `tile-area.md` carries it in the canon E1080 stack B6c as the 06E L3 die. The decision covers the E1080-class die (GX1). The L3 sizes of the smaller dies in `die-plan.md` are in a column headed "L3 (proposal)", so the pitch marks those as proposed.
2. **Cross-links to the merged tile rounds:**
   - Display D11–D27: wake ≈ 40 µs Hot / ≈ 115 µs Deep (0.15 ms stays the ceiling), 1,000 s In-Pixel Hold, Hot-Standby TCON, Event Scan, Lane Ladder, Zone Hints, power table, Genlock and Stereo Pair, Output Budget Arbiter, Priority Band Insert (≈ 0.25 ms keypress), atomic band commit.
   - 2D Kanvas round 12: desktop day 0.10 Wh at 4K and 1.12 Wh at 16K, replacing the 0.68 Wh used in round 2 (that figure predates the rule that Druid never stays awake). The keystroke waterfall is 0.76 ms mean.
   - Klangkerne round 6: pose-to-ear 1.3 ms wired with prediction to ear time. Linked from gaming, the sensor hub and the Vision/XR tile.
3. **XS8 (locked outputs) is no longer a new item.** The lock is Display D21/D22. Xe-sync keeps only the shared VRR cadence on top of it.
4. **Vision/XR items renamed P1–P4** (the old "V1"/"V2" labels clashed with the V1/V2 status words). P3 (one predicted pose for picture and sound) and P4 (camera pose for speakers) are new.
5. **"What has to come true"** added to all ten pitches.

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
3. Xe-sync XS1 and Refresh on Demand both rest on Display V2 D2/D13 (In-Pixel Hold) and D14 (Hot-Standby TCON), which need the panel maker. Without them, third-party panels fall back to about one frame of wake.
4. P3 in the Vision/XR pitch asks Klangkerne to take its pose from the new tile. The coordinator is asking the Klangkerne thread.
5. C9 (stereo 8K at 1200 Hz) is with Francis. The gaming and Vision/XR pitches quote no VR link bandwidth as settled until he rules.

Pitch documents: [PITCHES.md](PITCHES.md). Figure sheet, one row per pitch (no headlines or taglines): [HEADLINES.md](HEADLINES.md).
