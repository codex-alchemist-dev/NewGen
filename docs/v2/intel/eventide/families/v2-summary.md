# Eventide hub and families V2 · Summary for review (rounds 1–4g, Dec 17 2026)

Status: **every item here is Proposed.** Nothing is kept until Francis decides. This file only gathers what rounds 1–4f already contain, with figures and where to find them. It is not a page plan. Each figure's basis and tag (`F` Francis, `C` coordinator, `U` unchecked tile figure, `A` estimate) are in the file named.

Scope: the Intel/Eventide hub and the six families (Atom 500, Atom Ultra 500, Core 500, Core i500, Core Ultra 500, Core Xeon 500). The SKU tree waits until every tile is locked (Francis). The V1 family names are kept for now; the naming question is with Francis.

## 1. Headline figures (V1 against V2 proposed)

| Spec | V1 | V2 proposed | File |
|---|---|---|---|
| Kache Kore | "4 GB bLLC" (hub); SKU model 0.5–4 GB | Core 500 2–12, Core i500 4–12, Core Ultra 8–12, Xeon X7 12, X9 16 GB; Atom none (**Francis, decided**) | families.md, eventide.md |
| L3 | "12 MB / tile · 48 MB total" vs hub "96MB" | 24 MB per Compute Tile, X9 96 MB (**Francis**) | eventide.md |
| Director cores | — | Atom 1, X9 about 8 (**Francis**); others open | families.md |
| Core Ultra GPU | "Up to ×1 Arc® Elementalist E1080 (X-suffix only)" | an Elementalist on every part (E310 to E1080), Druid on HK/HX only (**Francis direction**) | core-ultra-500.md |
| Chip idle | "<1 W" rule (Francis) | today 63–184 mW at 40 °C (Atom 500 to X9) | IDLE-LEDGER.md |
| Chip idle, ≤0.1 W stretch | — | **19–43 mW at 40 °C** on every family; X9 59 mW at 85 °C (76 mW in the first ~1.8 s) | IDLE-LEDGER.md |
| Desktop, 2D Kanvas vs Druid cut per frame | — | 8 h day 4K 0.10 vs 0.43 Wh (4.5×), 16K 1.12 vs 7.69 Wh (6.9×); page load 10.7 vs 29.1 mJ | ROUND-2-ROLLUP.md |
| Chip power, browse / 4K video / call (U7) | LPE "sustained operational envelope" covers all three | **73 / 162 / 146 mW** with no V1 change (video with the Kache ring and Media's M1+M4; call with Media round 8's 19.8 mW call path). With the Francis option M2: video 114 mW | ACTIVE-LEDGER.md |
| Battery life, 16" on 70 Wh | — | **109 h browse, 105 h 4K video, 86 h call** (no V1 change; call with a sourced 82 mW camera) | ACTIVE-LEDGER.md |
| Battery life, 14" on 99 Wh | — | **183 h browse, 172 h 4K video, 139 h call** | ACTIVE-LEDGER.md |
| "Phone battery life" headline | Francis headline | holds at 2.3–4.8× a flagship phone's ~38 h of video | ACTIVE-LEDGER.md |

## 2. Idle ledger, per family

Display at 0 Hz, every V1 always-on feature kept (CSME active, Wake on Wi-Fi, SONAR, wake-on-voice, presence). Druid off (Francis ruling).

| Family (top part) | Today, 40 °C | Stretch, 40 °C | Stretch, 85 °C |
|---|---|---|---|
| Core 500 (C9) | 112 mW | 24 mW | 26 mW |
| Core i500 (I9) | 102 mW | 19 mW | 20 mW |
| Core Ultra 500 (U7) | 124 mW | 26 mW | 30 mW |
| Core Ultra 500 (U9) | 134 mW | 28 mW | 32 mW |
| Core Xeon 500 (X7) | 137 mW | 29 mW | 44 mW |
| Core Xeon 500 (X9) | 184 mW | 43 mW | 59 mW |
| Atom 500 (A9) | 63 mW | 22 mW | 22 mW |
| Atom Ultra 500 (P9 DX) | 94 mW | 34 mW | 35 mW |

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

The biggest items left are radio and security: Killer at 8 mW per chip, PSM at 6 mW, SONAR's front end at 4 mW.

## 3. Active use, U7 laptop (chip)

