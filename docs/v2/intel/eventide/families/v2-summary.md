> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

> **REJECTED pitch (Francis, Dec 18).** Francis rejected the V2 pitches because several assumed Atom parts use ZAM. This summary and the first report deck are kept for history only. The corrected report is [V2-REPORT-R2.md](V2-REPORT-R2.md), after a V1 SKU-page audit (IDLE-LEDGER round 3k).

# Eventide hub and families V2 · Summary for review (rounds 1–4h, Dec 18 2026)

Status: **every item here is Proposed.** Nothing is kept until Francis decides. This file only gathers what rounds 1–4f already contain, with figures and where to find them. It is not a page plan. Each figure's basis and tag (`F` Francis, `C` coordinator, `U` unchecked tile figure, `A` estimate) are in the file named.

Scope: the Intel/Eventide hub and the six families (Atom 500, Atom Ultra 500, Core 500, Core i500, Core Ultra 500, Core Xeon 500). The SKU tree waits until every tile is locked (Francis). The V1 family names are kept for now; the naming question is with Francis.

**Final V2 report (slide deck):** https://claude.ai/artifact/CgdL9K7ek6BoUqjPvktBZf. It has 15 slides covering idle, battery life itemised, the families, the defaults and Francis's two levers.

## 1. Headline figures (V1 against V2 proposed)

| Spec | V1 | V2 proposed | File |
|---|---|---|---|
| Kache Kore | "4 GB bLLC" (hub); SKU model 0.5–4 GB | Core 500 2–12, Core i500 4–12, Core Ultra 8–12, Xeon X7 12, X9 16 GB; Atom none (**Francis, decided**) | families.md, eventide.md |
| L3 | "12 MB / tile · 48 MB total" vs hub "96MB" | 24 MB per Compute Tile, X9 96 MB (**Francis**) | eventide.md |
| Director cores | — | Atom 1, X9 about 8 (**Francis**); others open | families.md |
| Core Ultra GPU | "Up to ×1 Arc® Elementalist E1080 (X-suffix only)" | an Elementalist on every part (E310 to E1080), Druid on HK/HX only (**Francis direction**) | core-ultra-500.md |
| Chip idle | "<1 W" rule (Francis) | **deep idle 4.6–13.0 mW at 40 °C** on every family, radios and security included (before the tile pushes: 63–184 mW) | IDLE-LEDGER.md rounds 3h, 3j |
| Chip idle at 85 °C | — | **4.7–13.8 mW on every family**, with ZAM M1 (IGZO access cell, **adopted by Francis Dec 18**). Before M1: X7 / X9 27 / 29 mW (hot ZAM refresh); Cold Park (round 3i, 17 / 20 mW) is kept only as a fallback | IDLE-LEDGER.md rounds 3h–3j |
| Desktop, 2D Kanvas vs Druid cut per frame | — | 8 h day 4K 0.10 vs 0.43 Wh (4.5×), 16K 1.12 vs 7.69 Wh (6.9×); page load 10.7 vs 29.1 mJ | ROUND-2-ROLLUP.md |
| Chip power, browse / 4K video / call (U7) | LPE "sustained operational envelope" covers all three | **57 / 143 / 131 mW** with no V1 change (video with the Kache ring and Media's M1+M4; call with Media round 8's 19.8 mW call path). With the Francis option M2: video 114 mW | ACTIVE-LEDGER.md |
| Battery life, 16" on 70 Wh | — | **111 h browse, 106 h 4K video, 87 h call** (no V1 change; panel = Display round 10 rows, refresh on demand, 200 nits; whole laptop 0.63–0.80 W) | ACTIVE-LEDGER.md round 4i |
| Battery life, 14" on 99 Wh | — | **191 h browse, 174 h 4K video, 143 h call** (whole laptop 0.52–0.70 W) | ACTIVE-LEDGER.md round 4i |
| "Phone battery life" headline | Francis headline | holds at 2.3–5.0× a flagship phone's ~38 h of video | ACTIVE-LEDGER.md |

## 2. Idle ledger, per family

Display at 0 Hz, every V1 always-on feature kept (CSME active, Wake on Wi-Fi, SONAR, wake-on-voice, presence). Druid off (Francis ruling).

