# Kache Kore round 8: family audit against the V1 family pages (PROPOSED)

> **REJECTED (Francis, Dec 18, 11:03 UTC).** Every proposal in this file is rejected. Only Francis's own decisions stand (tiers, central placement, sizes, Heat-Aware Refresh Ladder; see `V1-AUDIT.md` §4). The verbatim V1 audit is `V1-AUDIT.md`.

Status: PROPOSED, Dec 18 2026. Docs only, product voice, no page plan. Francis rejected every current V2 pitch on Dec 18 because many of them assumed that Atom SKUs use ZAM. This round checks every family assumption in the Kache docs against the V1 family pages, which win over the generated SKU pages (Francis, Dec 18). It also re-runs each figure that changes. `kache_round8.py` prints every number here (output in `kache_round8.out`).

Tags: `F` Francis, `C` coordinator, `D` derived in earlier rounds, `A` assumption made here, `V1` the V1 pages.

## 1. What each family has (V1 family pages)

Francis ruled on Dec 18 that the V1 SKU pages were generated and are partly wrong, so where they disagree the **V1 family page wins**. Every fact below comes from the family pages (`Intel/Eventide/Family/*` on main), except the Kache sizes, which come from Francis's Dec 17 card.

| Family | Kache V2 (decided) | Backing memory | NPU | GPU on the Kache fabric |
|---|---|---|---|---|
| Core 500 | 2–12 GB | "Z-Angle Memory (ZAM), on-package, fanless" | "LPNPU AI, 88 TOPS always-on"; "HNPU present in a low-power configuration" | "Arc® Druid low-power iGPU"; "no Elementalist" |
| Core i500 | 4–12 GB | "Conventional DDR6 — no Z-Angle Memory" | "No NPU — HNPU and LPNPU both disabled" | "Arc Druid iGPU only — no Elementalist (F-suffix removes it entirely)" |
| Core Ultra 500 | 8–12 GB | "Z-Angle Memory + optional DDR6 expansion" | "HNPU up to 256 TOPS + LPNPU always-on" | V1: "Up to ×1 Arc® Elementalist E1080 (X-suffix only)" and "Arc® Druid LP iGPU always present". V2: an Elementalist on every Core Ultra part (Francis, Dec 17) |
| Xeon 500 (X7, X9) | 12 / 16 GB | ZAM + DDR6 (hub: "Up to 2 TB") | "HNPU 256 TOPS + LPNPU 88 TOPS" | "Up to 4× Arc® Elementalist E1080"; "Arc® Druid LP iGPU always present" |
| Atom 500, Atom Ultra 500 | **none** | "LPDDR6X primary memory — no ZAM, no DDR6" | LPNPU 88 TOPS only; "No HNPU" | Arc Druid; "no Kache Kore" |

Core i500 also has "No Low Power Island — classic always-on design". Core 500 has "No Compute Tile — LP Island only".

**Atom:** every Kache doc since round 1 has said that Atom has no Kache Kore (SIZES-PROPOSAL, RETENTION §4, README). No Kache figure applies to Atom, and none used ZAM on Atom. That stays.

## 2. Findings

