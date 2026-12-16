# Overnight research: tiles Eventide may be missing (NOT V2)

Written Dec 15-16 2026 by the "Find tiles Eventide may be missing" research thread. Product research only: no page plans, nothing in docs/v2 touched. Nothing here is decided.

Read in this order:
1. `04-RANKED-SHORTLIST.md` — the answer: 26 ranked candidates, what is withdrawn, cross-cutting observations.
2. `00-V1-BASELINE.md` — what V1 already has (hub, tiles, tech pages AND all 107 SKU pages).
3. `01-CATEGORY-A-INTEL-LINEAGE.md`, `02-CATEGORY-B-COMPETITORS.md`, `03-CATEGORY-C-FUTURE-TECH.md` — every candidate with what it does, precedent, why, fit (node, size, tiles touched), overlap.
4. `05-SCALING-AS-CORES.md` — each candidate as a replicable "core" per family (Francis's scalability-through-cores principle).
5. `06-INVENTIVE-PUSHES.md` — nine NewGen-original ideas combining candidates with V1 (speculative, each with what must come true).
6. `07-PLATFORM-GLUE.md` — extra category D: integrated embedded controller, charger/fuel gauge, trace hub.
7. `deep/` — numeric deep dives: A4 power delivery, C1 context engine (+ C5 PIM), A1/B1/C2 notes, Atom phone gap vs Snapdragon 8 Elite Gen 5, A7 XR vision unit, C3 photonic external I/O. Scripts (*.py) and outputs (*.out) alongside.

Top 5: on-package power delivery; hardware memory tagging (x86 ChkTag); LLM context engine on the IGZO gain-cell Kache tiers; post-quantum crypto engine; Atom sensor hub.

## Round 2 (Dec 15-16)
- 08-ALL-26-CARDS.md: sizing, node, power, links and latency for all 26 (fit/candidates.py, fit/cards.py)
- fit/FIT-STUDY.md: B6c slack, placements, host growth, 17 HotSpot runs (fit/fit_study.py, fit/fit_hosts.py, fit/out/)
- 09-PER-FAMILY-FIT.md: which candidates belong in which family, from the 107 SKU pages
- loops/10-SPECULATION-LOOPS.md: two first-principles loops on each of the 9 pushes (loops/pushes_model.py)

## Round 3 (Dec 16)
- MORNING-BRIEF.md: one-page summary, every item proposed (READ FIRST)
- round3/11-HORIZON-SCAN.md: 2028-2032 horizon blocks checked against V1/V2
- round3/12-LOOP2-TOP5.md: value per mm² ranking + second loop on the top 5
- SOURCES-VERIFICATION.md: live check of every cited patent/paper (verified / partly / unverified)

## Round 4 (Dec 16)
- round4/13-H-ITEMS-POWER-AREA-LADDER.md: power, area and family-ladder scaling for H1-H5 (round4/h_items_model.py)

## Round 5 (Dec 16)
- round5/14-COMPETITOR-TILES-AND-IO.md: Secure Enclave, XDNA, sensing hub, NVLink-C2C, and CXL/UCIe/USB4v2 checked against V1

## Round 6 (Dec 16)
- round6/15-XEON-DC-AND-RAS.md: C3/C8/A1/C4 vs Xeon 6980P, Diamond Rapids, EPYC Venice; RAS pass vs V1

## Round 7 (Dec 16)
- MORNING-BRIEF.md trimmed to one page; full detail in MORNING-BRIEF-APPENDIX.md
- round7/16-ATOM-PHONE-LENS.md: standby, verified boot, throttling, brownout, RAS for Atom / Atom Ultra

## Round 8 (Dec 16)
- Standby correction across rounds 3-7 ("Doze" withdrawn; V1 Connected Standby + GNA sensor streams credited)
- round8/17-PHONE-FLAGSHIP-CAMERA-DISPLAY-AUDIO.md + phone_flagship_model.py/.out

## Round 9 (Dec 16)
- round8 V1 re-check (DSP2 withdrawn)
- round9/18-WIRELESS-VS-KILLER-S1.md + wireless_model.py/.out

## Round 10 (Dec 16)
- round10/19-STORAGE-AND-MEMORY-ADJACENT.md + storage_model.py/.out

## Round 11 (Dec 16)
- ST1 re-scoped to the storage-DMA side; brief trimmed to one page (previous brief kept in the appendix)
- round11/20-POWER-BATTERY-CHARGING.md + power_model.py/.out

## Round 12 (Dec 16)
- Elementalist SKU count corrected (10, not 6)
- round12/21-THERMAL-MECHANICAL-SENSING.md + thermal_model.py/.out

## Round 13 + ranking (Dec 16)
- round13/22-TEST-DEBUG-MANUFACTURING.md + dft_model.py/.out
- ranking/23-CONSOLIDATED-RANKING.md + rank_all.py/.out (duplicates merged)

## Round 14 (Dec 16)
- round14/24-CROSS-NEWGEN-BORROW.md + borrow_model.py/.out (XB1-XB7, cross-NewGen borrow pass)

## Round 15 (Dec 16)
- round15/25-PACKAGE-FIT.md + atom_fit.py/.out + core_fit.py/.out (Atom 12x10, Core i500 + Core Ultra 35x30 package fit)

## Round 16 (Dec 16)
- round16/26-XEON-PACKAGE-FIT.md + xeon_fit.py/.out (X7 on V1 58.5x51, X9 on locked B6c read-only, Xeon-only adds A1/C3/C4/C8/A8)
- round16/sensitivity.py/.out (±30 % area sweep)

## Round 17 (Dec 16)
- round17/27-TILES-OF-2032.md (OX1-OX5 speculative tiles, G/S labelled)
- round17/ox_model.py/.out (OX4 seed supply vs demand, OX3 gas-array power)

## V2 cross-check (Dec 16)
- ranking/24-V2-CROSSCHECK.md: every proposal marked N / E / D against kept v2-docs decisions (read-only); rank_all.py re-run with the status column
- `round18/`: C1 re-run against the kept XMX5 paged-KV engine (`c1_rerun.py`) and speculation loop 2 on the 10 lowest-confidence new items (`28-SPECULATION-LOOP-2.md`, `loop2_model.py`): 3 withdrawn, 7 upgraded or re-scoped.
- `round19/`: Atom Ultra 9 599HF day-in-the-life energy budget (`day_model.py`, `30-ATOM-ULTRA-DAY-IN-THE-LIFE.md`); brief consistency log in `round18/29-BRIEF-CONSISTENCY.md`.
- `round20/`: Core Ultra 9 594H laptop day budget (`laptop_day_model.py`, `31-CORE-ULTRA-LAPTOP-DAY.md`).
- `round21/`: X9 599HKX laptop day on battery (`x9_day_model.py`, `32-X9-LAPTOP-DAY.md`).
- `round22/`: X7 579HKX docked workstation day (`x7_dock_model.py`, `33-X7-DOCKED-WORKSTATION-DAY.md`) and the four-product summary (`34-DAY-BUDGETS-SUMMARY.md`).
- `round23/`: X7 at 1,100 W first thermal estimate (`x7_thermal_budget.py`, `35-X7-1100W-THERMAL-ESTIMATE.md`); budget arithmetic from B6c 2 kW HotSpot + VC-fin dock preset, floorplan files untouched.
- `round24/`: display energy from the SoC side (D1-D4), `display_model.py/.out`, `36-DISPLAY-ENERGY-SOC.md`.
- `round25/`: panel-watt sensitivity of the day budgets, `panel_sensitivity.py/.out`, `37-PANEL-WATT-SENSITIVITY.md`.
- `round26/`: radio energy from the SoC side (R1-R3), `radio_model.py/.out`, `38-RADIO-ENERGY-SOC.md`.
- `round27/`: energy-lever map per product, `lever_map.py/.out`, `39-ENERGY-LEVER-MAP.md`.
- `round28/`: phone gaming energy context for question 14 (no Druid proposals), `gaming_context.py/.out`, `40-PHONE-GAMING-CONTEXT.md`.
- `round31/`: speculation loop 3 on the top 5 (C2 and C6-NTN merged into tile-tech items), `loop3_top5.py/.out`, `41-SPECULATION-LOOP-3-TOP5.md`.
- `round32/`: speculation loop on ranks 6-10, `loop_ranks6_10.py/.out`, `42-SPECULATION-LOOP-RANKS-6-10.md`.
- `round33/`: speculation loop on ranks 11-15 (B1/P1 ECC-bit conflict), `loop_ranks11_15.py/.out`, `43-SPECULATION-LOOP-RANKS-11-15.md`.
- `round34/`: speculation loop on ranks 16-20 (C10 and genlock merged into tile-tech), `loop_ranks16_20.py/.out`, `44-SPECULATION-LOOP-RANKS-16-20.md`.
- `round35/`: full dedupe against tile-tech (9 merges, 2 competing routes), `45-TILE-TECH-DEDUPE.md`.
- `round36/`: dedupe against v1-hub-tiles and v1-cpu-gpu-sku (4 N->E re-labels), `46-V1-ANALYSIS-DEDUPE.md`.
- `round37/`: all 21 open questions for Francis with defaults, `47-QUESTIONS-FOR-FRANCIS.md`.
- `round38/`: speculation loop on ranks 21-26, `loop_ranks21_26.py/.out`, `48-SPECULATION-LOOP-RANKS-21-26.md`.
- `round39/`: speculation loop on ranks 27-35 (XB4 link dependency, merged-status cleanup), `loop_ranks27_35.py/.out`, `49-SPECULATION-LOOP-RANKS-27-35.md`.
- `round40/`: speculation loop on ranks 36-45 + ECC reconciliation (chipkill + tags feasible), `ecc_budget.py/.out`, `50-SPECULATION-LOOP-RANKS-36-45.md`.
- `round41/`: speculation loop on ranks 46-59 (C4 merged into tile-tech IO3; CAM5, A8 N->E; every item now looped), `loop_ranks46_59.py/.out`, `51-SPECULATION-LOOP-RANKS-46-59.md`.
- `round42/`: dependency graph (A2 and question 17 unblock most), `dependency_graph.py/.out`, `52-DEPENDENCY-GRAPH.md`.
- `round43/`: A2 load with all four dependents (fits; ~0.05 mW standby), `a2_load.py/.out`, `53-A2-LOAD-ALL-DEPENDENTS.md`.
- `round44/`: MF4 MRAM store sizing (256 KB, sign at export, storm coalescing), `mf4_store.py/.out`, `54-MF4-MRAM-STORE.md`.
- `round45/`: combined cost of the suggested morning set, `morning_set.py/.out`, `55-MORNING-SET-COST.md`.
- `round46/`: audit against the standing rules (fixes: PW1 70 Wh, C5 chilled-dock wording), `56-RULES-AUDIT.md`.
- `round47/` (no folder): brief re-read; question 22 added to `round37/47-QUESTIONS-FOR-FRANCIS.md`.
- round 48 (no folder): sources pass for rounds 41-47, appended to `SOURCES-VERIFICATION.md`.
- `round49/`: per-family fit refresh for the 53 live items, `family_fit.py/.out`, `57-PER-FAMILY-FIT-REFRESH.md`.
- `round51/`: my items with tile-tech pairs (C1+K2/K6, D1+Jank Ledger/E3, A9+I3), `pairs.py/.out`, `58-TILE-TECH-PAIRS.md`. (Round 50 = brief "Start here" line, no folder.)
- `round52/`: D1 render-side saving in Wh, `d1_render.py/.out`, `59-D1-RENDER-SIDE.md`.
- `round53/`: G1 + tile-tech W2 NTN interface and phone-day cost, `ntn_day.py/.out`, `60-G1-W2-NTN.md`.
- `round54/`: PW5+PH5 ownership and phone headroom (V8 wording fix in round 7), `brownout.py/.out`, `61-FUEL-GAUGE-BROWNOUT.md`.
- `round55/`: battery-profile sweep against V1 (wording fixes only), `62-BATTERY-PROFILE-SWEEP.md`.
- round 56 (no folder): top-item precedents re-verified, appended to `SOURCES-VERIFICATION.md`.
- `round57/`: uncovered categories (AEC folded into AUD1; hardware PTP into A8), `uncovered.py/.out`, `63-UNCOVERED-CATEGORIES.md`.
- `round58/`: AEC in the day budgets (≤0.14 % of any day), `aec_day.py/.out`, `64-AEC-IN-DAY-BUDGETS.md`.
- `HANDOFF.md`: ≤400-word note for the coordinator's wake-up summary (round 59).
- `round60/`: "Start here" set as one package (wake conflicts + 3 rules), `package_loop.py/.out`, `65-START-HERE-PACKAGE-LOOP.md`.
- `round61/`: "Start here" set on the 2 kW dock case (2 scheduling rules, DBG1 allocation rule, B1-tags-in-Kache open point), `dock_package.py/.out`, `66-DOCK-CASE-PACKAGE-LOOP.md`.
- `round62/`: B1 tags inside Kache ECC (TEC-QED repack on SRAM tier, +2.8 % on IGZO tiers, strip-at-fill rejected), `kache_tags.py/.out`, `67-B1-TAGS-IN-KACHE.md`.
- `round63/`: IGZO retention-error model (TEC-QED safe on all Kache tiers with interleave + row sparing; drops round 62 fallback), `igzo_retention.py/.out` (first pass, 2 GB: superseded), `igzo_retention_v2.py/.out` (12 GB, tail-sized tREF), `68-IGZO-RETENTION-ECC.md`.
- `round64/`: brief + HANDOFF refresh for r61-63, dependency re-check (TH2 now parents MF4 + A4 ramp gate), `69-DEPENDENCY-RECHECK-R61-63.md`.
- `round65/`: TH2 ramp gate fits the 1 s canon (live transient estimator), `ramp_gate.py/.out`, `70-TH2-RAMP-GATE-TIMING.md`.
- `round66/`: tilted-dock partial contact (1 centre pair misses a 50 % gap = 108.9 °C; 5 pairs catch it), `tilt.py/.out`, `71-TILTED-DOCK-PARTIAL-CONTACT.md`.
- `round67/`: mid-pad debris (5 pairs suffice), sources pass r61-66, RTD noise re-run (estimator window 20 -> 50 ms), `debris.py/.out`, `ramp_gate_noise010*.py/.out`, `72-MIDPAD-DEBRIS-AND-SOURCES.md`.
- `round68/`: rules audit r61-67 (clean; update notes only), `73-RULES-AUDIT-R61-67.md`.
- `round69/`: DBG1 trace depth (selective + Jank Ledger trigger; ZAM spill; Atom LPDDR6X carve-out), `trace_depth.py/.out`, `74-DBG1-TRACE-DEPTH.md`.
- `round70/`: X7 dock case (per-SKU TH2 abort lines; X7 ZAM-bandwidth and IGZO-size flags), `x7_dock.py/.out`, `75-X7-DOCK-CASE.md`.
- `round71/`: U9-594H laptop case (TH2 dock gate N/A; IGZO refresh up to 2.1 % of Efficiency), `u9_594h.py/.out`, `76-U9-594H-LAPTOP-CASE.md`.
- `round72/`: P9-599HF phone case (B1 on LPDDR6X metadata unverified -> Q17 sub-point), `p9_599hf.py/.out`, `77-P9-599HF-PHONE-CASE.md`.
- `round73/`: B1 tag cache for Atom carve-out (16 KB, ~0.8 % of phone day; metadata route free), `tag_cache.py/.out`, `78-B1-TAG-CACHE-ATOM.md`.
- `round74/`: HANDOFF/brief refresh r65-73 + family consistency (no dot changed), `79-REFRESH-AND-FAMILY-CONSISTENCY.md`.
- `round75/`: Core 500 + Core i500 cases (B1 on DDR6 open like LPDDR6; i500 IGZO up to 2.9 % of Efficiency), `core500_i500.py/.out`, `80-CORE500-I500-CASES.md`.
- `round76/`: Xeon case (TDX MAC vs chipkill+tags -> MAC table; 376 cores correction), `xeon_case.py/.out`, `81-XEON-CASE.md`.
- `round77/`: Q17 rewritten as one question with sub-choices 17a-f, `82-Q17-CONSOLIDATED.md`.
- `round78/`: re-rank with late findings (TH2/B1 tie; DBG1 to #7; top 5 unchanged), `83-RERANK-LATE-FINDINGS.md`.
- `round79/`: sources pass (LPDDR6 BW ok; UPI per-link unpublished, verdict holds) + HANDOFF trim, `84-SOURCES-AND-HANDOFF-TRIM.md`.
- `round80/`: fresh gap scan of 12 more categories (all covered; no new rows), `gap_scan.sh/.out`, `85-FRESH-GAP-SCAN.md`.
- `round81/`: V2 cross-check re-run (no merges since; paths verified; no status changes), `86-V2-CROSSCHECK-RECHECK.md`.

## Round 82: cross-folder conflict check
round82/87-CROSS-FOLDER-CHECK.md. One real gap: IGZO refresh energy basis (mine 0.01-0.1 vs tile-tech R18-3 0.1-0.3 pJ/bit). At 0.3, U9 refresh up to 6.2 % and i500 up to 8.6 % of Efficiency; strengthens 17c/17d. LPDDR6X 5.2-6 pJ/bit -> Atom tag-cache 0.83-0.96 %/day. K4, R2-IPU-1, R25, merges consistent.

## Round 83: refresh range carried through
round83/88-REFRESH-RANGE-CARRIED.md. HANDOFF, brief (849 words) and Q17c/17d now use 0.01-0.3 pJ/bit at 0.2 s (12 GB 5-155 mW; 594H up to 6.2 %, i500 8.6 %). Ranking unchanged (no item's score depends on refresh energy).

## Round 84: stale-figure sweep
round84/89-STALE-FIGURE-SWEEP.md. Notes added to rounds 61, 69, 70, 74 and loops/10 (loop 2 refresh 0.1-1 mW -> 5-155 mW at the 0.2 s default). No ranking change.

## Round 85: Q17 summary lead
round85/90-Q17-SUMMARY.md. Q17 has a 3-sentence plain lead; sub-choices unchanged. HANDOFF 702 words, brief 849.

## Round 86: IGZO refresh energy + refresh-vs-scrub
round86/91-IGZO-REFRESH-ENERGY.md. In-array 2T0C refresh 0.02-0.2 pJ/bit (0.05 central, A). Catch: round 63's tREF assumed correction on every refresh; plain in-array refresh keeps flips. Proposed: in-array ~0.13 s + correcting scrub ~3 s (default bin): 12 GB ≈ 50 mW (21-184), ~2 % of 594H Efficiency. Q17c/d, HANDOFF, brief updated.

## Round 87: scrub side effects
round87/92-SCRUB-SIDE-EFFECTS.md. Scrub 4.5 GB/s for 12 GB (≤0.11 % of Kache BW, idle-slot scheduled). Autonomous power-gated scrubber: 0.12 mW per live GB-ish, wakes nothing else. V1 L4 sizes: C9/U9/i500 0.7-0.9 % of Efficiency central.

## Round 88: temperature-compensated refresh
round88/93-TEMP-COMPENSATED-REFRESH.md. Round 86 default = ~60 °C Kache with 1,000 s RT cells. Idle (≤45 °C) 12 GB ≈ 13 mW (~0.5 % of 594H Efficiency); 85-95 °C 0.2-0.3 W central. Cell requirement ≥~1,000 s at 25 °C, Ea ≤~0.55 eV (100 s cells: 2-12 W hot). Temperature-binned table proposed; Q17c, HANDOFF, brief updated.

## Round 89: trim + Q17 check
round89/94-TRIM-AND-Q17-CHECK.md. Q17 lead, 17c, 17d and the recommendation column now match rounds 86-88 (idle ~0.5 %, ~1.1 mW per live GB). HANDOFF 695, brief 848 words.

## Round 90: hot refresh vs C1
round90/95-HOT-REFRESH-VS-C1.md. With spec cells, refresh+scrub costs C1 ≤3 % unhidden (2.05× → ≥1.99×), ~0 with the proposed hiding rule (refresh KV subarrays right after their per-token read; reads double as refresh). Weak 100 s cells would cut C1 to 1.43× or worse at 95 °C: a second reason for r88's cell requirement.

## Round 91: rules audit r82-90
round91/96-RULES-AUDIT-R82-90.md. Clean on all rules; one update note on round 87 (60 °C label). No writes outside this folder.

## Round 92: LPDDR6/DDR6 metadata recheck
round92/97-LPDDR6-DDR6-METADATA-RECHECK.md. JEDEC: LPDDR6 = 256 data + 16 metadata + 16 DBI/link-ECC per 288. Atom B1 tags fit 8 of the 16 metadata bits on standard parts; carve-out becomes fallback (~0 % phone-day). DDR6 still not public. Proposed B1 conf 0.85 -> 0.875 at next re-rank.

## Round 93: B1 re-rank
round93/98-RERANK-B1.md. B1 conf 0.85 -> 0.875 (LPDDR6 metadata public); B1 4.38 leads alone, TH2 4.25 second; top 5 unchanged. HANDOFF trimmed.

## Round 94: TDX integrity recheck
round94/99-TDX-INTEGRITY-RECHECK.md. Intel doc: MAC 28/29b in ECC bits (reduced ECC, no sequestered memory); owner bit in ECC metadata or a table. US 12,066,888 = XOR-pattern TD bit, no correction loss. Q17f grounded + Intel's own option added; default unchanged. Proposed B1 conf 0.875 -> 0.9.

## Round 95: B1 conf 0.9
round95/100-RERANK-B1-0.9.md. B1 4.50, TH2 4.25; order and top 5 unchanged. Only DDR6 (i500) still open.

## Round 96: TH2 assumption audit
round96/101-TH2-ASSUMPTION-AUDIT.md. Dock gate grounded. Undocked ping needs a sub-0.1 K raw sensor readout (Intel DTS exposes 1 °C; remote-diode parts reach 0.03-0.125 °C). Phone ping ~1-2 W, not 20 W. Confidence stays 0.85.

## Round 97: MF4 audit + TH2 line
round97/102-MF4-ASSUMPTION-AUDIT.md. MF4 area/retention/endurance grounded on Intel 22FFL eMRAM (10.6 Mb/mm², 10 yr at 105-200 °C, 10^6 writes vs ~3,650 at daily wrap). Open: host node (Q22). New flag: dock magnets vs STT-MRAM. Confidence 0.9 kept. HANDOFF gains the r96 TH2 readout line (714 words).

## Round 98: AUD1 audit
round98/103-AUD1-ASSUMPTION-AUDIT.md. Reference tap grounded (Windows requires a loopback stream for AEC). New requirement: decorrelation for correlated speaker feeds (non-uniqueness). AEC cost restated consistently: phone 0.03-1.6, 594H 0.08-4.2, X9 0.12-6.3 mW. Confidence 0.9 kept.

## Round 99: fold r96-98
round99/104-FOLD-R96-98.md. HANDOFF 710 (audits line; fixes list compressed), brief 852. README/appendix complete for 82-98.

## Round 100: A3+MF1 audit
round100/105-A3-MF1-ASSUMPTION-AUDIT.md. 200 ms scan hold grounded (kernel IFS doc); cadence Ripple-class (Meta: 70 % SDC coverage in ~15 days; rotate seeds). Agents: proteanTecs 9-14 % power via margin AVS (upside, not re-ranked). Confidence 0.9 kept.

## Round 101: G1 audit
round101/106-G1-ASSUMPTION-AUDIT.md. GNSS L1+L5 is 6 mW on BCM4778 (7 nm), not ~15 mW; batched ~0.6 mW. UWB peaks 55-236 mW, so on demand only. Area still an estimate. Confidence 0.9 kept.

## Round 102: A2 audit
round102/107-A2-ASSUMPTION-AUDIT.md. Discrete hub (BHI260AB) fuses IMU at ~1.8 mW, 8 µA standby: quote A2 as ~0.05-0.5 mW batching, ≤~2 mW continuous fusion; still 5-10× below LPE wakes. No duplicate with tile-tech R5-3/R15-1/R18-1. Confidence 0.9 kept.

## Round 103: C7 audit
round103/108-C7-ASSUMPTION-AUDIT.md. Endurance check: retention-grade MRAM (10^6) = ~274 cuts/day over 10 y. Rule: NV save on deep power-cuts only (≤~100/day), shallow gating keeps retention latches. Q22 recommendation updated: HZO if one NVM serves MF4 + C7. Confidence 0.6 kept.

## Round 104: ST4+ST5 assumption audit
ST4 has a shipping precedent (Panther Lake hardware-accelerated BitLocker). Energy 0.3-3.5 pJ/b sweep: X9 0.12-1.34 W. New ST5 caveats: revoke escrowed recovery keys; issue the SED own crypto-erase. Confidence 0.9 kept. round104/109-ST4-ST5-ASSUMPTION-AUDIT.md

## Round 105: DBG1 assumption audit
PT rate is "hundreds of MB/s per core". At 300 MB/s the 64 MB ring holds ~2.4 frames before the trigger. Fix: rate-sized ring (64-192 MB, armed only, <=~5 % of Kache) or ZAM spill keeps ~7 frames. Impact 3.0 and confidence 0.9 kept. round105/110-DBG1-ASSUMPTION-AUDIT.md

## Round 106: PW5+PH5 assumption audit
Grounded by Apple iPhone performance management and Intel reactive PL4 (Vsys_crit). Laptop limit fixed from ~400 W to ~55-120 W, which has no effect (V1 on battery is 5.7 W or less). A higher-resistance phone pack browns out at 0 C even when new. Impact and confidence kept. round106/111-PW5-PH5-ASSUMPTION-AUDIT.md

## Round 107: XB6 assumption audit
Qualcomm XPAN grounds the 96/24 lossless Wi-Fi headset link. Sub-2 ms stays S (needs a ≤~1 ms R-TWT period + OS bypass). Head pose costs 13-19 kb/s. Confidence 0.8 -> 0.85, value 2.55, still #8. round107/112-XB6-ASSUMPTION-AUDIT.md

## Round 108: A9 assumption audit
V1 has no camera privacy gate (its privacy line is SONAR "no camera"). Apple MacBook Neo indicator and Windows ESS ground A9. The PSE camera claim is downgraded (not confirmed). New dependency: a PSM-owned indicator overlay. Confidence 0.9 kept. round108/113-A9-ASSUMPTION-AUDIT.md

## Round 109: TH4 assumption audit
The core idea is prior art (HP 2019 patent and older), so TH4 is grounded but not novel. A tonality margin cuts the 40 dBA gain to +16-29 %. Needs a fan-aware noise estimate. Confidence 0.8 -> 0.85, value 2.12, order unchanged. round109/114-TH4-ASSUMPTION-AUDIT.md

## Round 110: P1 assumption audit
Apple SEP Memory Protection Engine (AES-XEX + CMAC, anti-replay from A11) is the same design, so P1 is grounded. Fix: split counters cut the table ~1.6x, not several-fold (14-23 %; ~7 % with a 28 b MAC). Stays off B1's ECC bits. Confidence 0.8 -> 0.85, order unchanged. round110/115-P1-ASSUMPTION-AUDIT.md

## Round 111: AUD2 assumption audit
V1 has no speaker protection; the wH105 already credits Klangkerne with driver-aware DSP. TI smart amps and Apple's host-side model (TAS2764 I/V sense + CoreAudio) ground it. The headline value is now OS independence (the Asahi speakersafetyd lesson). Wording fix: I/V-sense amps, not double protection on smart amps. Confidence 0.95, value 1.90 kept. round111/116-AUD2-ASSUMPTION-AUDIT.md

## Round 112: D1 assumption audit
V1 has ROD (zero refresh when static) and Full VRR, but no slow-content policy. Windows DRR and Android setFrameRate ship that governor; D1 adds the hardware 2DKR signal (S). Condition: VRR-only steps, input jump. Confidence 0.7 -> 0.75, value 2.00, now above AUD2. round112/117-D1-ASSUMPTION-AUDIT.md

## Round 113: CAM3-4 assumption audit
V1 has ProRes/ProRes RAW but no APV and no log curve. APV is royalty-free and intra, in Android 16 and Galaxy S26. Its value is Android interchange, not a new capability. S-Log3 on Sony phones is not confirmed (the Xperia page names S-Cinetone), so the preset becomes the pair S-Log3 + S-Cinetone. Confidence 0.9, value 1.80 kept. round113/118-CAM3-4-ASSUMPTION-AUDIT.md

## Round 114: PH1-Z assumption audit
322 mW per 512 GB matches the floorplan's 0.161 W per stack. The 10× now splits into low-temperature refresh scaling (~4×) times RAIDR-class binning (~3.9×), so 06E-M retention is margin. New: ECC scrub on sleep entry/exit (VRT). Confidence 0.6 -> 0.7, value 2.10. round114/119-PH1-Z-ASSUMPTION-AUDIT.md

## Round 115: PH2 assumption audit
V1 has the Boot Guard + measured chain but no boot-time figure. dm-verity (hash on read) and coreboot's saved RAM training ground PH2. Fix: the training cache goes in boot flash, MAC'd by the PSM, so there is no C7 MRAM dependency. UFS 5.0 inline-hashing semantics are still unknown (A). Confidence 0.8, value 1.60 kept. round115/120-PH2-ASSUMPTION-AUDIT.md

## Round 116: P2 assumption audit
V1 binds Hello credentials to Pluton but names no protected matching path. Apple's Secure Neural Engine (a protected NPU portion), Windows ESS and the Qualcomm SPU ground P2. New requirement: scrub on LPNPU secure-mode switch, no debug access. Confidence 0.8 -> 0.85, value 1.70. Round 42 dependency note: PH2 no longer needs C7. round116/121-P2-ASSUMPTION-AUDIT.md

## Round 117: ST3 assumption audit
24 GB/s is sequential; real SSDs drop to ~1.9 GB/s after the SLC cache (9100 Pro), so a full 2 TB hibernate costs ~10.8 Wh, not 0.9. Re-scoped: the image is sized from in-use pages (Windows 40 %/20 %) and capped to the cache, giving 0.1-1.3 Wh. PH1-Z makes hibernate the critical-battery action only. Confidence 0.7, value 1.40 kept. round117/122-ST3-ASSUMPTION-AUDIT.md

## Round 118: R1 assumption audit
V1 classifies and routes flows but never defers them. Android Doze already batches network work into maintenance windows, so R1's ~3 mW is an upper bound. R1 is reframed as a Killer S1 → HWTD radio-awake hint under the OS batching. Confidence 0.7 -> 0.6, value 1.20. round118/123-R1-ASSUMPTION-AUDIT.md

## Round 119: B5 assumption audit
V1 has no SIM of any kind (0 hits). The Snapdragon 8 Gen 2 iSIM (GSMA-certified, "<1 sq mm") grounds B5. Fixes: area <1 mm², not <0.5; the PSM's iSIM enclave needs a GSMA SGP.18 / PP-0117 certification, which V1's FIPS 140-3 L2 does not cover. Confidence 0.9, value 1.35 kept. round119/124-B5-ASSUMPTION-AUDIT.md

- Round 120 (PH3+TH3, round120/125): no skin limit in V1. Panther Lake STC + DTT + Android skin HAL/headroom ground it, so it becomes an extension: HWTD forecasts seconds-to-touch-limit (tau 9 min; 10 W hits 45 C in 6.2 min). Value 1.33 kept.

- Round 121 (ST1b, round121/126): V1 DirectStorage 2.0 (all 108 pages) has no decode stage; only Xeon QAT/IAA decompress. PS5 (~9 Zen 2 cores, 8-9 GB/s) and Xbox (~5 cores, 4.8 GB/s) fixed-function decoders ground the block. pJ/B stays A. Value 1.33 kept.

- Round 122 (D4, round122/127): V1 names no DPST/OPST but already runs an LPNPU saliency model for VRS 3.0. Panther Lake ships DPST 8.0 + OPST 1.1, so D4 becomes an extension (V1 saliency map as a second consumer, spatial dimming only). Pumping risk per Dell KB. Value 1.33 kept.

- Round 123 (C1+H4, round123/128): V1 has no KV mechanism or Kache bandwidth; HNPU promises "full context windows". Literature shows quality loss at 20 % eviction (DefensiveKV fixes 2.3-4.3x of it), so split into lossless placement (default; 2.05x at Kache >=10 TB/s) and opt-in eviction. Value 1.19 kept.

- Round 124 (XB4, round124/129): V1 IPU is Bayer-only; the α0 page itself names a "6-CH SPECTRAL DEMOSAIC", so XB4 keeps a registration/demosaic stage (round 14 said none). Camera->display matrix must be Puretone-sparse. Foveon (3 layers, still Stage 2 in 2026) and Huawei spectral sensors ground the host side. Value 1.17 kept.

- Round 125 (PW3+PW4, round125/130): V1 has no bypass charging or PD standard, but ties Performance to the charger (phone 12 W "On charger"). Sony HS power control, Samsung (PPS) and ROG ship app-triggered bypass, so PW4 is precedent and PW3's load-predicted policy is the new part. Value 1.12 kept.

- Round 126 (PW1, round126/131): V1 "ON ADAPTER 15W – 175W" names no input standard. Arithmetic holds (220.6 W system, 19.4 W left, 3.6 h). No shipping laptop aggregates two USB-C inputs (Framework 16: one at a time), so confidence 0.9 -> 0.8, value 1.12 -> 1.00 (rank 38). Simpler alternative: cap Performance ~150 W while charging.

- Round 127 (B6=AUD3, round127/132): V1 Eventide has no haptics (wH105 has a "Haptic nudge"). Cirrus CS40L26 already does audio-coupled haptics in the driver IC (DSP + waveform ROM) and Android has HapticGenerator, so AUD3 shrinks to a sample-locked haptic TDM channel from Klangkerne. Value 1.08 kept.

- Round 128 (P3, round128/133): V1 HWTD already schedules the HNPU but has no spatial partitions. AMD XDNA kernel docs ground column partitions with per-partition PASID (16 contexts on Strix Point) and mixed spatial+temporal binding. New part = HWTD owns bind/merge. Value 1.07 kept.

- Round 129 (H1, round129/134): V1 has no ZAM row/activation detail. NVIDIA FGDRAM (2x energy vs HBM2 via smaller effective rows) grounds the mechanism; the ~36 W at 20 TB/s estimate holds on A shares. New risk: the kept 1.2 pJ/bit may already include fine-grained activation (double count). Value 1.07 kept.

- Round 130 (R1-R7, round130/135): V1 has inline ECC everywhere and Run Sure on Xeon only. HBM3 (on-die ECC, ECS scrub, RFM) and UCIe spare lanes make this bundle baseline practice. Gap found: no row-hammer protection for ZAM in V1 or the bundle, so R8 (RFM/PRAC-class) is proposed inside it. Value 1.05 kept.

- Round 131 (B4=U1+T1+F1, round131/136): V1 has no UWB, NFC or Thread radio. Apple ships Thread in iPhones and has it in M3/M4 Macs and iPads, which grounds T1. 802.15.4ab needed a PAR extension, so U1 should ship 4z (FiRa) with a 4ab path. F1 needs payment-SE certification of the PSM. Value 0.94 kept.

- Round 132 (PH1, round132/137): Micron LPDDR5X datasheet gives 0.39 mW/GB self-refresh (round 7 assumed 0.3), so standby is 21.3 mW today and 10.5 mW with PASR + retained LP Island state (73 days on 18.5 Wh). A good phone today is ~43 mW (Pixel 3a, 3 points overnight). Retention now cites kept 06E ferroelectric NV flops, not MRAM. Value 0.93 kept.

- Round 133 (R2 MLO, round133/138): V1 S1 has "Full MLO" and already applies a Bluetooth "Power-Saving Default" when no game runs. R2 applies that same rule to Wi-Fi MLO; STR/EMLSR are both shipping and EMLSR is the low-power mode (Meraki, arXiv 2501.04149). New part = SoC-driven policy only. Value 0.80 kept.

- Round 134 (DSP3, round134/139): V1 names no display-pipe scaler or CSC; HDR tone-maps "via BionzXR". Real Intel display already has per-plane degamma/CTM/gamma (Linux plane colour pipeline, 2025), so DSP3's new parts are a Puretone-safe RGB -> RGBMCY stage (bypass for native 96-bit) and an AI pipe scaler; may overlap tile-tech XB1. Value 0.80 kept.

- Round 135 (CAM1, round135/140): V1 has no MIPI/CSI port (tethered α cameras only). C-PHY v2.1 18.3 Gbps per trio confirms 55 Gbps = 3 trios; C-PHY v3.0 (24.9 Gbps) adds headroom. Snapdragon 8 Elite Gen 5 runs triple 48 MP ZSL, so the 4-stream case is at the top of today's range. Atom package fit still open. Value 0.79 kept.

- Round 136 (A5, round136/141): V1 has DLB on Xeon only and the HWTD as the fabric's dispatch mux. DPDK DLB2 docs ground the queue mechanism; client gains for game/task-graph runtimes stay A (no shipping client DLB). Node corrected: TD tile is 06E (approved move), not 14A-E. Value 0.70 kept; still Morning Q2.

- Round 137 (A7, round137/142): V1 compensates head motion (BionzXR VRV2, XeLL Pro+ warp) but has no block that measures pose (no IMU/VIO/SLAM). Apple R1 (12 ms) and XR2 Gen 2 (dedicated XR blocks, 10 cameras) both use dedicated tracking silicon. Scope kept to head/world pose + depth (no eye tracking). Value 0.70 kept.

- Round 138 (CAM5, round138/143): V1 IPU's AI steers a classic multi-band NR and has its own "on-die neural compute fabric". 4K60 at 20-50 kOP/px is 10-25 TOPS: 11-28 % of the LPNPU at peak, ~23-57 % at realistic utilization, so the IPU fabric (06E per the approved move) is the better home. Qualcomm ships 4K30 AI NR; Google still sends night video to the cloud. Value 0.58 kept.

- Round 139 (XB2, round139/144): AV2 v1.0 shipped May 2026. Over V1's 768 Gbps iDP, DSC carries ~650 Hz and VDC-M ~870 Hz of new 16K frames, so AV2 display-stream coding is only needed for 870-1,200 Hz. Gives Francis a cheaper Q11 fallback. Chroma must stay visually lossless (Puretone after Meridian's 6-primary split). Value 0.50 kept.

### r140 H2 (LPDDR6-PIM command support in the MC)
V1 names no PIM, so this is a true gap for the no-ZAM families. JEDEC says its LPDDR6-PIM standard is "nearing completion" (Apr 2026). On V1's LPDDR6X-8600 to 10200, Atom 8B goes from 17-20 to 34-82 tok/s (corrects r18's 10400). It depends on vendor parts and creates bank contention. Confidence 0.6 -> 0.7, value 0.47, rank 51. See round140/.

### r141 ST2 (near-storage filter / NVMe Computational Programs)
NVMe has had the Computational Programs and SLM command sets since Jan 2024, but the device market has stalled: SmartSSD is nearly gone, ScaleFlux dropped computational storage, and the SNIA CS API is flat. Split the item. The core is an inline I/O-tile filter that works with any NVMe drive and reuses V1's IAA filter primitives on X9. CP host support becomes a driver-level option. Confidence 0.7 -> 0.6, value 0.20, rank 55 (after r144). See round141/.

### r142 A4+PW2 (on-package 48 V with Intel GaN)
This is the 48 V -> ~1.4 V input stage that feeds the approved FOveros 2.0 power spine; V1 has PowerVia but no on-package conversion. Intel's IEDM 2025 300 mm GaN chiplet (78 V, logic on the same chiplet) is the PW2 stage, so confidence goes 0.7 -> 0.8, value 0.42, rank 52. Big flag: 400-550 W of conversion heat at 2 kW, not in the floorplan runs. The 1.4 V rail must stay sub-mm (1.7 kA), so the stages are distributed under the tiles. See round142/.

### r143 DSP1 (phone panel link)
The premise is corrected: every V1 SKU, Atom included, already lists eDP 1.6 next to iDP, and one eDP lane with DSC carries a phone panel (about 4.5 Gbps), so the "iDP Lite" profile is dropped. The only remaining gap is a MIPI DSI-2 v2.2 transmit port for third-party phone panels. V1 has no MIPI at all; the port would share CAM1's C-PHY, and it is Francis's call. Re-scoped, not re-scored: 0.23, rank 54 (after r144). See round143/.

### r144 P4 (UCIe partner-chiplet port)
V1 has no open die port (0 UCIe hits). The port fits the photonic rule because UCIe is only the die-to-base hop, as in the approved Klangkerne/PSM bridge. UCIe 3.0 (Aug 2025) adds the manageability a partner die needs, and Intel runs a secure-chiplet alliance, so confidence goes 0.6 -> 0.7 (value 0.23, rank 53). Flags: a partner die needs PSM isolation and the known-good-stack gate. Target UCIe 3.0, because 48 GT/s is a 3.0 rate. See round144/.

### r145 D2 (compressed 2DKR layer surfaces)
Mostly covered already: the kept floorplan's 2DKR model includes decompress in all 16 layer pipes plus FB compression enc/dec (0.6 mm2). The residual is a shared lossless surface format across GPU, video, camera and CPU producers, which is the AFBC/DRM-modifier lesson. Impact 0.5 -> 0.3, value 0.08, rank 59. No question for Francis. See round145/.

### r146 A1 (home for the Xeon accelerators)
Granite Rapids keeps DSA, IAA, QAT and DLB on the I/O die, never on the compute die. Under Francis's node rule, Eventide's version moves from r1's 14A-E to 06E (throughput logic that scales). DLB is already homed in the TD tile (r136), so the complex is QAT+DSA+IAA, about 3-6 mm2 each (A), 2 per X9/X7, and no locked block moves. Cost 4 -> 3, value 0.18, rank 56. See round146/.

### r147 C3 (photonic external I/O)
Lightmatter's CPO is still pre-production: the 204.8 Tbps tray (Oct 2026) is a validation platform and production sampling is 2027, which fits a 2028 product. New for C3: Passage L20 (6.4 Tbps, sampling late 2026) plus the vClick detachable fibre array make a fibre dock link for the docked X9 plausible. That is about 40x TB6, beside the Xeon L200 port. Reach 1.5 -> 2, value 0.17, rank 57. See round147/.

### r148 A8 (high-speed Ethernet)
10GBASE-T costs ~2.5 W per port (Intel E610-XT2, 5.1 W for two ports), so for laptops it belongs in the dock. V1's TB6 (160 Gbps) and the proposed C3 fibre dock link already carry a dock NIC. A8 stays only as an on-die RoCE NIC for Xeon, folded into the C3 question. Reach 2 -> 1, value 0.05, rank 59. That finishes the audit pass: every non-merged item in the ranking now has an assumption audit. See round148/.

### r149 audit-pass summary + correction
Every non-merged ranked item now has an assumption audit (r120-r148 covered the tail). The top 10 is untouched, and the brief's top 5 and "53 live" stand. Nine values changed; the biggest moves are H2 and A4 up, and D2 and A8 down. Six new Francis questions are listed, de-duplicated against round 37. Correction to r142: r35 already modelled the A4 chain (94.6 %, 115 W, 98.6 °C at 2 kW). The 400-550 W case only applies if the FOveros 2.0 spine's SC stage follows that chain. See round149/.

### r150 TH2 second pass
Telemetry accuracy (±1 %) has no public figure (TI VR14 parts keep it under NDA), so it stays A, and r96 already showed it can't change the verdict. A 1-D check corrects r96's ZAM ping signal from 0.8 K to ~0.02 K: large dies can't be pinged. But a TIM fault's signal and its heating are the same quantity, so the faults TH2 can't see barely matter. High-flux tiles (small tiles, the CPU block under load) show 0.4-0.5 K. TH2 stays at 0.85, rank 2. See round150/.

### r151 XB6 second pass
A second vendor now ships the link format: vivo's TWS 5 Pro sends 96/24 lossless over a Wi-Fi Direct-style link at 4.6 Mb/s, matching r107's arithmetic. But shipping Wi-Fi audio latency is ~42 ms against the canon sub-2 ms, so latency stays speculative. One caution goes to the wH105 page owner: vivo's battery halves on Wi-Fi. XB6 stays at 0.85, rank 8. See round151/.

### r152 B1 second pass
B1's weakest number is ChkTag's tag geometry, assumed MTE-like (4 bits per 16 B); no public source gives width or granule yet. New sensitivity table: only wider tags hurt, and they fall back to the already-costed options (~2.8 % on Kache, SEC-DED instead of chipkill on ZAM). The DDR6 metadata layout is still unpublished (Nov 2026 preview). B1 stays 0.9, rank 1. See round152/.

### r153 MF4 second pass
The dock-magnet risk to MF4's STT-MRAM is now quantified. Standby holds even at ~280 mT, but writes are only safe up to a few tens of mT (arXiv 2409.05584). A 10 mm NdFeB latch magnet gives ~25 mT at 10 mm (marginal) and ~5 mT at 20 mm. Rule: keep dock latch magnets ≥20 mm from the PSM tile, or use the kept 06E ferroelectric route. MF4 stays 0.9, rank 3. See round153/.

### r154 AUD1 second pass
No vendor publishes an audio-DSP pJ/MAC (Cadence HiFi gives only MACs per cycle), so this round bounds the number instead. AUD1 beats waking an LPE core up to 57 pJ/MAC on X9 and 225 pJ/MAC on the phone, which is a ≥28x margin over the assumed 2 pJ/MAC. Even 10x worse, the phone costs ≤16 mW while capturing. AUD1 stays at 0.9, rank 4. See round154/.

### r155 ST4+ST5 second pass
NIST SP 800-88 Rev. 2 keeps crypto-erase as Purge, with conditions: encrypted from the first write, every key in the chain zeroized (escrow copies included), and FIPS 140 for federal use. Those become ST4/ST5 design rules. Rambus's inline cipher engine scales from 50 Gbps to 2 Tbps, so one engine covers X9's 384 Gb/s. Energy and area stay A (no vendor publishes them). Stays 0.9, rank 6. See round155/.

### r156 DBG1 second pass
Wording fix: DBG1's global time base comes from tile-tech F3 "Comb Clock", which is proposed, not kept. The rank status text is corrected; the value is unaffected. Precedent: Qualcomm syncs chiplet debug timestamps to ~52 ns (patent US 11,625,064), which is 20x+ better than the µs that frame-level jank capture needs. Ordering events across tiles at ns scale needs F3 or two-way link calibration. Stays 0.9, rank 7. See round156/.

### r157 A3+MF1 second pass
New fleet data (SemiEngineering, Sep 2026): silent data errors run at ~1 in 1,000 servers, and 80 % are time-zero escapes. In Intel's study of 1.2 M CPUs, >70 % of defects were caught by exactly one test. MF1's cadence is reshaped: a dense early-life campaign with rotated seeds over the first 2-4 weeks, then a taper to ~1 scan per core per day for aging. Seed rotation becomes mandatory. Stays 0.9, rank 9. See round157/.

## Round 158: PW5+PH5 second pass (round158/163-PW5-PH5-SECOND-PASS.md)
- Kept at 0.9, rank 10. The weakest number is the −20 °C resistance ×3.5. A secondary source gives 3-5×, so ×3.5 sits at the low end. A higher multiplier only strengthens PH5.
- Honor markets the exact 10 % / −20 °C corner (Magic6 Pro, 11 min of video), which supports reach on phones.
- The top-10 second pass is complete (r150-r158), with no top-10 change.

## Round 159: second-pass summary (round159/164-SECOND-PASS-SUMMARY.md)
- All 9 non-merged top-10 items had their weakest number re-checked.
- No confidence or rank change.
- New rules: dock magnets ≥20 mm from PSM (MF4), front-loaded scan campaign with mandatory seed rotation (MF1), NIST 800-88 Rev. 2 Purge conditions (ST4+ST5).
- Corrections: TH2 ZAM ping 0.8 → 0.02 K, DBG1 basis = proposed F3.

## Round 160: G1 second pass (round160/165-G1-SECOND-PASS.md)
- Kept at 0.9, rank 11. The weakest number, area, is now bounded by the BCM4778 7 nm package (2.4 × 2.7 mm). G1+U1 is ~4.5-5.5 mm² on 14A-E (was 3-4).
- New proposed option: add L6, after Qualcomm X105's 2026 quad-frequency GNSS (free cm-dm corrections, −25 % power).
- V1 has 0 GNSS hits.

## Round 161: A2 second pass (round161/166-A2-SECOND-PASS.md)
- Kept 0.9, rank 12. Fusion power now grounded on ST ISPU: 6-axis fusion 226 µA (~0.41 mW), events 4-27 µA. Quote A2 ~10-50 µW batching, ≤~0.4 mW fusion (2 mW = pessimistic bound).
- Proposed rule: A2 accepts smart-sensor events as well as raw streams (ST in-sensor route is the alternative).

## Round 162: A9 second pass (round162/167-A9-SECOND-PASS.md)
- Kept at 0.9, rank 13. The secure overlay indicator (#6) is upgraded to a grounded pattern. The 2024 X230 webcam attack showed a GPIO LED can be bypassed. Apple's 2026 exclave overlay is the shipping fix.
- Proposed rules: the PSM signs and measures camera firmware; an optional hard-cut switch (Librem 16 style) for privacy SKUs.

## Round 163: TH4 second pass (round163/168-TH4-SECOND-PASS.md)
- Kept at 0.85, rank 14. The tonal margin is re-anchored on the ECMA-74/418-1 prominence criteria (TNR < 8 dB, PR < 9 dB, measured against room + fan).
- The gain now depends on the fan's own tonality. A low-tonality fan (Noctua lineage) brings back ~+29-45 % at 40 dBA; a typical blower stays at +16-29 %.

## Round 164: P1 second pass (round164/169-P1-SECOND-PASS.md)
- Kept at 0.85, rank 15. Area is checked against CAST AES-GCM synthesis: 27.6 k gates gives 19.8 Gbps at 7 nm. P1 is ~0.01-0.05 mm², not 0.1-0.2.
- An F-class engine covers PSM traffic. The MAC-size question (56-64 b recommended) is unchanged.

## Round 165: ranks 11-15 second-pass summary (round165/170-RANKS-11-15-SECOND-PASS-SUMMARY.md)
- G1, A2, A9, TH4 and P1 were re-checked. There were no confidence or rank changes.
- Areas corrected: G1 to ~4.5-5.5 mm², P1 to ~0.01-0.05 mm².
- New rules: A2 smart-sensor passthrough, A9 signed camera firmware, TH4 tone-prominence target.
- Three possible Francis questions: the G1 L6 band, an A9 hard-cut switch, and a TH4 fan tonality spec.

## Round 166: PH1-Z second pass (round166/171-PH1-Z-SECOND-PASS.md)
- The low-temperature 4× refresh factor is now grounded (Micron MR4 table).
- NEW correction: LPDDR4X self-refresh at 25 °C costs the same for full and 1/8 array, so sleep SR is floor-dominated. A 10× refresh cut gives only 1.4-5.3×. "322 → 32 mW" also needs the periphery floor cut (06E base-die gating, proposed).
- Confidence 0.7 → 0.6, value 2.10 → 1.80, rank 16 → 20. The top 10 is unchanged.

## Round 167: D1 second pass (round167/172-D1-SECOND-PASS.md)
- Kept 0.75, rank 16. 2026 content-adaptive 1-120 Hz laptop panels (LG, Dell XPS 14: 43 h browsing on 70 Wh) ground the saving at system scale. Most of the saving is static content (V1 ROD territory).
- D1's edge is pre-composition lead time (cadence lock, input pre-step). Proposed rule: D1 hints the panel over eDP/iDP, and the panel handles static content.

## Round 168: AUD2 second pass (round168/173-AUD2-SECOND-PASS.md)
- Kept at 0.95, rank 17. The benefit is now quoted: TI says protection "doubles SPL from small speakers" and extends bass, which reads as about +3-6 dB.
- New proposed rule: per-SKU speaker models are factory-calibrated and signed by the PSM, so the OS can't override them.

## Round 169: CAM3-4 second pass (round169/174-CAM3-4-SECOND-PASS.md)
- Kept at 0.9, rank 19.
- The Xperia 1 VII has S-Cinetone only, with no S-Log3. A NewGen S-Log3 preset would put Sony's pro log curve where Sony's own phone has none, which is a stronger lineage pitch.
- APV status in 2026: Galaxy S26 Ultra with Snapdragon 8 Elite Gen 5, 8K30, APV Log.

## Round 170: P2 second pass (round170/175-P2-SECOND-PASS.md)
- Kept at 0.85, rank 21. The time-shared LPNPU secure mode is now grounded by two published attack classes.
- Whispering Pixels (2024) means the scrub must include registers and accumulators. GATEBLEED (2025) means power and clocks must be pinned during the match, and the match must run in constant time.
- The dedicated-slice route stays the safer default where area allows.

## Round 171: ranks 16-21 second-pass summary (round171/176-RANKS-16-21-SECOND-PASS-SUMMARY.md)
- Main finding is the PH1-Z self-refresh floor correction: confidence 0.7 → 0.6, rank 16 → 20. LPDDR4X self-refresh at 25 °C is floor-dominated, so a 10× refresh cut gives 1.4-5.3× unless the periphery is gated too.
- D1, AUD2, CAM3-4 and P2 are kept, with new rules.
- The top 10 is unchanged. One possible Francis question: periphery gating vs resume latency.

## Round 172: PH2 second pass (round172/177-PH2-SECOND-PASS.md)
- Kept at 0.8, rank 22. UFS 5.0 inline hashing sits in the host controller interface (UFSHCI 5.0, JESD223G, Mar 2026). That puts it inside Eventide's I/O tile at line rate, so 96 MB verifies in ≈9 ms.
- The algorithm is still unpublished. The PSM-signed root stays the trust anchor.

## Round 173: ST3 second pass (round173/178-ST3-SECOND-PASS.md)
- r166's self-refresh floor reverses r117's claim that hibernation would be rare. 2 TB sleep at 10× refresh is 0.19-0.94 W, so 1 Wh lasts ~1-5 h and overnight hibernation is routine on TB SKUs.
- Hibernate write power: the 9100 PRO draws 7.2-8.8 W per drive, so 40 W is conservative.
- Impact 2.0 → 2.5, value 1.40 → 1.75. The top 10 is unchanged.

## Round 174: B5 second pass (round174/179-B5-SECOND-PASS.md)
- The silicon is proven, but consumer-phone iSIM isn't: ~0.8 M devices in 2024, mostly IoT, and no named phone. Confidence 0.9 → 0.85, value 1.35 → 1.28.
- Proposed: the PSM TRE presents iSIM or eSIM profiles, with an optional eUICC footprint where operators require it.

## Round 175: PH3+TH3 second pass (round175/180-PH3-TH3-SECOND-PASS.md)
- Value 1.33 and rank 24 are unchanged.
- The TS1 limit is now grounded: 48 °C for contact over 1 min, on any material (UL brief). 43 °C for long contact is still an assumption.
- Proposed rule: treat the Ceraluminesium sapphire shell as metal-class. For 10 s-1 min contact that gives 51 °C, versus 60 °C for plastic.

## Round 176: r172-r175 summary + open questions (round176/181, round176/182)
- ST3 impact went 2.0 → 2.5 (knock-on of r166), and B5 confidence went 0.9 → 0.85 (iSIM adoption risk). PH2 and PH3+TH3 are kept, with new rules. The top 10 is unchanged.
- The running list of Francis questions for r150-r175 has 7 new items: G1 L6, A9 hard-cut, TH4 fan tonality, PH1-Z gating, ST3 timer, B5 iSIM-first, PH3+TH3 metal-class limits.

## Round 177: ST1b second pass (round177/183-ST1b-SECOND-PASS.md)
- Value 1.33, rank 25 unchanged.
- Area is anchored on CAST decompressor synthesis: an LZ4 core at 7 nm is 42.6 k gates + 549 kbit at ~3.9 GB/s. At 48 GB/s that is ≈0.25 mm² for LZ4, or ~0.5-1 mm² with GDeflate/Zstd. r121 had 0.6-2 mm².
- This supports Q10 = yes (Francis's call).

## Round 178: D4 second pass (round178/184-D4-SECOND-PASS.md)
- Value 1.33, rank 26 unchanged.
- The spatial dimming saving is now grounded. The detection threshold is 0.39 %/deg (MDPI 2021). On a laptop that gives ~4-6 % mean luminance, or ~3-4 % with no eye tracker. VR's 11-34 % does not transfer.
- Proposed: ramp ≤0.3 %/deg. Hue is untouched, so Puretone is safe.

- **r179 R1 second pass:** 5G NSA tail ~20 s vs ~10 s LTE (Xu SIGCOMM 2020). This supports batching, but NSA-era numbers may not hold on SA networks. No re-rank. Proposed rule: the batching window adapts to the modem-reported RRC release time. (round179/185)

- **r180 C1(+H4) second pass:** NVIDIA Dynamo KVBM (a write-through, multi-tier KV cache) makes the lossless placement half production-precedented (A to G). No published multiplier exists, so 2.05x is still model-only. No re-rank. Proposed: write-through and reuse-gated, demoting retention-expired IGZO pages. Kache bandwidth is still Francis's call. Also see the r177-r179 summary. (round180/186-187)

- **r181 XB4 second pass:** The DNG SDK already defines R/G/B/C/M/Y colour keys, so Hexa RAW interchange needs no new vocabulary (plane cap unverified). V1 α0 names "Hexa RAW" as a Log curve, so the path carries per-channel curve metadata. No re-rank. (round181/188)

- **r182 PW3+PW4 second pass:** Bypass is no longer only app-triggered. OPPO/OnePlus all-scenario bypass (ColorOS 16) and ROG Ally plugged-in bypass + 24 h Instant Full-Charge exist (both NewGen lineage). None is load-predicted, so PW3 survives with a narrower novelty claim. No re-rank. (round182/189)

- **r183:** Summary of r180-r182 (round183/190). **B6=AUD3 second pass:** AOSP already carries haptics as extra audio channels (HAPTIC_A|B), so Klangkerne only needs a sample-locked TDM pass-through to the driver IC. Open item moves A to G. No re-rank. (round183/191)

- **r184 P3 second pass:** Intel's ivpu NPU driver already runs 128 contexts / 255 doorbells, and Linux 7.1 caps users at 64/127 to stop "NPU denial of service" (Phoronix Mar 2026). P3's spatial partitions would make that anti-starvation a hardware guarantee. No re-rank. (round184/192)

- **r185 H1 second pass:** HBM interface alone is 0.29-0.5 pJ/bit, and HBM4 is 20-40 % better than HBM3E. ZAM's kept 1.2 pJ/bit is ~2-2.5x below HBM4 (A) and mostly array-side, so the row-grain headroom is plausible. The double-count question for Francis stays open. No re-rank. (round185/193)

- **r186:** Summary of r183-r185 (round186/194). **R1-R7 second pass:** JEDEC PRAC row-hammer protection costs ~10 % performance and ~18.5 % DRAM energy (SAFARI). R8 is not ~0 cost, ~35-40 W on ZAM (A). Re-specified as base-die activation counters coupled with H1, keeping array timing unchanged. No re-rank. (round186/195)

- **r187 PW1 second pass:** Still no laptop that aggregates two USB-C inputs, and 240 W bricks are "rare and expensive" (Notebookcheck Jun 2026). Proposed re-framing: aggregation lives in V1's required power-delivery dock (two TB6 feeds), with cap-while-charging on a single brick. No re-rank. (round187/196)

- **r188 B4 second pass:** FiRa (Oct 2025) builds 802.15.4ab on 4z for backward compatibility and still calls 4ab "forthcoming". U1's 4z-first rule is now the industry path (A to G). No re-rank. (round188/197)

- **r189:** Summary of r186-r188 (round189/198). **DSP3 second pass:** Sony 2026 BRAVIA XR processing (display-side AI upscaling next to True RGB backlights) gives DSP3's scaler half NewGen lineage. No re-rank. (round189/199)

- **r190 CAM1 second pass:** A published C-PHY trio receiver runs at 0.93 pJ/bit at 18.24 Gb/s, so four-stream Rx is ~51 mW (not ~82). Power was never the limit; Atom package area is. No re-rank. (round190/200)

- **r191 A5 second pass:** ADM (ASPLOS 2010) shows core messaging plus a software policy matches hardware task queues and beats them by up to 70 %. A5 re-specified as ADM-style queues into the programmable HWTD director cores, with the V1 DLB staying on Xeon. Proposed Q2 answer: every family, as programmable messaging. No re-rank. (round191/201)

- **r192:** Summary of r189-r191 (round192/202). **A7 second pass:** Navion (MIT, 65 nm, 2 M gates + 854 kB SRAM, 2-24 mW, IMU to 52 kHz) scales to ~0.5 mm2 per VIO engine and ~2-5 mm2 for XR (A), at single-digit mW. No re-rank (reach-limited). (round192/203)

- **r193 CAM5 second pass:** CVPR 2026 raw-to-raw UHD extreme-low-light video denoise runs at 30 fps, <33 ms, <250 mA on mobile, grounding 4K30. Raw-domain placement also supports the IPU-fabric answer to Q7. **Conf 0.7 -> 0.75 (value 0.62, rank 47 unchanged).** (round193/204)

- **r194 C7 second pass:** CEA-Leti (VLSI 2026) shows BEOL HZO FeRAM at 22 nm, wake-up-free, in two BEOL schemes. That supports reusing the kept 06E ferroelectric stack on 04A/14A-E tiles and removing the MRAM endurance cap. Q22 lean to HZO is strengthened. No re-rank. (round194/205)

- **r195:** Summary of r192-r194 (round195/206). **XB2 second pass:** The first AV2 HW IP decodes 8K60 (~2 Gpx/s) and no encoder IP exists. XB2's 870-1,200 Hz band needs 128-177 Gpx/s (64-89x). **Conf 0.6 -> 0.5, rank 49 -> 52.** Q11 lean: iDP 1.0 + VESA VDC-M. (round195/207)

- **r196 H2 second pass:** JEDEC JC-42.6 (EE Times Japan, Jun 2026) still calls LPDDR6-PIM "nearly complete", with no date, and no release was found by Dec 2026. Conf 0.7 held. Proposed: MC PIM support ships gated on the JEDEC release. No re-rank. (round196/208)

- **r197 A4+PW2 second pass:** The published 48 V -> 1 V 450 A VRM is 91.7 % peak / 85.8 % full load (Princeton MSC-PoL). With a ~88 % first stage, package conversion heat at 2 kW is ~525-675 W, not 400-550. Floorplan re-runs should use ~600 W. No re-rank. (round197/209)

- **r198:** Summary of r195-r197 (round198/210). **P4 second pass:** The first live multi-vendor UCIe-S silicon interop (Intel + Cadence, 16G) was shown Mar 2026. The partner port should be certified at 16 GT/s (~32 GB/s per direction for x16, plenty for partner dies), with 48/64 GT/s optional. No re-rank. (round198/211)

- **r199 DSP1 second pass:** VESA (Oct 2025) places eDP in notebooks, tablets and cars, not phones, so the MIPI DSI-2 gap for Atom phones is better grounded. Naming note for Francis: VESA went eDP 1.5 -> 2.0 (Sep 2024). V1 uses eDP 1.6 (panel) and eDP 2.0 (TB6 tunnel), and both can stand. No re-rank. (round199/212)

- **r200 ST2 second pass:** Phison (SC26, Nov 2026) previewed a computational SSD with an NPU and 64 GB at 130 GB/s (concept stage), so the device side is showing signs of life. The internal 130 GB/s vs V1's ~24-32 GB/s host link shows what a near-storage filter saves. No re-rank. (round200/213)

- **r201:** Summary of r198-r200 (round201/214). **A1 second pass:** The Xeon 6 brief sets the baseline (DSA 2.0 at 2x throughput with CRC/DIF transforms; IAA 2.0). Proposed: the Data Engine targets 2.0-class and shares one DSA-class descriptor format with the I/O-tile filter and crypto slices. No re-rank. (round201/215)

- **r202 C3 (rank 57):** L200/L200X still listed for 2026, no volume confirmation found; Lightmatter in NVLink Fusion. Extension of FOveros 2.0 off-package. No rank change.

- **r203 D2 (rank 58):** V1 "lossless compression" = Xeon QAT only; AFBC format-modifier contract unchanged in Linux 7.x. Residual is a shared surface format across 2DKR producers. No rank change.

- **r204 summary r201-203 + A8 (rank 59):** Intel E830 (200 GbE, RDMA, 1588 PTP + PTM) is the IP base for the Xeon NIC; laptops keep it in the dock. No rank change. **Second pass complete over all 59 ranked items.**

- **r205 B1 third pass (rank 1):** ChkTag uses 4-bit tags (Intel LAM patches, Feb-Apr 2026), so B1's wide-tag risk is gone; granule still assumed 16 B. No rank change.

- **r206 TH2 third pass (rank 2):** ISSCC 2026 shows an on-chip sensor at 0.05 °C (3σ), ~7x below the 0.37 K ping signal; sensor front ends go on 06E/14A-E dies. No rank change.

- **r207 MF4 third pass (rank 3) + summary r204-206:** Samsung 8 nm MRAM (Feb 2026) and a 5 nm cell (VLSI Jun 2026, to 150 °C) mean MF4's store isn't tied to a mature node; Q22 stays Francis's call. No rank change.

- **r208 AUD1 third pass (rank 4):** still no public audio-DSP pJ/MAC (Cadence HiFi 1 gives only 14-63 % relative gains). The ≥28x break-even margin carries the verdict. No rank change.

- **r209 TH1=T4 third pass (rank 5, merged):** Blackwell GPUs hide a 107 °C hotspot behind a ~68 °C reported temp (Igor's Lab); TH1's 3-6 K guard-band assumption is conservative. Expose the virtual hotspot to the OS. No re-rank.

- **r210 summary r207-209 + ST4+ST5 third pass (rank 6):** hardware BitLocker ships on Panther Lake (up to 70 % CPU-cycle saving, keys in a protected in-SoC store, SSD sees only ciphertext), the same design as ST4. No rank change.

- **r211 DBG1 third pass (rank 7):** UCIe 3.0's runtime link recalibration can shift latency mid-run, so the fallback time sync must re-measure tile offsets on every recal and stamp a sync epoch. No rank change.

- **r212 XB6 third pass (rank 8):** Wi-Fi 8 (802.11bn) adds P2P latency features and targets -25 % p95 latency (cert Dec 2027); helps the dedicated link, sub-2 ms stays speculative. No rank change.

- **r213 summary r210-212 + A3+MF1 third pass (rank 9):** Intel's new BFF driver (Aug 2026) manages a hardware "bitfix filter" for aging stuck bits, Xeon Diamond Rapids first. The client gap stands, and the filter needs an agent, which fits A3. No rank change.

- **r214 PW5+PH5 third pass (rank 10) + top-10 third-pass summary:** no primary −20 °C resistance ratio found, so ×3.5 stays an assumption (the sensitivity carries the verdict). Third pass on the top 10 is done: no re-rank; four new design rules (round214/233).

- **r215 G1 third pass (rank 11):** Galileo HAS corrections are also free over the Internet, so the proposed L6/E6 RF band only adds value offline. Option re-scoped to offline-capable SKUs; default stays L1+L5. No rank change.

- **r216 summary r213-215 + A2 third pass (rank 12):** Intel still ships its Integrated Sensor Hub on Panther Lake (HP firmware upstreamed May 2026), so A2 is ISH lineage. New rule: one signed firmware with a HID-sensor interface, not per-OEM blobs. No rank change.

- **r217 A9 third pass (rank 13):** Schneier (Mar 2026) endorses Apple's on-screen camera indicator but warns a simple one can be drawn over. New requirement: the PSM-owned indicator plane is blended last, above every OS plane. No rank change.

- **r218 TH4 third pass (rank 14):** laptop blowers whine at ~2-9 kHz (strict prominence bar); dock fans at ~120-300 Hz (looser bar). TH4 should go on the VC-fin dock fans first. No rank change.

- **r219 summary r216-218 + P1 third pass (rank 15):** Battering RAM (<$50 DDR4 interposer) replays ciphertext to break SGX and SEV-SNP, which grounds P1's integrity + freshness. In-package ZAM limits the laptop exposure to the external DDR channel. No rank change.

- **r220 D1 third pass:** Intel IIDT 2.0 with BOE runs different refresh rates on different regions of one panel (video smooth, notes low), so D1's per-layer policy has an Intel precedent. **Confidence 0.75 -> 0.8, rank 16 -> 14.** Top 10 unchanged.

- **r221 AUD2 third pass (rank 17):** Cirrus Logic, like TI, claims "more bass and output" from speaker protection without a number; the +3-6 dB stays an assumption for B&O to measure. No rank change.

- **r222 summary r219-221 + CAM3-4 third pass (rank 19):** Sony's 2026 Xperia 1 VIII still has no S-Log (help guide: S-Cinetone for mobile only), so CAM3's "S-Log3 where Sony's phone has none" pitch holds. No rank change.

- **r223 PH1-Z third pass (rank 20):** LPDDR6 splits and lowers VDD2 to cut the self-refresh floor. Proposed: a separate ZAM periphery sleep rail on the 06E base die (stacks never gated). No rank change.

- **r224 ST3 third pass (rank 21):** Windows 11 Insider (Jul 2026) now hibernates sooner below 10 % battery; that layers cleanly over ST3's ~0.1-2 % hardware reserve, which still guarantees the write. No rank change.

- **r225 summary r222-224 + P2 third pass (rank 22):** Windows Hello ESS (Feb 2026) runs the face match as VBS code with no NPU path, so P2's default is a PSM-owned LPNPU match that returns a signed result to VBS. No rank change.

- **r226 PH2 third pass (rank 23):** the cached-training mechanism is grounded (AMD Memory Context Restore), but no public boot-time figure exists; the ~59 ms verified-boot estimate stays an assumption. No rank change.

- **r227 PH3+TH3 third pass (rank 24):** the 43 °C long-contact limit is grounded in medical standard IEC 60601-1 (≥10 min, all materials). Proposed: 43 °C design target, 48 °C IEC 62368-1 compliance limit. No rank change.

- **r228 summary r225-227 + ST1b third pass (rank 25):** DirectStorage 1.4 (Mar 2026) standardises Zstd with ≤256 KB chunks plus GACL (up to 50 % better ratios), CPU/GPU paths only. ST1b's decoder matches that set and appears to Windows as Druid's GPU path through the driver. No rank change.

- **r229 D4 third pass (rank 26):** Eventide's XCD-LED panel (V1) saves power through 128×64 backlight zones on separate RGB and MCY layers, so D4 dims zones. New Puretone rule: scale both layers' zones equally. No rank change.

- **r230 B5 third pass (rank 27) + summary r228-230:** GSMA (May 2026) says eSIM phones go from 5 % to 10 % in 2026 with 73 % of operators live, while iSIM phones are still not commercial. B5 should present as eSIM today and iSIM where operators allow. No rank change.

- **r231 R1 third pass:** Ericsson/Telia SA trial: RRC_INACTIVE shortens the radio tail (operator timer), doesn't remove it. Adaptive batching window rule stands. No re-rank. (round231/256)

- **r232 C1(+H4) third pass:** 2026 eviction at 20% keep: LongBench -2%, RULER -12.6% (arXiv 2609.03515). Lossy half stays opt-in, off for retrieval-heavy contexts. No re-rank. (round232/257)

- **r233 XB4 third pass:** DNG SDK caps colour planes at 4 (verified). Hexa RAW goes out as a 6-colour CFA mosaic DNG; linear six planes stay inside IPU 8.2. No re-rank. (round233/259; summary r231-233 in round233/258)

- **r234 PW3+PW4 third pass:** OnePlus bypass now load-reactive (Jan 2026); Samsung ML predicts charge timing only. Forecast-driven bypass + shared skin budget still unfound. No re-rank. (round234/260)

- **r235 B6=AUD3 third pass:** Windows GameInput v2.2 drives haptics as audio endpoints via WASAPI, so audio-carried haptics hold on Windows as well as Android. Klangkerne gets a haptic WASAPI endpoint. No re-rank. (round235/261)

- **r236 P3 third pass:** Linux 7.4 amdxdna docs: column-boundary spatial partitions + time sharing, 16 contexts on Strix's 8 columns. HWTD quota = whole columns. No re-rank. (round236/263; summary r234-236 in round236/262)

- **r237 H1 third pass:** Still no vendor HBM4 pJ/bit (Samsung Feb 2026: +40% efficiency, low-power work in the core die). HBM4 range stays A; array-side premise supported. No re-rank. (round237/264)

- **r238 R1-R7 third pass:** PRACtical (subarray counters, bank isolation) recovers most PRAC overhead. Under Francis's Dec 16 reliability rule, R8 must be the ~0-runtime-cost base-die form; the lockstep HWTD root twin is flagged for his choke-point call. No re-rank. (round238/265)

- **r239 PW1 third pass:** Still no laptop bonds two power inputs (Aug 2026). ROG Flux dock (260 W budget, 140 W Priority Mode) gives ASUS lineage for dock-side aggregation. No re-rank. (round239/267; summary r237-239 in round239/266)

- **r240 B4 third pass:** 802.15.4ab D04 entered IEEE SA ballot in Feb 2026 (91.89% in LB227); approval by Dec 2026 unconfirmed. U1 built 4ab-ready, ships 4z + FiRa. No re-rank. (round240/268)

- **r241 PH1 third pass (RE-RANK conf 0.8->0.7, stays rank 40):** measured 5G modules sleep at 22-35 mW in DRX vs the assumed 6 mW. PH1 splits into a Wi-Fi/LP tier (~10.5 mW, headline holds) and a cellular-attached tier (~25-40 mW). (round241/269)

- **r242 R2 MLO third pass:** 802.11be bounds EMLSR padding/transition delays at <=256 µs each, so switching is sub-ms (G). Park to EMLSR first. No re-rank. (round242/271; summary r240-242 in round242/270)

- **r243 DSP3 third pass:** Sony's May 2026 BRAVIA release confirms per-primary RGB LED drive but not XR video upscaling. Scaler lineage back to A; lineage line = "Sony per-primary RGB drive". No re-rank. (round243/272)

- **r244 CAM1 third pass:** MIPI C-PHY v3.0 = +30-35% per lane, up to 75 Gbps over a short channel, consistent with 3 trios x ~25 Gbps (~36% headroom). No re-rank. (round244/273)

- **r245 A5 third pass:** Intel UIPI costs ~1,360 cycles (receiver flush; xUI, ASPLOS 2025). HWTD messages terminate in director cores; replies use xUI-style tracked delivery. No re-rank. (round245/275; summary r243-245 in round245/274)

- **r246 A7 third pass:** Play For Dream's 2026 Dream X uses Qualcomm Snapdragon Reality Elite, so standalone headsets won't carry Eventide. A7 reach = Eventide laptops/handhelds driving tethered CRT-VR. No re-rank. (round246/276)

- **r247 CAM5 third pass:** CVPR 2026 paper measures 4K30 raw denoise at 12.9 ms / 244 mA at 5 V (~1.2 W) on a phone NPU. Latency firmer; r138's 0.16-0.40 W looks optimistic. No re-rank. (round247/277)

- **r248 C7 third pass:** CEA-Leti 22 nm HZO FeRAM: >10^10 cycles (exponent lost in extraction), 1.2 V array. A 30-year life needs 10^8-10^9, so it fits Francis's reliability rule. No re-rank. (round248/279; summary r246-248 in round248/278)

- **r249 H2 third pass:** JEDEC LPDDR6-PIM still "close to finalizing" (Apr 2026), now aimed at edge and data centre; no publication found through Dec 2026. MC support stays gated on the JESD. No re-rank. (round249/280)

- **r250 A4+PW2 third pass (OVERLAP flagged):** Francis already kept per-island regulators fed from a <=2.4 V rail plus replaceable regulator tiles. A4 narrows to the 48 V -> <=2.4 V input stage (48->6 V GaN DCX ~98%). No re-rank. (round250/281)

- **r251 XB2 third pass:** AV2 v1.0 final (May 2026), but no hardware encoder yet; the 64-89x gap stands. No overlap with kept docs (AV2 only as BionzXR media codec). No re-rank. (round251/283; summary r249-251 in round251/282)

- **r252 P4 third pass:** Cadence 32 GT/s UCIe taped out (Feb 2026), but multi-vendor 32G interop is still a vendor claim; certify partners at 16 GT/s. No overlap with kept FOveros docs. No re-rank. (round252/284)

- **r253 DSP1 third pass:** MIPI C-PHY (now v3.1, Dec 2025) serves both CSI-2 and DSI-2, so sharing with CAM1 holds; the display trio uses standard mode (18-Wirestate is camera-only so far). No re-rank. (round253/285)

- **r254 ST2 third pass:** Linux NVMe policy needs "wide consensus", which Computational Programs lacks; ST2b becomes an Intel/Windows driver option. ST2a unaffected. No re-rank. (round254/287; summary r252-254 in round254/286)

- **r255 A1 third pass:** Diamond Rapids puts two QAT/DSA/IAA complexes on each Fabric Hub (I/O) tile. Count matches r201; home refines to the Xeon I/O tile. No overlap. No re-rank. (round255/288) **Third pass now covers all 59 items.**

- **r256 THIRD PASS COMPLETE (all 59 items):** 2 re-ranks (D1 up, PH1 down), top 10 unchanged. Eight items now partly sit on Francis decisions logged overnight (A4+PW2, R1-R7, A3+MF1, TH1/TH2, PH1-Z, PH3+TH3, C7, P1/P2). Kept DICE latches at the HWTD director answer the R5 lockstep question. (round256/289)

- **r257 reconciliation ranks 1-5:** no scope shrank enough to re-score. TH1/TH2 become thermal uses of the kept Island Sense Mesh (stronger). MF4 medium moves from MRAM to the Q22 NVM (HZO lean). B1 must state its ECC trade against the kept soft-error ECC. (round257/290; RECONCILED-LIST.md started)

- **r258 reconciliation ranks 6-10:** no re-scores. A3+MF1 = policy/test layer on the kept ageing monitors (idle-only); PW5 brownout uses the kept regulators as actuator; DBG1 extends Elementalist's GPU stamps chip-wide; ST4+ST5 costs area, so it is a Francis question under the kept security rule. (round258/291)

- **r259 reconciliation ranks 11-15:** no re-scores. D1 becomes the power-side policy on the kept display-tile XeLL scheduler; A9's indicator plane is one more overlay plane on the kept display tile. G1 and A9 touch nothing kept. (round259/292)

## Round 260 (reconciliation ranks 16-20)
- PH1-Z re-scored (impact 3.0->2.0, rank 20->29): Francis already kept 06E-M ZAM long retention + active power-down; only temp-compensated SR and periphery-floor gating remain. P1 needs area, so it is a Francis question. AUD2, C10, CAM3-4 touch nothing kept. Top 10 unchanged. See round260/293-RECONCILE-r16-20.md.

## Round 261 (reconciliation ST3, P2, PH2, PH3+TH3, ST1b)
- No re-scores. P2 needs area, so it is a Francis question. PH2 now signs with the approved 14A-E TPM 2.0 v1.85 PQC keys. ST1b stays new because the kept decompressor lives only on Elementalist tiles. Top 10 unchanged. See round261/294-RECONCILE-r21-25.md.

## Round 262 (reconciliation D4, B5, C9=W1, R1, C1)
- No re-scores. B5 (iSIM) uses PSM area, so it joins the Francis list with P1, P2 and ST4+ST5. C1 now builds on both kept XMX5 paged FP4 KV and the kept Kache IGZO tiers. Top 10 unchanged. See round262/295-RECONCILE-r26-30.md.

## Round 263 (reconciliation XB4, XB1, PW3+PW4, B6=AUD3, P3)
- No re-scores. PW3+PW4 and A4+PW2 now form one platform-power group upstream of the kept per-island regulators. P3 applies the kept "scalability through cores" principle to the HNPU. Top 10 unchanged. See round263/296-RECONCILE-r31-35.md.

## Round 264 (reconciliation H1, R1-R7, PW1, B4, PH1)
- R1-R7 re-scored (impact 3.5->2.0, rank 37->47): Francis already kept ECC + scrub, spare HWTD director cores, DICE latches and FOveros lane spares; only poison containment and chipkill-class ZAM ECC remain. Others unchanged. Top 10 unchanged. See round264/297-RECONCILE-r36-40.md.

## Round 265 (reconciliation R2, DSP3, CAM1, C5, A5)
- No re-scores. CAM1's camera PHY is not on the approved 14A-E roster, so putting it there is a Francis question under the node lock. Top 10 unchanged. See round265/298-RECONCILE-r41-45.md.

## Round 266 (reconciliation A7, CAM5, C7, C4, H2)
- No re-scores. C7 is now a node-lock question: the kept ferroelectric NV flops are 06E-only, and 04A RELIABILITY.md says so. Top 10 unchanged. See round266/299-RECONCILE-r46-50.md.

## Round 267 (reconciliation A4+PW2, XB2, P4, DSP1, ST2)
- No re-scores. DSP1 and CAM1 now share one Francis question (adding a MIPI C-PHY to the approved 14A-E PHY roster). P4 reuses the approved UCIe 1.1 48G PHY. Top 10 unchanged. See round267/300-RECONCILE-r51-55.md.

## Round 268 (reconciliation complete)
- All 59 items reconciled with Francis's kept V2 decisions. 2 re-scores (PH1-Z, R1-R7); top 10 unchanged. Francis questions: R5 withdrawal, A1 home, area items (P1, P2, ST4+ST5, B5), node-lock items (MIPI C-PHY on 14A-E for CAM1+DSP1; C7 NV flops on 04A/14A-E), platform-power owner. See round268/301-RECONCILE-final.md.

## Round 269 (consolidated Francis questions)
- FRANCIS-QUESTIONS.md (620 words): 5 question groups from the reconciliation (R5 withdrawal, accelerator home, 4 area security items, 2 node-lock changes, platform-power owner), each with options, trade-offs and a proposed pick, plus pointers to the earlier open-question lists. HANDOFF not edited (at its word cap).

## Round 270 (freshness pass, B1)
- No newer ChkTag spec or silicon found than Intel's Apr 2026 LAM series (4-bit tags). B1 unchanged at rank 1. See round270/302-FRESH-B1.md.

## Round 271 (freshness pass, TH2)
- Nothing newer than the ISSCC 2026 0.05 °C on-chip sensor. TH2 unchanged at rank 2. See round271/303-FRESH-TH2.md.

## Round 272 (freshness pass, MF4)
- Nothing newer than the Nov 2026 CEA-Leti HZO deck (>10^10 endurance), which covers a black box's low write rate. MF4 unchanged at rank 3. See round272/304-FRESH-MF4.md.

## Round 273 (freshness pass, AUD1)
- No dated newer source. Framing note: Windows Voice Clarity / Voice Focus already clean the mic on the CPU; AUD1 moves that work to GNA with a Klangkerne echo reference, so the OS features become its clients. AUD1 unchanged at rank 4. See round273/305-FRESH-AUD1.md.

## Round 274 (freshness pass, TH1)
- Nothing newer than 2025. TH1 unchanged at rank 5; it is the estimator between Francis's dense real sensors, not a substitute. See round274/306-FRESH-TH1.md.

## Round 275 (freshness pass, ST4+ST5)
- Hardware-accelerated BitLocker shipped with Windows 11 25H2 (Dec 2025 reports), closing r227's "OS path stalls" risk. Already at 0.9, so no re-score; rank 6. See round275/307-FRESH-ST4.md.

## Round 276 (freshness pass, DBG1)
- New: MIPI Debug Over UCIe (v1.0 expected 2026; run control + trace over UCIe, no timestamps on its page). Proposed: DBG1 uses that framing on UCIe-attached tiles and partner chiplets; the global FOveros timestamp stays DBG1's own. No re-score; rank 7. See round276/308-FRESH-DBG1.md.

## Round 277 (freshness pass, XB6)
- Nothing faster than vivo's 42 ms Wi-Fi earbuds (Jul 2026). XB6 unchanged at rank 8; the sub-2 ms canon question stays open. See round277/309-FRESH-XB6.md.

## Round 278 (freshness pass, A3+MF1)
- Nothing newer than Aug 2026. Added a supporting source: Mitra et al. with Google (arXiv 2508.01786, Aug 2025), "10x test escapes", which backs idle-only in-field tests. Unchanged at rank 9. See round278/310-FRESH-A3.md.

## Round 279 (freshness pass, PW5+PH5; block summary)
- PW5+PH5: new supporting source TI BQ41Z50/Z90 Dynamic Z-Track (Aug 2025), unchanged at rank 10.
- Freshness pass r270-r279 complete: no re-scores, top 10 unchanged; three items gained supporting sources (ST4 BitLocker shipped, DBG1 MIPI Debug Over UCIe, A3 arXiv 2508.01786). See round279/312-FRESH-SUMMARY.md.

## Round 280 (freshness pass, G1)
- New supporting source: u-blox F11 (Jul 2026), dual-band L1/L5 at ~7 mW with "Selective L5", the same only-when-needed idea as G1's A2 batching. Unchanged at rank 11. See round280/313-FRESH-G1.md.

## Round 281 (freshness pass, A2)
- Nothing newer than r236's ISH precedent; the Core Series 3 ISH lists an I3C controller, and Linux ISH firmware ships for Dell/HP Panther Lake laptops. Unchanged at rank 12. See round281/314-FRESH-A2.md.

## Round 282 (freshness pass, A9)
- Nothing newer than the Mar 2026 MacBook Neo exclave-indicator coverage. A9 unchanged at rank 13. See round282/315-FRESH-A9.md.

## Round 283 (freshness pass, D1)
- Supporting data: Dell XPS 14 with LG's 1-120 Hz panel ran 43 h of web browsing (Apr 2026), showing what low refresh is worth. D1's own claim (per-layer hint to HWTD) unchanged; rank 14. See round283/316-FRESH-D1.md.

## Round 284 (freshness pass, TH4)
- Only patents found; three newly cited (tonality avoidance US 12,457,714; noise reshaping US 12,081,952; e-conference fan mitigation US 12,204,296) support the fan-tonality question and the AUD1 link. Unchanged at rank 15. See round284/317-FRESH-TH4.md.

## Round 285 (freshness pass, P1)
- P1 unchanged (rank 16). Found Caliptra 2.1 (Oct 2025): no memory integrity, but its OCP L.O.C.K. storage-key management with attested secure erase is an open precedent for ST4+ST5 (noted, no re-score). See round285/318-FRESH-P1.md.

## Round 286 (freshness pass, AUD2)
- No dated 2026 smart-amp news. AUD2 unchanged at rank 17. See round286/319-FRESH-AUD2.md.

## Round 287 (freshness pass, C10)
- No GenX320 successor or laptop/phone design win found (2026 product briefs still GenX320). C10 unchanged at rank 18. See round287/320-FRESH-C10.md.

## Round 288 (freshness pass, CAM3-4)
- APV still Samsung/Android-led (S26 Ultra first, Jul 2026 update); no PC APV encoder yet. CAM3-4 unchanged at rank 19. See round288/321-FRESH-CAM3.md.

## Round 289 (freshness pass ST3; ranks 11-20 summary)
- ST3: Microsoft's adaptive hibernate shipped Nov 2026 (OEM hibernate timeout still honoured; Windows "Standby Reserve" setting retired, so ST3 should say "hibernate energy reserve"). No re-score.
- Freshness pass ranks 11-20 complete: no re-scores, top 10 unchanged. See round289/323-FRESH-11-20-SUMMARY.md.

## Round 290 (freshness pass, P2)
- Microsoft's Nov 2026 Hello update adds UX changes only; ESS still matches in VBS, not on an NPU. P2 unchanged at rank 21. See round290/324-FRESH-P2.md.

## Round 291 (freshness pass, PH2)
- Samsung UFS 5.0 enters mass production Q4 2026 (10.8 GB/s, up to 1 TB), so parts exist for V1's Atom UFS 5.0. Inline hashing stays host-side. PH2 unchanged at rank 22. See round291/325-FRESH-PH2.md.

## Round 292 (freshness pass, PH3+TH3)
- Only patents found; newly cited: skin-material touch-temperature design (US 10,152,099) and user-activity thermal limits (US 11,360,528 / 11,966,268). On a sapphire skin the activity-aware limit is the main tool. Unchanged at rank 23. See round292/326-FRESH-PH3.md.

- r293 (327-FRESH-ST1b): DirectStorage 1.4 + GACL 1.2 final (1 Dec 2026); kept decoder already covers BC7; no vendor fixed-function Zstd; ST1b unchanged at rank 24.

- r294 (328-FRESH-D4): Intel SmartHDR (ex-SmartPower HDR, Samsung) ships on Panther Lake vPro, ~20-22% panel saving, global per-frame; Intel+BOE Multi-Frequency Display is spatial refresh, not luminance. D4 unchanged at rank 25; SmartHDR-class global stage noted as a zero-area companion.

- r295 (329-FRESH-B5): no new iSIM consumer device; GSMA May 2026 eSIM figures unchanged from r230. B5 unchanged at rank 26.

- r296 (330-FRESH-C9): **C9=W1 dropped as already kept**: the approved 14A-E roster item S1 puts Wi-Fi 8 (802.11bn) on the Killer S1 (tech-roster.md l.117; README l.470). Earlier passes missed it. Ranks 28+ move up one; top 10 and live count (53) unchanged. tile-tech W1 is covered too; W2-W4 are not.

- r297 (331-FRESH-R1): not kept anywhere; 3GPP Rel-19 LP-WUS (low-power paging receiver) cuts idle listening and stacks with R1's fewer tails. R1 unchanged, now rank 27.

- r298 (332-FRESH-PH1Z): Francis's kept Heat-Aware Refresh Ladder (IGZO/Kache, Dec 16) means PH1-Z's ZAM TCSR half is now an extension of a kept mechanism; periphery gating stays new. No re-score; rank 28.

- r299 (333-FRESH-C1): kept XMX5 paged FP4 KV still has no eviction/tier placement; NVIDIA Dynamo + LMCache show multi-tier KV policy in software. New link: dirty KV pages must respect the kept Heat-Aware Refresh Ladder. No re-score; rank 29.

- r300 (334-FRESH-XB4, 335 summary): XB4 unchanged (multispectral phone sensors still auxiliary). Ranks 21-30 pass done: 1 drop (C9, already kept), 1 re-frame (PH1-Z), 9 unchanged; top 10 unchanged. Next: kept-decision sweep over ranks 31-53 against Francis's Dec 16 post-lock decisions.

- r301 (336-KEPT-SWEEP-31-53): kept-decision sweep over value ranks 31-58. No drops. A8 cost 4.0->2.0 (approved 14A-E roster already puts 56G Ethernet and 224G Ultra Ethernet SerDes PHYs on the I/O tile); C4 partly covered (CXL 3.0 PHY kept). Top 10 unchanged.

- r302 (337-KEPT-SWEEP-1-30): kept-decision sweep over ranks 1-20 (21-30 done in r290-r300). No new drops or re-scores; kept overlaps (TH2, TH1, DBG1, A3+MF1) were already reconciled. Full sweep total: C9 dropped, PH1-Z re-framed, A8 re-scored, C4 partial. Top 10 unchanged.

- r303 (338-PLAN-AND-V2-WATCH): v2-docs moved ebd39b4 -> e408aaa. New kept: external DRAM controller fixed on every SKU, up to 2 TB (Francis Dec 16 23:15 PH); Frame-Time Lanes; FP4 headline. New memory V2 notes doc (notes only). No re-scores; ST3 reach flagged (3 -> 4 would enter the top 10, held as a judgment call). Next: freshness ranks 31-40 with a v2-docs watch each block.

- r304 (339-FRESH-XB1): no new v2-docs commits. XB1 unchanged at rank 31: foveated transport has demos and patents but nothing carries RGBMCY or skip-scan; still extends the kept display-tile late-warp.

- r305 (340-FRESH-PW3): PW3+PW4 unchanged at rank 32. Laptop bypass is still a scattered, user-requested OEM feature; nothing forecasts load or shares a skin budget with charging.

- r306 (341-FRESH-B6): B6=AUD3 unchanged at rank 33. Razer Dynamic Haptics (Mar 2026) mixes authored effects with real-time audio-to-haptics in host software; B6's case stays sample-locked sync at DSP power.

- r307 (342-FRESH-P3): P3 unchanged at rank 34. AMD XDNA already partitions its NPU array by columns (6-16 contexts), decided by a host driver solver; P3's new part narrows to HWTD making that call in hardware.

- r308 (343-FRESH-H1): H1 unchanged at rank 35. New counter-direction paper RoMe (SNU + Meta, Dec 2025) argues whole-row access for LLM decode (+12.5% channels, energy only 0.7-1.9% lower). Proposed refinement: MC picks row grain per request (sectored for random traffic, full-row for AI streams).

- r309 (344-FRESH-PW1): PW1 unchanged at rank 36. No USB PD revision above 240 W; EU laptop USB-C rule (28 Apr 2026) widens the EPR charger pool but adds no aggregation precedent.

- r310 (345-FRESH-B4): B4 unchanged at rank 37. Not on the approved 14A-E roster (only Wi-Fi/BT front end + Wi-Fi 8). 802.15.4ab approval still unconfirmed; sibling 4ac went to RevCom Apr 2026.

- r311 (346-FRESH-PH1): PH1 unchanged at rank 38. Kept "idle <1 W" is ~100x above PH1's standby target, so not covered. Rel-19 LP-WUS (from r297) targets PH1's biggest line (modem DRX); the S1 LP-WUS question now covers R1 and PH1.

- r312 (347-FRESH-R2): R2 unchanged at rank 39 (no MLO power-save on the kept roster). Correction: roster S4 "10GbE on the I/O tile" is kept, so A8 impact 1.7->1.0 (only RDMA + 1588 remain). Roster S5 "6G-ready RF front end" is a kept wording-only version of withdrawn X6.

- r313 (348-FRESH-DSP3, 349 roster read + 31-40 summary): DSP3 unchanged at rank 40 (must be Puretone-safe: per-primary LUTs). Full line-by-line read of the 14A-E roster found nothing beyond C9 and A8; A2 partly touched by a proposed GNA ADC (no re-score). Ranks 31-40 pass done; top 10 unchanged.

- r314 (350-FRANCIS-DECISIONS-READ): full line-by-line read of FRANCIS-DECISIONS.md (165 lines). No new drops or re-scores; keyword sweeps confirmed. Note: MF4's RMA black box could also log service swaps of the kept replaceable regulator and light tiles.

- r315 (351-NODE-DECISIONS-READ): full read of 06E DECISIONS.md + 04A DECISIONS-LOG.md. No changes. Supports: PH1 (06E retention flops <1 µW per island), PW5+PH5 (10 GHz V8 burst, staggered tier wake). Francis dropped tier spares; no row depends on them.

- r316 (352-FOVEROS-14AE-SECURITY-READ): full read of FOveros/14A-E decisions and all four SECURITY.md files. None of P1, P2, ST4+ST5, B5 duplicates a costed "awaiting Francis" item. FOveros link encryption is adjacent to P1 (in flight vs at rest; shared PSM keys). No re-scores.

- r317 (353-ELEMENTALIST-KEPT-READ): Kept Elementalist lines read in context. D2 impact 0.3->0.2 (kept "lossless compression on every memory path" covers most of it). Supports: A7 (kept direct input path to the display-tile warp), ST1b (Druid copy needs only the ~100 GB/s storage path). Top 10 unchanged.

- r318 (354-SWEEP-COMPLETE): kept-decision sweep r296-r317 closed. Changes: C9 dropped; A8 re-scored twice; D2 trimmed; PH1-Z re-framed; H1 refined; ST3 flagged; LP-WUS question (R1+PH1); P1 and MF4 notes. Top 10 and live count (53) unchanged. Brief files at cap, so read 354 alongside HANDOFF.

- r319 (355-FRESH-CAM1): CAM1 unchanged at rank 41. MIPI CSI-2 v4.2 (Q4 2025) appears to add event-sensing payloads, so C10's event sensor could share CAM1's CSI-2 PHY: one shared PHY for CAM1 + DSP1 + C10 strengthens node-lock question 4a.

- r320 (C5=Z3, rank 42): SK hynix (Dec 2026) and Samsung aHBM/zHBM (Hot Chips 2026) both put MAC/PE logic in the HBM base die, so C5 is now well grounded. Trade-off: heat caps compute-under-DRAM stacks (~4-high for zHBM), so C5 stays a low-power decode engine. No re-score. round320/356-FRESH-C5.md

- r321 (A5 DLB in HWTD, rank 43): V2 keeps director-core HWTD but has no DLB decision, so A5 stays an extension. DLB still current on Xeon 6; no client chip has a hardware queue manager. Trade-off: queue SRAM grows the 6.8 mm2 always-on TD tile. No re-score. round321/357-FRESH-A5.md

- r322 (A7 XR pose unit, rank 44): V2 keeps late-warp + slice warp but no pose source, so A7 stays the extension that feeds them. Qualcomm Snapdragon Reality Elite (Jun 2026) is the current XR reference. Trade-off: only pays off when Eventide drives the headset directly; must share the always-on sensor path. No re-score. round322/358-FRESH-A7.md

- r323 (CAM5 night-video denoise, rank 45): no V2 camera-denoise decision (V2 denoisers are GPU RT ones). Chips&Media + Visionary.ai AI-ISP (CES 2026) supports putting it in the IPU rather than the LPNPU. No re-score. round323/359-FRESH-CAM5.md

- r324 (R1-R7 RAS bundle, rank 46): still only poison containment + chipkill-class ZAM ECC are new (rest kept). arXiv 2512.18152 (strong ECC for HBM in inference) and HBM4 RAS/telemetry ground them. Trade-off: strong ZAM codes must be "fast-path detect, slow-path correct" to meet the no-performance-cost rule. No re-score. round324/360-FRESH-R1-R7.md

- r325 (C7 MRAM retention, rank 47): NV flops are kept for 06E only, so 04A/14A-E still lack a non-volatile retention path. Samsung 8 nm and 5 nm eMRAM (2026) ground a 14A-E-side MRAM vault. Trade-off: keep 04A's process untouched; save/restore over FOveros on deep sleep. No re-score. round325/361-FRESH-C7.md

- r326 (C4=IO3 CXL dock memory, rank 48): kept 64G PHY already carries CXL 3.0; C4 adds only the dock Type-3 capacity tier. CXL 4.0 (128 GT/s, Nov 2025) is an upgrade path that would need a roster change. v2-docs moved to be33821 (Elementalist SKU pass, GPU naming only). No re-score. round326/362-FRESH-C4.md

- r327 (H2 LPDDR6-PIM in MC, rank 49): JEDEC LPDDR6-PIM still "nearing completion" (Apr and Jun 2026); no publication found. H2 = external-RAM counterpart of C5 on the kept third controller. Trade-off: only Atom/i500-class SKUs gain, and only with PIM parts fitted. v2-docs: Elementalist V2 LOCKED (4317751). No re-score. round327/363-FRESH-H2.md

- r328 (A4+PW2 48 V GaN input, rank 50): the kept per-island regulators are "fed from a higher-voltage low-current rail" without naming it; A4+PW2 is that stage. 2026 GaN chains (Navitas/NVIDIA 800 V->6 V, Innoscience, onsemi, Infineon vertical modules) ground it. Trade-off: only pays off at 2 kW docked. v2-docs f6a274c (GPU hero line). No re-score. round328/364-FRESH-A4-PW2.md

- r329 (XB2 display-stream AV2, rank 51): AV2 1.0 is out and hardware decoders exist (Chips&Media, Allegro), but still no AV2 hardware encoder IP. XB2 (panel-link encode at 870-1,200 Hz) stays low confidence; DSC-class compression is the lower-latency alternative. v2-docs moved to b0c9d49 (CPU-core V2 notes only). No re-score. round329/365-FRESH-XB2.md

- r330 (P4 UCIe partner port, rank 52): UCIe 4.0 (Nov 12 2026) adds system-level integration and memory chiplets; if partner chiplets are ever wanted, target 4.0 while keeping the approved 1.1 48G link. Trade-off: electrical PHY + shoreline on the photonic base for outside parts only. v2-docs feab9f1 (Lunar Eclipse proposals). No re-score. round330/366-FRESH-P4.md