| Family (top part) | Today, 40 °C | Stretch, 40 °C | **Deep, 40 °C (M1)** | Deep, 85 °C (M1) | Deep, 85 °C, fallback silicon cell |
|---|---|---|---|---|---|
| Core 500 (C9) | 112 mW | 24 mW | **6.2 mW** | 6.6 mW | 8.6 mW |
| Core i500 (I9) | 102 mW | 19 mW | **4.6 mW** | 5.0 mW | 5.0 mW |
| Core Ultra 500 (U7) | 124 mW | 26 mW | **8.5 mW** | 8.9 mW | 12.8 mW |
| Core Ultra 500 (U9) | 134 mW | 28 mW | **10.1 mW** | 10.6 mW | 14.4 mW |
| Core Xeon 500 (X7) | 137 mW | 29 mW | **10.5 mW** | 11.0 mW | 26.5 mW |
| Core Xeon 500 (X9) | 184 mW | 43 mW | **13.0 mW** | 13.8 mW | 29.2 mW |
| Atom 500 (A9) | 63 mW | 22 mW | **4.6 mW** | 4.7 mW | 4.7 mW |
| Atom Ultra 500 (P9 DX) | 94 mW | 34 mW | **4.8 mW** | 4.9 mW | 4.9 mW |

What the stretch shrinks:
- Unplugged TB6 ports are cut: 40 → 1 mW.
- Wi-Fi uses Target Wake Time: 25 → 8 mW per chip.
- SONAR's scan rate is held low: 15 → 4 mW per chip.
- CSME runs on the 0.2 V floor: 15 → 6 mW.
- Kache follows its retention ladder (`Kache RETENTION r2`, accepted by the coordinator).
- ZAM sits at its stretch floor (ZAM r4/r6/r7).
- 2D Kanvas keeps only a 0.26 mW retained part (r13).
- LPNPU Sentinel: about 22 µW.
- HWTD root: 0.08–0.26 mW (TD r4).

Deep idle (round 3h) then takes the radio and security floors from their own tile rounds:
- Killer chip 1, with SONAR inside it, ≤1.5 mW; chip 2 power-cut (Killer r4).
- PSM ≤0.5 mW (PSM r4).
- Klangkerne ≈0.2 mW (K23).

Round 3j folds in ZAM M1 (Francis adopted it Dec 18): refresh shrinks to a guard band, so ZAM idle is floor plus scrub and nearly flat with temperature.

The 43 mW X9 figure seen elsewhere is the round 3g stretch; the new-pages "static page" sum (X9 12–46 mW) adds up four blocks only. Deep idle is the current figure.

## 3. Active use, U7 laptop (rounds 4h–4i, no V1 change)

| Use | Chip | Whole laptop, 16" 70 Wh | Biggest chip lines |
|---|---|---|---|
| Browse, 4K at 120 Hz | 57 mW | 630 mW → 111 h | Arctic Wolf 22.5, ZAM 9.6, 2D Kanvas 8.3, base 7.1, Display 5, Wi-Fi 4.7 |
| 4K60 video, Kache ring | 143 mW | 659 mW → 106 h | MFX decode 93 (M1), Arctic Wolf 12, Display 10, base 7.1, 2D Kanvas 6.1, references 5.7 |
| 1080p30 video call | 131 mW | 802 mW → 87 h | Arctic Wolf 60, call path 19.8, MFX 11.6, 2D Kanvas 10, Wi-Fi 8.4, Display 8 |

The panel takes 54–75% of the battery draw in every case; the chip takes 9–22%. Full itemisation: ACTIVE-LEDGER.md section 2c. Round 4i (section 2d) ties the panel to Display V2's round 10 rows: browse and call use the 4K office row (0.47 W on 16", refresh on demand, 200 nits), video uses the 24 fps row (0.40 W, 300 nits), and each row's refresh part is swapped for the use's own frame rate (refresh is only 1–5% of the panel). Brightness is the big lever: browse on 16"/70 Wh is 178 h at 100 nits, 111 h at 200 nits and 71 h at 350 nits. No GPU runs in any of the three uses.

## 4. Files

