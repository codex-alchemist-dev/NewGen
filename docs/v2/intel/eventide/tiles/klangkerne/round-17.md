# Klangkerne V2 · Round 17: family audit after the Dec 18 rejection (Dec 18 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: everything here is **Proposed**. The earlier report and deck were rejected by Francis on Dec 18 (relayed by the coordinator), because V2 pitches assumed Atom SKUs use ZAM. This round audits every family assumption in the Klangkerne notes against the V1 SKU model and SKU pages, and fixes each affected figure.

---

## 1. V1 facts, per family (source: `scripts/eventide-sku-model.js` and the generated SKU pages on main)

| Family | Memory | Kache Kore (bLLC) | NPUs | Camera (IPU) | LP Island | SoRT clusters |
|---|---|---|---|---|---|---|
| **Core 500 (C)** | ZAM only (32–72 GB) | yes, 0.5–3 GB | HNPU + LPNPU | **no** ("C has no camera pipeline") | yes | 1 |
| **Core i500 (I)** | DDR6 only, **no ZAM** ("Core i500 uses classic DDR, no ZAM") | yes, 1–4 GB | **none** ("Core i500 disables HNPU + LPNPU") | yes | **no** | 2 |
| **Core Ultra 500 (U)** | ZAM + DDR6 | yes, 2–4 GB | HNPU + LPNPU | yes | yes | 2 |
| **Core Xeon 500 (X)** | ZAM + DDR6 | yes, 3–4 GB | HNPU + LPNPU | yes | yes | 4 |
| **Atom 500 (A), Atom Ultra 500 (P)** | **LPDDR6X only, no ZAM, no DDR6.** A9-593U page: "Up to 24 GB on-package LPDDR6X (no ZAM, no DDR6)". | **none** ("phone die is too small to host the bLLC interposer"; page: L4/bLLC "0 GB") | **LPNPU only** (no HNPU) | yes | yes | 2 |

GNA, HWTD and Klangkerne itself are on every family. V1's Klangkerne section does not scale by tier.

---

## 2. What the earlier notes assumed, and the fix

| # | Earlier assumption (round) | What is wrong | Fix (Proposed) |
|---|---|---|---|
| F1 | Horizon Tail delay lines "in ZAM", and "ZAM provides about 31 MB/s for the delay lines on **Atom, where ZAM exists**" (14) | Atom has no ZAM and no Kache | Atom: the first ≈8 zones' lines sit in Klang Core memory (≈230 KB), the rest in LPDDR6X. Core i500: Kache. Core 500/Ultra/Xeon: ZAM. Cost in §3. |
| F2 | Deep-cut wake reloads code "from ZAM", with ZAM refill energy 1.2 pJ/bit and a 0.08 s break-even (11) | Atom has no ZAM; Core i500 has no ZAM | Reload from the family's own memory. Break-even becomes ≈0.2–0.3 s on Atom and ≈0.6–0.8 s on Core i500 (§3). Retention stays the default, so nothing else changes. |
| F3 | HRTF sets and transducer profiles load "from ZAM in under 0.2 ms" (V1 Hallraum text; inherited.md "ZAM is one unified pool reached by every client") | True only on Core 500, Core Ultra and Xeon | Atom loads from LPDDR6X and Core i500 from DDR6 (via Kache). 1.1 MB at ≥50 GB/s is ≤0.03 ms, so V1's "under 0.2 ms" holds on every family. Only the word "ZAM" is family-specific. V1 conflict #18 is widened to Atom. |
| F4 | SoRT's .ablx proxy is read "from bLLC" by K8 Room Fit and K13 (1); V1: .ablx "lives in shared bLLC" | Atom has no bLLC | Atom: .ablx lives in LPDDR6X and K8/K13 read it there. New V1 conflict **#20**. Where .ablx lives on Atom is SoRT/Sonoral's call; this note only records Klangkerne's read path. |
| F5 | Ear Fit's model fit "runs once on the **HNPU**" (7) | Atom has no HNPU; Core i500 has no NPU at all | The fit runs on the HNPU (Core 500, Ultra, Xeon), the **LPNPU** (Atom, Atom Ultra) or the **Klang Cores** (Core i500). It is a one-time fit, so the only cost is a few seconds longer on i500 (estimate). |
| F6 | Room Fit's least-squares fit "on a Klang Core or the LPNPU" (1) | Core i500 has no LPNPU | Klang Core on every family; LPNPU optional where present. |
| F7 | Proactive wake "from LPNPU predictions" (11, quoting V1 TD) | Core i500 has no LPNPU | On i500, HWTD uses retention entry with no predicted wake; the 2–5 µs wake still holds because instruction memory is retained by default. |
| F8 | Sweet Spot Follow (K7) and Ear Fit (K17) take head position from the camera | Core 500 has no IPU | On Core 500 these features need a USB camera processed on the CPU, or they fall back: K7 to a fixed sweet spot, K17 to V1's photogrammetry delta alone. HWTD exposes them only where a pose source exists. |
| F9 | Ear Fit says "laptop speakers" (7) | Atom is a phone | "the device's own speakers" (laptop or phone). |
| F10 | v1-conflicts #6: "2 [SoRT clusters] on laptop class" | Imprecise | 2 clusters on Core i500, Core Ultra, Atom and Atom Ultra; 1 on Core 500; 4 on Xeon. |
| F11 | Long-IR partitions (K4, K8) "streamed from ZAM (DDR on Core i500)" (1, 3) | Atom missing | Atom streams them from LPDDR6X. Cost in §3. |
| F12 | Tier-Invariant sizing "on Atom (the lowest tier)": 197k / 303k paths; joint table "Atom 9.9 mW (T7)" | SoRT-thread figures (formerly relayed via Sonoral). If the model put Atom IR history in ZAM, they move. | **Resolved by the SoRT thread (SoRT round 9, PR 770):** Atom ≈660k paths per die (lane cap), lowest tier now Core 500 (≈800k), K = 1 to ≈400k, K = 2 to ≈616k; Atom SoRT ≈4.1 mW on the reference scene (3.9–4.9) replaces 9.9 mW. Klangkerne's swap rule (K from the scene record, overrun keeps the old IR) does not depend on memory type. |

