# Round 23: family pages over generated SKU pages

File status: **current (Dec 18 2026).** Proposed.

**Ruling (Francis, Dec 18):** "SKU pages were generated, so some of them didn't follow the intended thing. Follow the family page." Every fact round 22 took from SKU pages was re-checked against the family pages, the Eventide hub page and the V1 tile/CPU pages.

| Fact | Round 22 (SKU pages) | Now (family / hub / tile pages) |
|---|---|---|
| Atom, Atom Ultra memory | LPDDR6X, no ZAM, no Kache | **Same** (family pages and hub: "no Kache Kore", "LPDDR6X primary memory — no ZAM") |
| Atom LP Island L3 | 8 MB | **Same** (V1 Darkmont and Lunar Eclipse pages: "8 MB LP Island shared L3", 06E) |
| Core i500 | DDR6, no ZAM, no LP Island; SKU pages contradicted | **No LP Island, settled** (family page). No NPU; DDR6; no ZAM |
| Kache size per family | C 0.5–3 GB, I 1–4, U 2–4, X 3–4 GB | **Not on any family page.** The hub and CPU pages describe one Kache Kore: "4 GB bLLC", central for all tiles; the hub names Atom as the family without it. **Superseded (Dec 18, Kache Kore README):** canonical V2 sizes are Core 500 2–12, i500 4–12, Ultra 8–12, Xeon X7 12 / X9 16 GB, none on Atom; 4 GB was V1's figure. 2DKR needs at most 0.13 GB at 4K/5K and 1.25 GB at 16K, so any size ≥ 1.25 GB changes nothing |
| Display maximum per family | 5K240 (A, P, C, I, U), 8K480 (X7), 16K1200 (X9) | **Not on any family page.** The Display tile page gives one capability: iDP 1.0 at 16K @ 1,200 Hz, up to six displays. Per-family limits are **withdrawn**; figures are now given **per panel class** (phone 120 Hz, 5K240, 8K480, 16K1200), whichever family drives it |

**Kanvas Cores per family (re-proposed, not tied to SKU-page display limits):** Atom 1 (phone panel; external displays on damage and planes); Core 500 2 (fanless); Core i500 2; Core Ultra 500 4 (40 G layer-px/s at 10 G per core: full 4-layer redraw at 16K60, which needs 35 G; area ≈ 26 mm², between the 2-core 19 and 8-core 39 mm² points); Xeon 500 16. A family with fewer cores drives a 16K panel on damage, planes and scroll, not full redraws.

**Figures:** round 22's numbers stand, re-labelled by panel class instead of family maximum. Desktop day per family is unchanged (it used each family's own memory and a typical panel). The C3 0.5 GB Kache case is gone.