| File | What it holds |
|---|---|
| `../eventide.md` | Hub: V1 framing, 9 V1 conflicts, V2 roll-up |
| `families.md` + six family files | V1 framing per family, tier table, Kache/L3/director roll-up, open items |
| `ROUND-2-ROLLUP.md` | Tile-to-family matrix, performance, area; every figure tagged |
| `IDLE-LEDGER.md` + `idle_ledger.py` | Idle per block with wake latency, ≤0.1 W stretch, retention options per MB, X9 at 85 °C itemised |
| `ACTIVE-LEDGER.md` + `active_ledger.py` | Browse, video and call per part; every system line; runtimes for 16"/14" × 70/99 Wh; the whole laptop itemised (2c) |
| `DEFAULTS.md` | The defaults taken on the 16 open non-node questions |

## 5. For Francis (morning list; none of these stops work)

A working default has been taken on every item: see [DEFAULTS.md](DEFAULTS.md). Francis confirms or flips each one.

| # | Question | Working default |
|---|---|---|
| 1 | Atom / Atom Ultra ZAM | V1 fact: none (LPDDR6X on-package, no Kache) |
| 2 | Core 500 "2 Cores"; Atom Ultra P7 | two core types, 4–9 cores; P7 10 cores (SKU pages, round 3k) |
| 3 | LPNPU TOPS on Core Ultra | SKU pages: 20 / 24 / 28 / 32 (round 3k) |
| 4 | Director cores | 1 / 1 / 1 / 2 / 2 / 4 / 8 (Atom, Atom Ultra, Core 500, i500, Ultra, X7, X9) |
| 5 | LP Island L3 | 8 MB (V1) |
| 6 | Core 500 ZAM bandwidth | two stacks, about 10.5 TB/s |
| 7 | 2D Kanvas cores; Q5 | one core; Q5 yes |
| 8 | Atom package | smaller tile set |
| 9 | i500 HX | tier's Druid, as the SKU pages (round 3k) |
| 10 | i500 SONAR | Killer DSP pre-filter + GNA |
| 11 | IPU "0.3 W (standby)" | kept as camera-armed standby; cut when closed |
| 12 | Family names | V1 names |
| 13 | ZAM floor | stretch 0.81 mW/stack, rated 2.5 shown |
| 14 | MFX M2 (V1 8K120 peak 1.0 → 0.48 W) | not taken |

## 6. Still to fold in

- A measured CPU duty trace. None usable was found in public sources.
- Battery sizes per family.
- Klangkerne, Killer wake energy and Trickle are now folded in (round 4h).

## 7. Self-audit (Dec 17, after round 4f)

Every quoted V1 string in the hub and family files was checked against the V1 page text on main. Stale figures were brought up to the latest merged tile docs.
- V1 quote fixed: the Core Ultra GPU line is "Up to ×1 Arc® Elementalist E1080 (X-suffix only)". A paraphrase of the Atom BLAS conflict is no longer shown as a quote. IPU's V1 wording is "0.3 W (standby)" (IPU tile page, checked).
- LPNPU: the old "standby under 50 mW" is replaced by the Sentinel core at about 22 µW (NPU summary). V1's "<0.3W Idle" is quoted for the tile. Hub, Atom, Atom Ultra and Core 500 files.
- HNPU: Core Ultra's 8B decode is now about 665–745 tok/s (stretch about 2,000), replacing round 1's 25–100 tok/s.
- Hub: MFX 4K60 at about 93 mW (M1) and Display's 0.40 / 0.47 W panel figures are added beside V1's 1.0 W 8K120 line.
- Atom Ultra radio: the TWT stretch figure (≤8 mW per chip) is added.
- ACTIVE-LEDGER: the section 1 headings and the round 4e table now point to section 2a. The "Read" notes carry the round 4f hours, and the old "no panel figure yet" line is gone.
- No speculative or target labels, no "envelope gated" wording, and no always-on Druid were found.

## PRs (all merged into v2-docs)

504, 528, 532 (rounds 1–2); 556, 561, 572, 582, 589, 595, 629 (idle rounds 3–3g); 608, 616, 623, 629, 637 (active rounds 4–4e); 656 (round 4f); 670 (self-audit); 681 (round 4g); rounds 3h/4h and defaults in the Dec 18 PR.