| # | Where | Assumption | Finding | Fix (this round) |
|---|---|---|---|---|
| 1 | RETENTION §3, ROUND6 §2, roster T3 | "Clean lines are dropped, since **ZAM** holds them"; refill and break-even priced at ZAM 1.2 pJ/bit | **Wrong on Core i500**, which has no ZAM; its lines live in DDR6. Also partly wrong on Ultra and Xeon, where pages in the DDR6 expansion are backed by DDR6, not ZAM | T3 now reads "the backing memory holds them". i500 gets DDR6 rows (§3) |
| 2 | ROUND6 §2 | The step-2 timer and the R1/R2 choice come from the "LPNPU idle-time prediction" | **Wrong on Core i500**, which has its LPNPU disabled | On i500 the HWTD director cores (2 per Compute Tile, families DEFAULTS row 5) run the idle predictor |
| 3 | ROUND6 §2 | Wake Warm brings back 1 GB in about 20 µs | True from IGZO, and from ZAM on X9. On i500, lines dropped to DDR6 come back at DDR6 speed | i500: 3.3–4.3 ms per GB from DDR6. Wake Warm on i500 favours route R1 (§3) |
| 4 | ROUND7 §3 | Pinned in every case: "the HNPU 3B pin (1.6 GB) and the LPNPU 1B slice (0.7 GB)" | Holds on X9, the case it was written for. **No NPU pins on i500**, which has no NPU | The tenant list is per family (§4) |
| 5 | ROUND6–7, V2-SUMMARY §3 | GPU hit 2.04–2.16 ns "at the GPU corner" with H1–H5, from the B6c floorplan where every E1080 sits at a Kache corner | X9 only. Core 500 and i500 have only Druid, and the i500 F parts have no iGPU | GPU figures are labelled "X9 (E1080)". Core 500 and i500 GPU paths are open until a floorplan for those families exists |
| 6 | ROUND5–7, V2-SUMMARY §3 | KV gains (2.05×, 36–46%), 48 TB/s, 488k context | All were stated for X9 with ZAM 42 TB/s, and that holds. The summary did not say "X9 only" on every row | Every row now names its family. §5 gives the rule for the other families, and a new i500 case |
| 7 | README "Fits with other V2 work" | DirectStorage 2.0: "DDR6 → ZAM → Kache bLLC" (SKU pages) | The staged path follows each family's memory (family pages win): i500 is DDR6 → Kache, Core 500 is ZAM → Kache (no DDR6), Ultra and Xeon keep DDR6 → ZAM → Kache | Recorded per family |
| 8 | README "What it is" | Kache is "the only level that spans the CPU, GPU and NPU tiles" | On i500 it spans the CPU and Druid only (no NPU), and on the F parts only the CPU | Scope noted. V1's hub line "shared across CPU, GPU, and NPU simultaneously" is a V1 quote and stays verbatim |
| 9 | RETENTION §4 | Kache idle per family | No backing-memory term in it. The figures are Kache only, and they hold for every family that has Kache | No change |
| 10 | ACTIVE §1–2, ROUND7 CPU path | CPU hit 2.45–2.58 ns | Computed on the X9 Compute Tile port. Core 500 has no Compute Tile ("LP Island only"), so its CPU port is the LP Island. V1 Kache latency is 12 ns on Core 500 and 9 ns on i500 | The CPU figure is labelled "X9 port". The H1 and H2 levers are per port and apply on every family. The per-family figure needs each family's port distance |

## 3. Core i500: retention, refill and break-even against DDR6