| Use | Chip | Biggest lines |
|---|---|---|
| Browse, 4K at 120 Hz | 73 mW | Arctic Wolf 22.5 (duty × 0.15 W), base 18.2, ZAM 9.6, Wi-Fi 9.2, 2D Kanvas 8.3 |
| 4K60 video in a window, Kache ring | 162 mW (114 with M2) | MFX decode 93 (M1), base 18.2, Arctic Wolf 12, Wi-Fi 10.9, Display 10, 2D Kanvas 6.1, reference reads 5.7 (M4), frame writes 3 |
| 4K60 video, frames in ZAM | 207 mW (159 with M2) | as above, with reference reads 29 and frame traffic 30 in ZAM |
| 1080p30 video call | 146 mW | Arctic Wolf 60, call path 19.8 (camera link receiver, ISP, segmentation, ROI encode; Media round 8), base 18.2, MFX 12, Wi-Fi 10.9 |

These use Media round 5 (PR 639) with no V1 change. Before it, video was 209 mW and the call 315 mW, and the reference reads (29 mW from ZAM) were missing. Media round 8 (PR 673) then cut the call path to 19.8 mW, and a sourced camera sensor (OmniVision OV02C, 82.2 mW) replaced the assumed 300 mW module. In a call the panel (0.47 W) is now the largest item, then the chip, then the camera. No GPU runs in any of the three uses.

## 4. Files

| File | What it holds |
|---|---|
| `../eventide.md` | Hub: V1 framing, 9 V1 conflicts, V2 roll-up |
| `families.md` + six family files | V1 framing per family, tier table, Kache/L3/director roll-up, open items |
| `ROUND-2-ROLLUP.md` | Tile-to-family matrix, performance, area; every figure tagged |
| `IDLE-LEDGER.md` + `idle_ledger.py` | Idle per block with wake latency, ≤0.1 W stretch, retention options per MB, X9 at 85 °C itemised |
| `ACTIVE-LEDGER.md` + `active_ledger.py` | Browse, video and call per part; every system line; runtimes for 16"/14" × 70/99 Wh |

## 5. For Francis

1. Atom and Atom Ultra: is ZAM present or absent? V1 text and V1 SKU pages disagree.
2. Corrections to the family stats: the Core 500 core count ("2 Cores" vs 4–9) and Atom Ultra P7 (7 vs 10 cores).
3. LPNPU TOPS on the U-line (88 vs the SKU model's 20–32).
4. Director core counts for every family except Atom and X9.
5. LP Island L3 for the 06E families (V1 8 MB).
6. C-series ZAM: two stacks at about 10.5 TB/s, or V1's 5–6 TB/s.
7. 2D Kanvas: core count on non-16K parts (1 or 2), and Q5 (an always-on Kanvas core on 06E).
8. Atom package area: a stacked build or a smaller tile set.
9. Core i500 HX suffix: V1 says HX means "higher end GPU", but i500 has no Elementalist.
10. Core i500 and SONAR: V1 runs SONAR on the LPNPU, but i500's LPNPU is disabled.
11. IPU's V1 "0.3 W (standby)": the ledger counts the IPU as cut whenever the camera is closed.
12. Family names: Core Ultra 500 / Core Xeon 500, or Core U500 / Core X500 (V1 names kept for now).
13. Which ZAM floor the hub uses: stretch 0.81 mW/stack or rated 2.5 mW/stack.
14. MFX M2 (Media round 5): decode lanes built to the 2021 precedent. 4K60 decode drops from 93 to 45 mW and video battery life rises about 9 h (16", 70 Wh), but V1's AV1 8K120 peak changes from 1.0 W to about 0.48 W, so it is a page spec change.

## 6. Still to fold in

- Klangkerne's later figures: idle about 0.2 mW (K23) and Trickle about 1.2–1.3 mW on headphones. The ledgers still use 1.8 mW and 3.2 mW.
- From Killer: E_wake per TWT period and RX energy per bit.
- A measured CPU duty trace. None usable was found in public sources.
- Panel power at higher brightness (Display D44: 0.74 W at 350 nits, 16" office documents).
- Battery sizes per family.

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

504, 528, 532 (rounds 1–2); 556, 561, 572, 582, 589, 595, 629 (idle rounds 3–3g); 608, 616, 623, 629, 637 (active rounds 4–4e); 656 (round 4f); 670 (self-audit); round 4g in this PR.
