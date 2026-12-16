# 332 · Freshness pass, rank 28: PH1-Z (ZAM sleep refresh)

**Item:** keep ZAM contents through sleep at low cost: kept 06E-M ≥10x JEDEC retention plus temperature-compensated self-refresh (TCSR) and gating of the 06E periphery floor that r166 showed dominates self-refresh. 512 GB: 322 -> 32 mW. Re-scored in r260 (impact 3.0 -> 2.0). Proposed only; Francis decides.

**Kept-decision check (first), new find:** Francis kept a **Heat-Aware Refresh Ladder** post-lock (card, Dec 16 19:08 PH; FRANCIS-DECISIONS.md l.82, 06E DECISIONS.md l.57, 06E LOW-VOLTAGE-0.2V.md l.31-37). It sets the **IGZO** (Kache gain-cell) refresh interval from measured temperature and already cross-references the overnight temperature-binned refresh. It covers Kache, not ZAM. So PH1-Z's TCSR half is now an **extension of a kept mechanism** to ZAM: same per-island sensors and HWTD control, applied to the ZAM self-refresh timer. The periphery-gating half is still uncovered.

**Freshness:** TCSR is long-standard practice in mobile DRAM (e.g. US 7,471,136 temperature-compensated self-refresh circuit; JEDEC LPDDR self-refresh modes). SK hynix detailed LPDDR6 at ISSCC 2026 and LPDDR6 debuts in 2026; nothing found that changes PH1-Z's numbers.

**Trade-off (up front):** reusing the kept ladder makes the TCSR half cheaper and more certain, but also less novel. The value that remains new is mostly the periphery gating.

**Verdict:** no re-score. The confidence gain (kept precedent inside NewGen) and the lower novelty cancel. PH1-Z stays at rank 28, re-framed as "extend the kept Heat-Aware Refresh Ladder to ZAM self-refresh + gate the 06E periphery floor".

Sources: origin/v2-docs FRANCIS-DECISIONS.md l.24, l.82; docs/v2/intel/nodes/06E/DECISIONS.md l.57; LOW-VOLTAGE-0.2V.md l.31-37; https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7471136 ; https://www.allaboutcircuits.com/news/sk-hynix-details-low-power-ddr6-sdram-isscc-2026/