No other Klangkerne figure depends on ZAM, Kache or an NPU. The analog output, latency (Stream profile, Late Pose), Tiefton/K19, K15, K16, K18, K20–K24 and reliability rounds use only on-tile resources.

---

## 3. Re-computed figures (estimates)

Memory access energy: ZAM ≈1.2 pJ/bit (Druid round 3). LPDDR6X on the Atom package ≈3–4 pJ/bit and DDR6 ≈8–12 pJ/bit (estimates, by analogy with LPDDR5X and DDR5 system figures). Kache SRAM/IGZO is below ZAM.

| Item | Core 500 / Ultra / Xeon (ZAM) | Atom / Atom Ultra (LPDDR6X) | Core i500 (DDR6 + Kache) |
|---|---|---|---|
| Horizon Tail delay lines at 64 zones × 4 listeners (31 MB/s) | ≈0.3 mW → total ≈3.5 mW | first 8 zones in core memory, 56 in LPDDR6X: ≈0.65–0.9 mW → total **≈3.9–4.1 mW** | in Kache: ≤0.3 mW → total ≈3.5 mW |
| Horizon Tail, typical scene (8–16 far zones) | ≈1–2 mW | ≈1–2 mW (8 zones fit in core memory; 16 zones add ≈0.1 mW) | ≈1–2 mW |
| Deep-cut refill (≈2.1 Mbit) and break-even against the 0.03 mW retention cost | ≈2.5 µJ, ≈0.08 s | ≈6–8 µJ, **≈0.2–0.3 s** | ≈17–25 µJ (DDR6) or less from Kache, **≈0.6–0.8 s** worst |
| Deep-cut wake at a 10 GB/s share | ≈30 µs | ≈30 µs | ≈30 µs |
| HRTF set load (1.1 MB) | <0.2 ms (V1) | ≤0.03 ms at ≥50 GB/s | ≤0.03 ms |
| Long-IR partition streaming, per channel (few MB/s) | ≈0.03 mW | ≈0.1 mW | ≈0.2 mW from DDR6, less from Kache |

**Phone-class note (Atom):** the headline playback figure (K22 Trickle, ≈1.2–1.3 mW on headphones) reads only ≈288 KB/s of PCM. At 4 pJ/bit that is ≈0.01 mW, so Trickle holds on Atom. Atom is where Trickle matters most.

---

## 4. Rules added
- Never name a memory or NPU in a Klangkerne figure without saying which families have it. Default wording: "the family's main memory (ZAM, LPDDR6X or DDR6)".
- Read the SKU model's `hasZam / hasKacheKore / hasHnpu / hasNpu / hasIpu / hasLpIsland` lines before any per-family claim. Note that `hasZam` in the model code returns true for Atom, but the model's own comments and every rendered Atom page say "no ZAM". The pages and comments are V1's stated product, and Francis confirmed it on Dec 18.

**V1 restored (Dec 18, V1 audit):** V1 ray budgets apply (Sonoral and every SKU page): Core 500 ×1 cluster, 6,144 ray-paths per 128-sample block, 64 sources; Atom, Atom Ultra, Core i500 and Core Ultra ×2, 12,288, 128; Xeon ×4, 24,576, 256. The earlier V2 path counts are withdrawn. V1's 8 octave bands apply everywhere ("8-octave-band payload per ray", "64 × 8 bands × 16-bit", ".ablx … eight 8-bit values", `ACX_BANDS_OCTAVE_8`); the 16-band adoption in round 18 is withdrawn.
