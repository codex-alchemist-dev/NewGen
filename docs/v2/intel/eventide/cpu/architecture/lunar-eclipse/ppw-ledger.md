# Lunar Eclipse V2: perf-per-watt ledger and gap to the 5 W target

Design goal (Francis, Dec 16 evening): at 5 W total platform power, Lunar Eclipse runs all office work, several spreadsheets and hundreds of browser tabs at performance rivalling last-generation P-cores. Coordinator framing: display, memory and the rest take about 2 to 2.5 W, so the CPU has about 2.5 to 3 W, which is 1 to 2 active Lunar cores at about 1.2 to 1.5 W each.

## Target gap

- V1 parity point: "≥ PTL P-Core ST Performance" at about 4.8 W per core (V1 Lunar page, performance chart: "~4.8W · Compute Tile still off").
- Target: 1.5 W (or 1.2 W) per core at the same single-thread performance.
- Required perf/W gain over the V1 parity point: 4.8 / 1.5 = 3.2×, or 4.8 / 1.2 = 4.0×.

The V1 parity point already includes the 06E node (V1: "+54% performance per watt over Intel 14A at node level alone") and the resonant clock mesh (V1: "−30% clock power vs conventional"). Neither is counted again below.

## Ledger: items past V1, multiplier on perf/W at the V1 parity point

Ranges are for the item alone. Multipliers are only multiplied together where the items act on different energy terms; overlaps are flagged.

| # | Item | Status | Mechanism | Multiplier | Source | Estimate? |
|---|---|---|---|---|---|---|
| A | Umbra/Penumbra execution | Kept | Energy per instruction −25 to −35% at equal performance | 1.33 to 1.54 | Coordinator | Yes |
| B | Both-Edge Clocking (on top of resonant mesh) | Decided | Core dynamic power −8 to −12% | 1.09 to 1.14 | Coordinator | Yes |
| C | X1 decode-once persistent µOP store | Proposed | Decoder share on hot code; capped at 3 to 10% of package power | 1.00 to 1.11 (hot-code fraction not sized) | Hirki et al. (Haswell decode share), Chips and Cheese (Zen 2 cross-check) | Bound only |
| D | APX, 32 GPRs (if Eventide ISA includes it) | Proposed, unverified ISA | About 10% fewer instructions, fewer loads and stores on SPEC CPU2017 Int prototype | 1.00 to 1.11 | Intel APX article | Prototype figure, applicability unverified |
| E | Ahead branch prediction | Kept (V1-era decision) | +4.4% IPC at about 1.5× energy per prediction (ISCA 2025). Net perf/W = 1.044 / (1 + 0.5 × f), f = prediction share of core energy, not sized | 1.00 to 1.04 | ISCA 2025 (via Elementalist thread) | f unknown |
| F | Load address and value prediction, HWTD-gated threshold (P11) | Kept, P11 proposed | Gate removes wrong-prediction flush energy at low confidence | Not sized | None sourced | Yes |
| G | Memory renaming | Kept | Store-to-load forwarding at rename; fewer load-port accesses | Not sized | AMD Zen 2+ (no figure) | Yes |
| H | L0 at 0.5 ns, way prediction, low-swing bitlines, drowsy ways | Decided target; mechanisms proposed | Way prediction reads one way per access. CACTI-scaled estimate for a 64 KB array: about 0.037 nJ per read (estimate); way prediction cuts this further, not sized | Not sized | CACTI 7 (22 nm) scaled by coordinator rule | Yes |
| I | Eclipse Syzygy (state migration) | Decided | Avoids cold-start energy after promotion or demotion | Not sized (transfer 100 to 200 KB, about 0.1 to 0.2 µs at 1 TB/s per link) | Coordinator estimate | Yes |
| J | 06E voltage floor: Vmin ladder (0.20/0.25/0.30 V), dual-Vt, per-island regulators | Kept (node); inside the 2.96× node figure, not counted separately | Dynamic energy scales with V². Each 0.05 V step down from 0.50 V cuts dynamic energy by about 19% (0.45/0.50 squared = 0.81) | Not sized: V1 does not state the Lunar operating voltage | Node decisions (FRANCIS-DECISIONS); V² is standard CMOS scaling | Yes |
| K | P1 decode-cluster power gating | Proposed | Gates idle 3-wide clusters at light load | Not sized | None sourced | Yes |
| L | Ageing monitors to HWTD (P13) | Proposed | Zero perf/W cost; keeps Vmin tracking | 1.00 (no gain claimed) | Node decision | No |

