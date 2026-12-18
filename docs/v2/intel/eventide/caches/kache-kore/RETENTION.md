# Kache Kore idle retention (round 3, PROPOSED)

> **REJECTED (Francis, Dec 18, 11:03 UTC).** Every proposal in this file is rejected. Only Francis's own decisions stand (tiers, central placement, sizes, Heat-Aware Refresh Ladder; see `V1-AUDIT.md` §4). The verbatim V1 audit is `V1-AUDIT.md`.

Status: PROPOSED, Dec 17 2026. The coordinator accepted the HWTD ladder in round 1. Round 3 (`kache_round3.py`) adds the variation sigma the 0.30 V hold needs (§2a) and lays the ladder out at 40 °C and 85 °C (§5). Every figure here is still proposed. Kache Kore V2 owns Kache retention (idle ledger open item 7). Docs only, product voice, no page plan. `kache_retention.py` and `kache_round3.py` print every number here.

Round 2 makes two changes:
1. The Druid-L2 per-MB rate is replaced by a 04A hot-tier cell figure, derived from `nodes/04A/ELECTRICAL.md`.
2. The gate is closed: the hot-tier data retention voltage (DRV) at 0.30 V with +60 mV of back gate is derived.

## V1 framing kept

- V1: "HW Thread Director dynamically routes hot data" (hub, Kache Kore row). HWTD picks every option at runtime.
- V1: Kache "masks ZAM latency" (hub memory table).
- Francis rule (ledger): memory holds its data by default. Every option keeps data in Kache SRAM, Kache IGZO or ZAM.

## 1. 04A hot-tier cell leakage (replaces the Druid-L2 rate)

| Input | Value | Tag |
|---|---|---|
| HVT Vt | 0.24 V at 25 °C, for 1 pA/µm | 04A ELECTRICAL `C` |
| Slope | 40 mV/dec at 25 °C, scaling with T/298 K: 42 at 40 °C, 48 at 85 °C | 04A ELECTRICAL `A` / computed |
| Vt with temperature | about −1 mV/K | 04A ELECTRICAL |
| HVT Ioff (same method as the 04A doc) | 1.0 / 4.4 / 179 pA/µm at 25 / 40 / 85 °C; 2.4 nA/µm at 125 °C matches the 04A doc | computed |
| Leaking width per bit | 0.15 µm: three off devices per 6T cell, 0.05 µm each for the three-sheet device | `A` |

Hot-tier retention per MB:

| Rail | 25 °C | 40 °C | 85 °C |
|---|---|---|---|
| 0.45 V park rail | 0.57 µW | 2.5 µW | 102 µW |
| 0.30 V rail | 0.38 µW | 1.7 µW | 68 µW |
| 0.30 V plus +60 mV back gate (option A) | 0.012 µW | 0.062 µW | 3.8 µW |
| Round 1 (Druid-L2 rate, retired) | 0.62 µW | 1.81 µW | 43.8 µW |

Read: the 04A cell matches the Druid rate at room temperature and is 2.3× worse at 85 °C, because Vt falls with heat on a steep-slope device. That makes option A worth more than round 1 showed.

Option A factor: 40× at 40 °C and 27× at 85 °C (round 1 assumed 19×). The back-gate coupling range from the 04A quantum-capacitance table gives 49–84 mV at the 0.3 V swing cap. That makes the factor 22–153× at 40 °C and 16–86× at 85 °C.

## 2. Gate: data retention voltage at 0.30 V with the back gate (derived)

Method `A`: DRV = DRV₀ + 2.5 × Nσ × σVt.
- DRV₀ ≈ 4 × SS/ln10 is the floor where the cross-coupled pair keeps loop gain above 1 in subthreshold. It is 70 mV at 25 °C and 83 mV at 85 °C.
- Nσ is the tail for the bit count. The X9 hot tier is 3.9 × 10¹⁰ bits, which gives 7.0σ.
- The 2.5 V/V mismatch sensitivity is an assumption.

| σVt | DRV at 85 °C | Margin at 0.30 V |
|---|---|---|
| 2 mV (V1 "sub-threshold Vt control ±2mV") | 118 mV | 182 mV |
| 5 mV | 171 mV | 129 mV |
| 10 mV | 258 mV | 42 mV |
| 12 mV | 293 mV | 7 mV |
| 15 mV | 345 mV | fails |

- **Result: the gate holds at 0.30 V for σVt up to 12.4 mV across the X9 hot tier at 85 °C.** At V1's ±2 mV, the margin is 182 mV.
- The back gate raises Vt but not DRV₀, because DRV₀ is set by the slope. What the back gate adds is its own coupling spread, which counts toward σVt.
- Fallbacks already in place: ECC and scrub on the memories (decided Dec 16) cover rare tail bits. The 0.35 V rung of the 04A Vmin Ladder adds 50 mV of margin.
- Open: no measured σVt for a three-sheet 2D device exists in the docs. A measurement replaces this derivation.

