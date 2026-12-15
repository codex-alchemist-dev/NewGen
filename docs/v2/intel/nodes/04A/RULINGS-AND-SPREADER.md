# 04A V2: coordinator rulings (Dec 15 2026) and composite spreader calc

## 1. Rulings recorded
- **Q1 (split E1080 logic across two logic layers?):** wait for the stacking-study heat numbers. The coordinator takes it to Francis then.
- **Q2 (SRAM tier node):** stacked SRAM tiers go on **06E**. Kache, GRF-L4 and the E1080 base. Big caches are leakage-dominated, so the efficiency node fits. 06E and 04A share upper-metal pitch (V1 Druid page).
- **Q3 (monolithic logic tiers):** **2 tiers** is the 04A baseline, labelled **S** (speculative).
- **Item 4 (sources):** 22 nm logic ≈16.5 MTr/mm² and the 0.092 µm² HD SRAM cell are both from Intel's own 22 nm disclosures. Cite them as such. Intel 14A risk production is **2027**. The 2026 claim is dropped. README.md is updated to match.
- **Item 8 (page):** page writing waits until all four nodes settle (04A, 06E, 14A-E, and the stacking/packaging layer).

## 2. Composite spreader calc (item 5)

Target: an effective lateral value of **850 W/m·K** for a diamond + GaN/Si composite. Matrix k_m = 150 W/m·K (silicon; GaN ≈130, so this is slightly generous). Diamond k_d is swept over 1,000 to 2,000 W/m·K (single-crystal to good polycrystalline CVD).

**Parallel (lateral) bound** (heat spreads through the layers in parallel, the case that matters for lateral spreading): k_eff = f·k_d + (1−f)·k_m, so f = (K − k_m)/(k_d − k_m).

| k_d (W/m·K) | diamond fraction f needed for 850 | f needed for 450 ("3× Si") |
|---|---|---|
| 1,000 | 0.82 | 0.35 |
| 1,500 | 0.52 | 0.22 |
| 2,000 | 0.38 | 0.16 |

**Series (through-thickness) bound:** 1/K = f/k_d + (1−f)/k_m. For 850 this needs f = 0.89 to 0.97 (k_d 2,000 to 1,000). Through-thickness is the harder case, and it is the one the stack's heat path to the lid uses.

**Thickness** (device layer t_m assumed **1 µm**; scale linearly for other device thicknesses): t_d = f·t_m/(1−f).

| k_d | f | diamond thickness t_d (for t_m = 1 µm) |
|---|---|---|
| 1,000 | 0.82 | ≈4.7 µm |
| 1,500 | 0.52 | ≈1.1 µm |
| 2,000 | 0.38 | ≈0.6 µm |

## 3. What this says (for the coordinator, to check)
- **850 cannot be reached with k_d below 850.** In parallel, f → 1 at k_d = 850. Any diamond film under 850 W/m·K caps the composite below the target.
- **The real constraint is the BEOL temperature budget.** Single-crystal and high-temperature CVD diamond reach 1,000 to 2,000 W/m·K. Diamond grown at or below ~400 °C (BEOL-safe) is typically far lower, and that number is not verified here. If low-temperature film reaches only a few hundred W/m·K, 850 is not reachable on any thickness.
- **Route that keeps 850 (speculative):** diamond grown at high temperature on a separate substrate, then transferred and bonded as a spreader under the device layer, so the BEOL never sees the growth temperature. What must come true: a transfer/bond that keeps the interface resistance low.
- **3× Si (450)** is reachable with a thin diamond layer (f ≈ 0.16–0.35), so it is the easier claim. It should carry the page's "3× Si" wording before 850.

## 4. Status
- Calc numbers are arithmetic from the formulas above. The k_d range and the 400 °C film value are not measured. Both are open for the coordinator to check.

## 5. Ruling (coordinator, Dec 15, after checking the calc)
- The series bound (0.97 / 0.92 / 0.89) is confirmed.
- BEOL (≤400 °C) diamond is nanocrystalline at roughly **100–300 W/m·K** (coordinator figure, not verified here). It cannot reach 850.
- **The page leads with "3× Si".** The 850 figure is labelled **S** and goes through the transfer route in section 3: high-temperature CVD diamond on a separate substrate, then transferred and bonded under the device layer.

## 6. Check added after the ruling: "3× Si" also needs the transfer route
- In the parallel bound, a composite cannot exceed its diamond conductivity. "3× Si" is 450 W/m·K. At nanocrystalline 100–300 W/m·K, even f = 1 falls short, so **3× Si is not reachable with BEOL-grown diamond either**.
- The lead claim therefore also depends on the transfer route. The page should label "3× Si" **S** too, unless the film reaches above 450 W/m·K at ≤400 °C.
- The coordinator should confirm this before the page leads with it.

## 7. Revised ruling (coordinator, Dec 15, supersedes section 5's route)
- **Both claims use bonded diamond.** A high-temperature CVD poly-diamond wafer (k ≈ 1,500–2,000 W/m·K) is joined to the device layer by a low-temperature bond (surface-activated bonding at or near room temperature). The BEOL never sees the growth temperature.
- **3× Si (450 W/m·K) leads the page, labelled grounded-route.** Precedent: GaN-on-diamond bonding. From the parallel bound at k_d 1,500–2,000, it needs a diamond fraction of 0.16–0.22, so the film is thin relative to the device layer (see section 2 thickness table).
- **850 W/m·K stays S.** The risk is the thermal boundary resistance at the bond, which the calc above does not include. The page must say so.
- **Section 6 still holds:** BEOL-grown diamond (100–300 W/m·K) cannot reach 450, so both claims need the bonded route.
