# 06E: calls made by Francis on Dec 16 (coordinator-relayed)

Recorded as relayed by the project coordinator on Dec 16 2026. No exact wording is in the repo. Docs only; no page structure.

## 1. Inversa floor: 0.2 V

- **Call:** the Inversa floor moves to 0.2 V. 06E stays the lowest-voltage node. 04A stays at 0.25 V.
- **Earlier figure:** 0.3 to 0.4 V full swing (INVERSA.md, from the node model). That figure is superseded by the 0.2 V floor. The 0.2 V figure is the one to design to.
- **Energy per switch scales with V²** (the basis for the efficiency point in ROUND2 §3):
  - 06E at 0.2 V against 04A at 0.25 V: (0.20 / 0.25)² = 0.64, so 36% less energy per switch.
  - 06E at 0.2 V against V1's 04A minimum of 0.35 V: (0.20 / 0.35)² = 0.33, so 67% less energy per switch.
- **Operation at 0.2 V needs** (see LOW-VOLTAGE-0.2V.md for the full list): SRAM that holds at 0.2 V, a frequency curve at 0.2 V, a standby figure at 0.2 V, and error detection for the timing margin.
- **Open:** no source in the repo shows Inversa's negative-capacitance gain at 0.2 V. The 0.3 to 0.4 V result was never measured at 0.2 V.

## 2. Efficiency claim: both comparisons

Change table (for the record):

| Figure | Before | Now |
|---|---|---|
| vs 04A | −35% power | −35% power (unchanged) |
| vs 14A | +54% PPW (V1) | 2.96× perf/W, about +196% (recomputed) |

The V1 +54% is kept here as the V1 value only.

- **vs Intel 04A:** −35% power (V1 Druid page, "power per transistor"). The per-switch basis is 0.65 × 04A (ROUND2 §3). Both stay labelled with their basis.
- **vs Intel 14A, recomputed:** V1's 04A card gives −48% active power against 14A. Chaining the two:
  - 06E power against 14A = (1 − 0.48) × (1 − 0.35) = 0.52 × 0.65 = 0.338.
  - That is 66% less power at equal performance, so performance per watt is 1 / 0.338 = 2.96×, about +196%.
- **The earlier +54% vs 14A is not reproduced by this chain.** It came from a −35% vs 04A ratio with a 14A basis that V1 does not give (see the open PPW item in DECISIONS.md). The recomputed figure is the one this chain gives. Francis to confirm before it goes anywhere.
- **Basis caveat:** the −35% is per transistor (V1 Druid) and the −48% is V1's 04A active-power figure. The chain assumes both hold at equal performance on the same basis. Neither is measured yet.

## 3. Kache: the IGZO capacity tiers are on 06E

- **Call:** the Kache Kore IGZO capacity tiers are built on 06E. The SRAM hot tier is on 04A. The V2 tiers apply to every family, sized by tier.
- **Source for the IGZO cell** (from the Kache dossier, tile-tech, 04-kache-kore): imec IGZO 2T0C, retention above 10³ s, endurance above 10¹¹, 14 nm gate length, BEOL-stackable.
- **Retention as cited (post-lock, Francis card Dec 16 19:08 PH):** above 10³ s is a single-device figure at room temperature. Any retention figure in 06E docs must carry its temperature. The array figure is Science Advances, May 2025: above 100 s at room temperature, 3-bit. The 85 °C figure is unverified. See LOW-VOLTAGE-0.2V.md, post-lock section.
- **What this means for 06E:** 06E's role in Kache is the capacity tier, not the SRAM. The V1 claim that Kache's bLLC is on 04A stays true for the hot tier.
- **Resolved (coordinator, Dec 16):** the E1080 SRAM base die stays on 06E (locked floorplan). Today's call moves only Kache's hot tier to 04A.

## 4. Power: fully dynamic, every chip idles below 1 W

- **Call:** power is fully dynamic. Every chip idles below 1 W.
- **Consistency with V1:** the Lunar Eclipse core idles below 0.2 W with the gate off, the LP Island standby is under 0.2 W, and the Xe4E die draws under 50 mW in standby. All sit inside the 1 W idle floor.
- **Meaning (coordinator, Dec 16):** "fully dynamic" means the power and clock envelope adapts to the environment. The standby Ioff figure (≤1 pA/µm at 0.30 V and 25 °C) and the sub-µW island retention stay as their own static term.

## 5. ZAM cells on 06E ("06E-M"): decided (Francis, card, Dec 16)

Relayed by the coordinator. Cross-reference only: ZAM's own V2 topic designs ZAM.

- **Call:** ZAM gets both long-retention cells and active power-down states.
- **06E cells:** ZAM's cell access transistor is 06E's IGZO FET, a vertical IGZO device over the storage capacitor (ZAM M1, OCTRAM-style; Francis, card, Dec 18 12:29 PH, replacing the earlier silicon low-leak access device). The cell stays 1T1C. Target: retention at least 10× the JEDEC requirement.
- **Hot retention (measurement still needed):** IGZO OFF current and capacitor leakage at 85–105 °C. No hot retention figure is used until it is measured.
- **Derived target:** JEDEC's standard refresh window is 64 ms, so 10× is at least 640 ms of retention. The temperature for the 640 ms target is not yet stated; it is gated on a 85 to 105 °C retention measurement (LOW-VOLTAGE-0.2V.md, post-lock section).
- **Power-down states:** ZAM gets active power-down states.
- **Why:** the overnight research says V1's 0.5 W Supersaver floor needs both. The coordinator's figure for ZAM idle today is about 6.4 W, mostly refresh. That figure is from the coordinator and is not re-derived here.
- **Cross-reference:** ZAM's V2 topic (not yet started) owns the ZAM design.

## 6. SRAM cells: closed (Francis, card, Dec 16), pending a layout

- **Signature cell:** 0.010 µm² per bit, on the 0.45 V rail for large arrays. Density about 9.2×. Planning number with per-column assist: 0.0102 to 0.0105 µm².
- **Assist cell (8T-style):** about 0.013 to 0.014 µm² per bit, for small hot arrays (L0, register files). 0.2 V with logic is a per-island target set by the Vmin Ladder, not a cell-level promise.
- Both figures are pending a layout. Details and basis: LOW-VOLTAGE-0.2V.md, "SRAM cell sizes".
