# TOP-10 #8 · Where does V8 HyperBOOST exist? Evidence brief

Research only (V1 analysis, not V2). No ruling. Sources: `CPU/SolarEclipse/` (V8 section, L186–L249), overview AFFINITY block, SKU model + all 107 SKU pages. Related: Q3, Q44, H4, DN-4, SS-3, and briefs Q2 (contexts) and Q5 (Unleashed).

## 1. The short version

V1 defines V8 as **"10 GHz. All 8."**: an 8-core UHP firing sequence, Unleashed-only, needing an external PSU and cooler. The SKU pages print the same V8 row, word for word ("all 8 UHP cores … 1-4-6-3-8-5-7-2"), on **46 SKUs**, including 25 that have fewer than 8 UHP cores and 34 that are locked and so can never enter Unleashed.

## 2. What V1 says (verbatim)

**Solar Eclipse page**
- Section title: "V8 HyperBOOST / 10 GHz. All 8."
- Stats: "10 GHz effective throughput", "8 UHP cores in V8 sequence", "8–40 ms per burst window cycle".
- "V8 HyperBOOST is a Unleashed-profile feature only." "The Hardware Thread Director automatically disables V8 HyperBOOST when running on battery."
- Table: "Max turbo (any 1 core) 6.00 GHz · V8 HyperBOOST clock 10.00 GHz · Burst window 8–40 ms per cycle · Scheduler HW Thread Director · Thermal data source TBM 5.0 real-time · Power requirement External PSU + cooler".
- Badge: "V8 HyperBOOST · Exclusive"; overview calls it "V8 HyperBOOST 1.0".

**Overview AFFINITY:** Balanced "V8 HyperBOOST Disabled"; Performance "Off on battery; dock unlocks"; Unleashed "All active; V8 HyperBOOST"; Docked context lists "V8 HyperBOOST" first.

**SKU model comment:** "Only unlocked (K) SKUs can reach Unleashed AFFINITY, where V8 HyperBOOST and the top Elementalist tile count actually engage."

**SKU pages (identical text on 46 SKUs, clock 9.5–10 GHz):** "UHP V8 HyperBOOST (peak): [clock] · all 8 UHP cores, Ford-inspired V8 firing sequence 1-4-6-3-8-5-7-2, 8–40ms burst window, Unleashed AFFINITY™ only — requires external PSU + cooler, auto-disabled …".

## 3. Who carries the V8 row

| Group | UHP cores | Compute Tiles | SKUs | Unlocked (can reach Unleashed) |
|---|---|---|---|---|
| U3 | 2 | 1 | 5 | 1 (U3-536HK) |
| I3, U5 | 4 | 1 | 10 | 2 |
| I5, U7 | 6 | 1 | 10 | 2 |
| I7, I9, U9 | 8 | 1 | 16 | 4 |
| X7 | 16 | 2 | 3 | 2 |
| X9 | 32 | 4 | 3 | 2 |
| A, P, C | 0 | 0 | 61 | (row shows "—") |
| **Total with a V8 clock** | | | **46** | **12** (34 locked) |

The V8 clock is also binned per suffix (HX 9.8, HK 9.9, HKX 10.0 GHz), while the Solar Eclipse page states 10 GHz as one architectural number.

## 4. Three separate questions

1. **What is the V8 unit?** One octet per Compute Tile (X9 = 4 octets, 32 UHP) or one octet per package?
2. **What happens below 8 UHP?** U3 has 2 UHP, I3/U5 4, I5/U7 6, yet each says "all 8 UHP cores".
3. **Which SKUs show V8 at all?** Only the 12 unlocked parts can reach Unleashed, where V8 lives.

## 5. Readings V1 supports

1. **Per-tile octet** (Backed with a reading). Every full Compute Tile in the model carries 8 UHP; X7 = 2 × 8, X9 = 4 × 8. "All 8" reads naturally as "all 8 on a tile".
2. **Scaled sequences on smaller parts** (Extend). A "V4" or "V6" firing sequence on 4/6-UHP parts (a twin on the 2-UHP U3) keeps the feature and the Ford naming lineage, at lower burst throughput. Car engines come in V4/V6/V8 too.
3. **V8 as a K-only feature** (Backed). The Solar Eclipse page and the model comment both tie V8 to Unleashed, which only K parts reach. Locked parts would show plain max turbo only.

## 6. Points that need a call

- Per tile or per package.
- Fate of V8 on 2/4/6-UHP parts: smaller sequences, no V8, or every V8 part gets 8 UHP.
- Whether locked SKUs list a V8 clock.
- Whether the V8 clock is one number (10 GHz) or binned per suffix.
- Firing order: V1's 1-4-6-3-8-5-7-2 is "Ford-inspired"; it doesn't match the Coyote 5.0 order (1-5-4-8-6-3-7-2). Is it meant to be Intel's own order, or Ford's? (cpu/01 note.)
- (Context from the coordinator's notes, not a V1 fact: in the V2 cooling work, Francis put the thermal-gate dock pad on every V8-capable unit. Which units are "V8-capable" depends on this answer.)

## 7. Ways to settle it (options, not a ruling)

| Option | What it means | SKUs with V8 |
|---|---|---|
| **A. K-only, per tile, 8 UHP only** | V8 on unlocked parts with full 8-UHP tiles; locked and smaller parts show plain turbo. | I7/I9/U9 HK (3) + X HK/HKX (4) = 7 |
| **B. K-only, scaled sequences** | V8 on all 12 unlocked parts; V4/V6 (twin on U3) naming on smaller ones. | 12 |
| **C. Every Compute-Tile part, dock-gated** | Keep the row on all 46; reword "Unleashed only" so locked parts can burst when docked. | 46 |
| **D. Per package** | One octet per chip, even on X9 (other tiles run plain turbo during a burst). | as A, B or C |

## 8. Related

- cpu/01-solar-eclipse-uhp.md §7 and notes 3–4, cpu/07 (2.31× V8 ST), cpu/12 (SM-1), INCONSISTENCIES.md H4, DN-4, SS-3; decisions/Q2, Q5.