Inputs:
- DDR6 path energy, 6 / 10 / 15 pJ/bit (`A`; planning 10). V2 has no DDR6 figure yet. Anchors: HBM2 3.97 pJ/bit (O'Connor et al., MICRO 2017), LPDDR-class about 4.5 pJ/bit (Druid round 3), GDDR5-class about 14 pJ/bit (same paper, Fig. 1a). An off-package DIMM path sits above LPDDR.
- DDR6 bandwidth, 230–307 GB/s (`A`): two channels assumed (the family page gives no channel count), with JEDEC's preview giving a 96-bit DDR6 DIMM, at V1's "DDR6-9600+" up to JEDEC's 12.8 GT/s start.
- First touch on a dropped line after deep idle: self-refresh exit about 0.3–0.4 µs (`A`: DDR5 tXS is tRFC + 10 ns), plus controller wake of up to 1.5 µs (IDLE-LEDGER), plus about 90 ns of access (`A`).

Break-even per MB against holding the line in the hot tier:

| Move | Energy | vs 0.45 V park rail, 25 / 40 / 85 °C | vs option A, 40 / 85 °C |
|---|---|---|---|
| To ZAM, clean (other families) | 10.2 µJ | 18 s / 4.0 s / 97 ms | 160 s / 2.6 s |
| **To DDR6, clean, 10 pJ/bit (i500)** | 83.9 µJ | 150 s / 33 s / 0.81 s | 1,322 s / 21 s |
| To DDR6, clean, 6–15 pJ/bit | 50–126 µJ | 90–225 s / 20–49 s / 0.48–1.2 s | 793–1,984 s / 13–32 s |
| To DDR6, dirty (write back and restore), 10 pJ/bit | 168 µJ | 300 s / 66 s / 1.6 s | 2,645 s / 43 s |

Step 2 on the I9 (12 GB). The hot tier is 3.43 GB (`A`, 1/3.5), 3.36 GB leaves it, and the IGZO tiers hold 8.57 GB.

| | R1 Demote all (to IGZO) | R2 Drop clean, demote dirty |
|---|---|---|
| Move, 10% / 30% dirty | 3.5–9.7 mJ, plus 27 / 81 mJ of displaced write-back to DDR6 | 0.3–2.9 mJ, plus 2.7 / 24 mJ of write-back |
| Full refill | 3.5–9.7 mJ from IGZO, first touch 8.6–13.0 ns | **161–404 mJ from DDR6** (269 at 10 pJ), 11–15 ms bulk, first touch about 2 µs |
| Pays back against step 1 at 85 °C | 1.5 s | 13–32 s (21 s at 10 pJ) |
| Pays back at 40 °C | 92 s | 13–32 min |

**Proposed for i500 (HWTD rule, no hardware change):**
- Default to **R1**. On i500 the IGZO tiers are the only fast home for the lines, and a DDR6 refill costs about 28× an IGZO one.
- Use R2 only for idles predicted longer than about 30 s at 85 °C, or about 20 min at 40 °C (10 pJ/bit planning).
- Wake Warm streams from IGZO first. Lines dropped to DDR6 come back at 3.3–4.3 ms per GB.
- The predictor runs on the HWTD director cores, since i500 has no LPNPU.
- Kache idle on i500 is unchanged (RETENTION §4: 0.34 mW at 85 °C at step 2). The DDR6 self-refresh is on the board side, as the IDLE-LEDGER already books it.

## 4. Tenants per family (who pins what in Kache)

| Tenant | Core 500 | Core i500 | Core Ultra 500 | Xeon X7/X9 |
|---|---|---|---|---|
| 64 MB idle-kept set, with the 16 MB 2DKR glyph tier inside it | yes | yes (V1 I9 page lists 2DKanvas) | yes | yes |
| HNPU 3B pin (1.6 GB) | sized by the NPU thread (low-power HNPU) | **no NPU** | yes | yes |
| LPNPU 1B slice (0.7 GB) | yes | **no NPU** | yes | yes |
| GPU working set | Druid | Druid; none on F parts | Elementalist + Druid | up to 4× E1080 + Druid |
| KV for LLMs | HNPU or Druid | CPU or Druid (§5) | HNPU or Elementalist | HNPU or E1080 |

ROUND7's "room under load" table was for X9 and stays as it is. On an I9 the same 12 GB has no NPU pins, so 2.3 GB more stays free for the CPU and GPU.

## 5. KV split per family

The balanced split (K1) puts the share of KV pages in Kache that makes the backing-memory stream and the Kache stream finish together. When the Kache share fits, the time per token is S / (Z + K), where S is the bytes read per token, Z is the backing memory's bandwidth and K is Kache's. **The gain is 1 + K/Z, and it is never below 1.**

| Family | Z (backing memory) | K (Kache port) | Status |
|---|---|---|---|
| Xeon X9 | ZAM 42 TB/s | 48 TB/s proposed | Round 5: 2.05× at 8B 128k (ceiling 2.14×) |
| Xeon X7, Core Ultra 500 | ZAM, not yet set per family in V2 | not set | Rule only. Needs the ZAM thread's per-family bandwidth |
| Core 500 | ZAM, V1 "5–6 TB/s" (ZAM thread's 10.5 TB/s is open) | not set | Rule only |
| **Core i500** | **DDR6, 230–307 GB/s** | not set | New case below |

**New for i500 (proposed): Kache-resident model.** i500 has no NPU and no ZAM, so Kache is its only fast memory. A whole 8B INT4 model and its FP4 KV fit in the I9's 12 GB.

| 8B INT4 + FP4 KV | Bytes per token | All in DDR6 (230–307 GB/s) | Pinned in Kache, port 0.5 / 1 / 2 TB/s (`A`) | Memory energy per token, DDR6 → Kache |
|---|---|---|---|---|
| 32k context | 5.05 GB (7.0 GB left) | 46–61 tok/s | 99 / 198 / 396 tok/s | 404 mJ → 5–15 mJ |
| 128k context | 8.19 GB (3.8 GB left) | 28–38 tok/s | 61 / 122 / 244 tok/s | 656 mJ → 9–24 mJ |

- The Kache port bandwidth into the CPU or Druid on i500 is not set (`A`). The Druid compute ceiling for 8B decode is a question for the Druid thread.
- HWTD gates it, like every other tenant. A game takes the Kache back, and the model's pages fall back to DDR6.

## 6. SKU-page conflicts, settled by the family pages (Francis, Dec 18)

1. Core 500 SKU pages give DirectStorage as "NVMe → DDR6 staging → ZAM runtime → …". The family page has no DDR6, so the Core 500 path is NVMe → ZAM → Kache.
2. The DirectStorage tooltip on every SKU page says "from DDR6 through ZAM". The path follows each family's memory (finding 7).
3. Core i500 SKU pages give Kache 1–4 GB and the family page does not mention Kache. The V2 sizes (4–12 GB) come from Francis's Dec 17 card and stay.
4. The SKU pages give memory capacities, GPU names and Kache latencies (9 and 12 ns) that the family pages do not state. Nothing in this round's figures depends on them.

## 7. For Francis (added to the list)

1. DDR6 energy per bit for V2 (planning 10 pJ/bit here). It sets every i500 refill figure.
2. The i500 Kache-resident model (§5): adopt it as an i500 feature?
3. Kache port bandwidth per family (Core 500, i500, Ultra, X7). Only X9 has one (48 TB/s).