Already in the V1 baseline, not counted: 06E node (+54% vs 14A, V1), resonant clock mesh (−30% clock power, V1), sub-nanosecond power gating, per-cluster DVFS, multi-Vt ABB (V1).

Platform fabric (not a multiplier on core power): FOveros 2.0 modulator at 0.55 fJ/bit (decided demo, modulator only). A 64-byte line over the photonic link is about 0.28 pJ at the modulator, before receiver, comb laser and driver overhead.

## Product of the sourced or estimated multipliers

Items A, B, C, D multiplied (independent energy terms, so the product is the upper bound on overlap):
- Low: 1.33 × 1.09 × 1.00 × 1.00 = 1.45
- High: 1.54 × 1.14 × 1.11 × 1.11 = 2.16
- With E (1.00 to 1.04): 1.45 to 2.25

Target: 3.2 to 4.0. Remaining gap after A to E: about 1.4× (best case) to 2.8× (worst case).

## Reconciliation: the node figures (coordinator ruling, Dec 16)

- +54% is V1's 06E figure against 14A. V1's Lunar parity at 4.8 W was built on the V1 node.
- 2.96× vs 14A is the decided V2 06E, a Francis-approved node upgrade.
- The extra node gain on top of V1 is therefore 2.96 / 1.54 ≈ 1.92× (coordinator estimate).
- The Vmin-ladder and voltage gains are inside the 2.96×. Item J is therefore NOT counted again as a separate multiplier.

## Revised product (with the node upgrade)

- Items A to E: 1.45 to 2.25×.
- Times the V2 node upgrade (1.92×): 2.8 to 4.3×.
- Target: 3.2 to 4.0×.
- Reading: the target is met at the middle and high end; the low end (2.8×) is short of 3.2×.

## Where the gap could come from (none sourced yet)

1. **J, the voltage floor.** Now inside the 2.96× node figure (see reconciliation). It is no longer a separate gap item. The remaining unsized levers are F, G, H, I and K.
2. **F, G, H, I, K.** Unsized. Each could contribute, but none has a source number yet.
3. **The node figure: reconciled.** See the reconciliation section. The V2 node adds about 1.92× on top of V1.

## Caveats

- Multipliers assume independent energy terms. Items A and J both act on penumbra energy, so A × J is an overcount until a shared model is built.
- E is near 1.0 because the prediction energy cost (1.5× per prediction) is paid on every prediction. Gating it (F) is the only way it stays positive.
- C is bounded to hot code. Its contribution to the average is smaller than the bound.
- Nothing here is simulated. The gem5 run on P8 to P10 is still not done.

## Sources

- V1 Lunar Eclipse page: https://github.com/codex-alchemist-dev/NewGen/blob/main/Intel/Eventide/CPU/LunarEclipse/index.html (performance chart; "+54%" node figure; "−30% clock power").
- Hirki et al., CoolDC 2016 (Haswell decoder 3 to 10% of package power), quoted via Chips and Cheese, "ARM or x86? ISA Doesn't Matter" (https://chipsandcheese.com/p/arm-or-x86-isa-doesnt-matter).
- Blem et al., HPCA 2013 (ISA energy insignificant).
- Intel APX article (https://www.intel.com/content/www/us/en/developer/articles/technical/advanced-performance-extensions-apx.html).
- CACTI 7 sweep (22 nm), scaled per the coordinator's 06E rule (estimate).
- FRANCIS-DECISIONS (node decisions, including the 2.96× entry).