### 2a. Round 3: the sigma the hold needs, and what sources say

The tail now counts ECC. The memories carry SECDED (72,64) with scrub (decided Dec 16). The X9 hot tier fails only if some word holds two bad bits, and allowing that once per 1,000 arrays sets a bit-failure target of 2.5 × 10⁻⁸. That is a 5.45σ tail, against 7.0σ without ECC.

Round 2's mismatch sensitivity k (2.5 V/V) is an assumption. Qin et al. (Berkeley, 0.13 µm, 2004) measured DRV from 80 to 250 mV, with a mean of 170 mV, and found it rises about 92 mV at 3σ of Vt and L variation. If that cell's σVt was about 25 mV (assumption), k ≈ 1.2. Both values are shown.

σVt needed across the X9 hot tier at 85 °C:

| Hold rail | k 2.5, no ECC | k 2.5, SECDED | k 1.2, no ECC | k 1.2, SECDED |
|---|---|---|---|---|
| 0.30 V | 12.4 mV | 15.9 mV | 25.3 mV | 32.4 mV |
| 0.35 V | 15.3 mV | 19.6 mV | 31.1 mV | 39.9 mV |
| 0.45 V | 21.0 mV | 26.9 mV | 42.8 mV | 54.8 mV |

What the sources give, scaled by Pelgrom (σ = AVt/√(W·L)) to the 04A cell device. W·L is 0.05 µm × 0.010 µm = 0.0005 µm², using the 3-sheet width (assumption) and Lg 5–10 nm from CFET-2D:

| Anchor | σVt at the 04A cell device | Tag |
|---|---|---|
| Silicon FinFET and GAA class, AVt about 1.0–1.5 mV·µm | 45–67 mV (22–34 mV at 4× device area) | `A`: a commonly reported range. No paper with a stated AVt was read this round |
| AVt 0.5 mV·µm (2× better than Si) | 22 mV (11 mV at 4× area) | `A` |
| 2D MoS₂: Smithe et al., ACS Nano 11, 8456 (2017), 200 monolayer devices | σVT ≈ 1.1 V on thick oxide; the paper projects about 33 mV at 0.9 nm EOT on about 10 µm² devices. That is device-to-device spread, not pure Pelgrom, and far above the need at 04A size | sourced |
| V1: "sub-threshold Vt control ±2mV" | 2 mV | V1 |

The AVt the 0.30 V hold needs with SECDED is 0.36–0.72 mV·µm at today's cell device, or 0.71–1.45 mV·µm if the hot-tier cell uses 4× device area.

**Read:**
- At V1's ±2 mV, the hold passes with wide margin.
- On a grounded footing it does not pass at 0.30 V on a Si-class AVt at minimum device size. It passes when the hot-tier cell's devices have 4× the area and AVt is near the Si best (k 1.2), or when the rail rises to 0.35–0.45 V.
- 2D variability today is far worse than either. Matching V1's ±2 mV is the bet the 04A node already makes.

**Proposed fix: per-bank retention rung (zero runtime cost).** At test, and again during idle self-healing, HWTD lowers each bank's hold rail until scrub sees errors, then records the bank's floor. Each bank parks at its own rung: 0.30, 0.35 or 0.45 V, plus the back gate. This uses the decided Vmin Ladder rungs, the regulators, and ECC/scrub. The energy cost of a higher rung is the rail ratio only, 1.17× at 0.35 V. At 85 °C, a whole X9 hot tier at 0.35 V would idle at 21.0 mW instead of 18.0 mW.

## 3. Break-even per MB (round 2 rate)

| Move | Energy | vs 0.45 V retention, 25 / 40 / 85 °C | vs option A, 40 / 85 °C |
|---|---|---|---|
| To IGZO, round trip (0.4 pJ/bit each way) | 6.7 µJ | 12 s / 2.7 s / 66 ms | 108 s / 1.8 s |
| To ZAM, clean line, 1.2 pJ/bit | 10.1 µJ | 18 s / 4.0 s / 99 ms | 163 s / 2.6 s |
| To ZAM, clean line, 0.57 pJ/bit | 4.8 µJ | 8.4 s / 1.9 s / 47 ms | 77 s / 1.3 s |
| To ZAM, dirty line, write back and restore | 20.1 µJ | 36 s / 8.1 s / 198 ms | 325 s / 5.3 s |

## 4. Kache idle per family (mW, round 2 rate)

