# 2D Kanvas V2 (2DKR · Intel 14A-E) — design notes

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): all V2 proposals in this folder are rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". Only decisions Francis picked himself stand (Display tile owns scan-out, Dec 15). See **V1-AUDIT.md** for the verbatim V1 re-read and every place this work missed or contradicted V1.

Working notes from the "Design 2D Kanvas V2" thread (started Dec 17 2026, at Francis's request through Lumen, alongside Druid, Klangkerne and SoRT V2). Document only: technologies, research, decisions, sources. No page plans.

Folder name follows `EVENTIDE-V2-DOC-TREE.md` (`gpu/architecture/2d-kanvas/`).

**Headline (REJECTED, Dec 18; see V2-BASE.md):** under 1 W in every desktop case. Strict worst on measured frames (4 full-screen layers, every tile changing, V1 16384×9600, 96-bit): **0.85 W** with 1 GB of Kache (round 6). Lossless noise floor: **3.3:1** (stress median over 14 real pages).

Status tags: **Kept** (Francis decided) · **Proposed** (awaiting Francis) · **Open** (still being worked). As of Dec 17, nothing in this folder is Kept.

| File | Topic |
|---|---|
| [SUMMARY.md](SUMMARY.md) | **Start here.** Rounds 1–9 consolidated, with figure tables |
| [cross-tile-dependencies.md](cross-tile-dependencies.md) | What 2DKR needs from the Display tile, I/O, panel and Kache |
| [v1-framing.md](v1-framing.md) | V1 2DKanvas page, hub, Thread Director, family, SKU, generator and catalogue text, quoted verbatim |
| [v1-reread.md](v1-reread.md) | Dec 17 re-read: V1 pages read, new V1 lines, V1 check of every proposal |
| [v1-conflicts.md](v1-conflicts.md) | V1-vs-V1, V1-vs-V2-decisions and V1-vs-real-world conflicts, with sources |
| [inherited.md](inherited.md) | What 2DKR inherits from the locked nodes, Elementalist V2, floorplan, overnight research and standing rules |
| [round-1-proposals.md](round-1-proposals.md) | Round 1 proposals K1–K10 with V1 check, precedent, cost and what must come true |
| [round-2-k6-budget.md](round-2-k6-budget.md) | Round 2: time, bandwidth, power and area at K6's targets (script: round-2-calc.py) |
| [round-3-residency.md](round-3-residency.md) | Round 3: V1 Kache vs 16K residency, fallback route, ZAM-backed watts with damage tracking (script: round-3-calc.py) |
| [round-4-full-redraw.md](round-4-full-redraw.md) | Round 4: full redraw at V1 16384×9600 and 96-bit (Puretone-sparse compression, tile skip, Kache) (script: round-4-calc.py) |
| [round-5-colour-heavy.md](round-5-colour-heavy.md) | Round 5: colour-heavy case, levers L1–L3 priced, measurement plan for the compression ratio (script: round-5-calc.py) |
| [round-6-2dkr-native.md](round-6-2dkr-native.md) | Round 6: measured Chromium frames, L5, strict worst without L4, 06E in V1, lineage, native primitives, why no 3D axis (scripts round-6-*.py, data in measure/) |
| [round-7.md](round-7.md) | Round 7: dynamic cost, noise lever L6 (measured), Q5 split in full, text/video/cursor/HDR primitives, desktop-day budget (script: round-7-calc.py) |
| [round-8.md](round-8.md) | Round 8: V1 framing verbatim beside every V2 claim; chip-side input-to-photon for typing, scroll, drag vs Druid composition (script: round-8-calc.py) |
| [round-9.md](round-9.md) | Round 9: tear-free per-tile beam racing; typing 6.0 ms at 120 Hz and 2.34 ms at 1,000 Hz on a scanning panel; race-window price (script: round-9-calc.py) |
| [round-10.md](round-10.md) | Round 10: sparse-strip vector rasteriser, measured glyph-cache hit rates + shaping cost, 3-panel scheduling, accessibility as scaler/LUT ops (script: round-10-calc.py, data measure/glyphs.json.gz) |
| [round-11.md](round-11.md) | Round 11: vector engines 1/2/4 vs area; browser page-load display energy, first byte to final pixel, vs Druid (script: round-11-calc.py) |
| [round-12.md](round-12.md) | Round 12: fair baselines (Druid cut per frame, V1 2DKR, every unit gated by HWTD); desktop day and page load redone; sub-1 ms typing waterfall at 1,000 Hz (script: round-12-calc.py) |
| [round-13.md](round-13.md) | Round 13: speculative echo (measured 98–99.8% right), Event Scan/D25 typing 0.14 ms, retained 0.26 mW, page load 26×, burst gating 16× (scripts round-13-*.py) |
| [round-14.md](round-14.md) | Round 14: hour of 4K YouTube in a window (zero-copy video plane, vs Druid and MPO, Kache decode ring), scroll energy per screen at 1,000 Hz (corrects round 6), Exposé and snap animations, echo correctness at 240 Hz (flagged pairs: 0 errors measured), glyph-miss service vs frame budget, 0.26 mW retention derivation (scripts: round-14-calc.py, round-14-echo-flags.py) |
| [round-15.md](round-15.md) | Round 15: scroll, Exposé and Snap as Display planes (tall Kache surface, per-band origin, MIP scaler), sticky/fixed planes (11 of 16), blend-cost reconciliation, Block Max sideband (script: round-15-calc.py) |
| [round-16.md](round-16.md) | Round 16: panel link correction (never in 2DKR figures), Panel Scroll Store in the TCON (strip-only link, 6.4×), in-pixel IGZO shift rejected, round 15 restated on the 5.6 pJ blend (script: round-16-calc.py) |
| round-17-calc.py | Round 17: desktop day restated with round 13–15 unit models; compositor-only and system ratios (SUMMARY updated) |
| (round 18) | Self-audit: file-status line at the top of every round file, V1 quote fixed in round 8 ("Alpha blend units: 8 parallel"), "predictive echo" added as a name option in SUMMARY (technique name stays "speculative echo"), retired 1 pJ drive figures replaced, ratios labelled compositor only or system |
| [round-19.md](round-19.md) | Round 19: external-monitor desktop day (4K144, 8K60; Compressed Hold, Panel Replay, Hold in Kache, inline DSC). >5× vs Druid on the system path only with Panel Replay (6.4–6.9×) (script: round-19-calc.py) |
| [round-20.md](round-20.md) | Round 20: review challenges (fair video credit vs Druid on a Display plane, panel scroll owned by 2DKR with subpixel text and partial redraw, external ratio on one basis) |
| [round-21.md](round-21.md) | Round 21: video system figure (2DKR floor 0.06 mW, shared-path split, damage-aware video; ~1.1× under HWTD policy, 6.6× whole path), scroll per frame at 120/240/1,000 Hz, typing while scrolling, one basis for 4.8×/4.9× |
| [round-22.md](round-22.md) | Round 22: every figure redone per family (family facts re-checked in round 23) (Atom: LPDDR6X, no ZAM, no Kache; Core i500: DDR6, no LP Island) |
| [V2-BASE.md](V2-BASE.md) | **Current base (Dec 18):** V1 restored, every V1 fact carried, scan-out to Display (Francis) the only change; no proposals |
| [V1-AUDIT.md](V1-AUDIT.md) | Verbatim V1 audit (Dec 18): every V1 fact quoted with its page, every V2 miss or contradiction, and every V1 technology with what V2 does with it |
| [round-23.md](round-23.md) | Round 23: family pages win over the generated SKU pages; Kache per the canonical V2 table (2–16 GB, none on Atom), figures per panel class, Kanvas Cores per family |
| [V2-REPORT-R2.md](V2-REPORT-R2.md) | **Current V2 report (revision 2, per family).** Replaces V2-REPORT.md, rejected by Francis Dec 18 |
| [V2-REPORT.md](V2-REPORT.md) | **The complete V2 report** (Dec 18): architecture, power, latency, cross-tile status, proposed defaults, morning list |
| [open-questions.md](open-questions.md) | Q1–Q8 for the coordinator, each with a recommendation |

Order of work: V1 read → conflicts → round 1 → polish loops on what Francis keeps → 2DKR as a whole (area, power, headline numbers).

Standing rule: HWTD rule (Francis, Dec 17): HWTD schedules every unit independently; any unit can run its own work whenever the OS needs it (e.g. 4 separate E1080s plus a separate Druid on different jobs). V1 behaviour from day 1, never a new item or a role change.

Standing rule (Francis, Dec 17): "Make sure V2 threads first thing to ever does is read V1 and surrounding V1." See v1-reread.md for the pages read and the V1 check of every proposal.

Standing rule (Francis, Dec 17, relayed): "Just follow through with V1 basically. Remember that V2s job is to be more detailed, and if possible, improve. Never change the entire point of a tile." Every proposal carries a purpose check in round-1-proposals.md.

Identity that every V2 item must keep (V1): "Purpose-built 2D silicon. Zero 3D ALUs. Zero shaders. Zero Z-buffers." No proposal here adds a shader, a 3D ALU or a Z-buffer.