| Family | Today, 40 / 85 °C | A, 40 / 85 °C | B (64 MB kept), 40 / 85 °C | A + B, 40 / 85 °C |
|---|---|---|---|---|
| Core 500 (2–12 GB) | 1.5–8.8 / 59–357 | 0.04–0.22 / 2.3–13 | 0.16 / 6.5–6.6 | ≤0.01 / 0.26–0.34 |
| Core i500 (4–12 GB) | 2.9–8.8 / 119–357 | 0.07–0.22 / 4.5–13 | 0.16 / 6.5–6.6 | ≤0.01 / 0.28–0.34 |
| Core Ultra 500 (8–12 GB) | 5.9–8.8 / 238–357 | 0.15–0.22 / 9.0–13 | 0.16 / 6.6 | 0.01 / 0.31–0.34 |
| Xeon X7 (12 GB) | 8.8 / 357 | 0.22 / 13 | 0.16 / 6.6 | 0.01 / 0.34 |
| Xeon X9 (16 GB) | 12 / 476 | 0.29 / 18 | 0.16 / 6.6 | 0.01 / 0.38 |
| Atom 500, Atom Ultra 500 | none | none | none | none |

Family totals: ledger "now" with the Kache line replaced. Values in mW, shown as 40 °C ; 85 °C.

| Family (top part) | Today | A | B | A + B |
|---|---|---|---|---|
| Core 500 (C9) | 134 ; 486 | 126 ; 143 | 126 ; 136 | 126 ; 130 |
| Core i500 (I9) | 109 ; 460 | 101 ; 117 | 101 ; 110 | 101 ; 104 |
| Core Ultra 500 (U7) | 148 ; 502 | 140 ; 159 | 140 ; 152 | 140 ; 146 |
| Core Ultra 500 (U9) | 158 ; 512 | 150 ; 169 | 150 ; 162 | 150 ; 156 |
| Xeon (X7, 12 GB) | 164 ; 524 | 156 ; 180 | 156 ; 174 | 156 ; 167 |
| Xeon (X9, 16 GB) | 221 ; 699 | 210 ; 241 | 210 ; 230 | 210 ; 223 |

Note (round 6): these family totals keep every non-Kache block at the ledger's older round-3 "now" values. Kache's own share at step 2 is 0.38 mW in both sums. The ledger's current X9 total is 58.8 mW at 85 °C (IDLE-LEDGER round 3e). The gap of about 165 mW is all non-Kache. See ROUND6.md §1.

Read: on the 04A cell, a 16 GB X9 left at the 0.45 V park rail would idle at 699 mW at 85 °C, which is close to the 1 W rule. The accepted ladder brings that to 223 mW. Option A alone does most of it.

## 5. HWTD ladder at 40 °C and 85 °C (X9, 16 GB; accepted in round 1)

| Step | Trigger | Exit | X9 Kache at 40 °C | X9 Kache at 85 °C |
|---|---|---|---|---|
| 0. Park rail 0.45 V | Active work ends | a few cycles | 11.7 mW | 476 mW |
| 1. Option A: 0.30 V rail and back gate (per-bank rung) | Idle starts | under 1 µs | 0.29 mW (0.34 at the 0.35 V rung) | 18.0 mW (21.0 at 0.35 V) |
| 2. 64 MB kept at A, rest to IGZO | Idle past the break-even | IGZO hit 8.6–13.0 ns on first touch | 0.008 mW, after 109 s | 0.38 mW, after 1.8 s |

The step 2 move costs 31 mJ: an IGZO round trip for 4,617 MB.

Energy over an idle stretch, X9 Kache only:

| Idle length | 40 °C: step 1 only | 40 °C: full ladder | 85 °C: step 1 only | 85 °C: full ladder |
|---|---|---|---|---|
| 10 s | 2.9 mJ | 2.9 mJ (no move) | 180 mJ | 35 mJ |
| 60 s | 18 mJ | 18 mJ (no move) | 1,079 mJ | 54 mJ |
| 10 min | 176 mJ | 36 mJ | 10.8 J | 0.26 J |
| 1 h | 1.06 J | 0.06 J | 64.7 J | 1.38 J |

**Read:**
- At 40 °C, step 1 already puts Kache at 0.3 mW, which is 0.1% of a 210 mW X9 idle. Step 2 pays only on idles longer than about 2 minutes.
- At 85 °C, step 2 pays after 1.8 s and is worth tens of joules per hour.
- HWTD sets the step 2 timer from Island Sense Mesh temperature, so a laptop on a desk rarely moves lines, and a hot one moves them fast.

## 6. Open

1. No measured σVt for the three-sheet 2D device. The 0.30 V hold needs 12.4–32.4 mV (§2a). The per-bank rung covers misses at 0.35–0.45 V.
2. The leaking width per bit (0.15 µm) is an assumption. Leakage scales linearly with it.
3. Gate leakage is not in the model.
4. Ledger X7 is counted at 16 GB. The decided cap is 12 GB.
5. The ledger's Kache line still uses the Druid rate. These figures replace it for the ledger owner.
6. IGZO retention above 85 °C is still an open gate.
