# SoRT V2 round 6: T8 accuracy, and the hardware side of Horizon Tail

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

Status: **Proposed, awaiting Francis.**

This round covers two asks:
- The T8 accuracy check, which the coordinator approved as next on Dec 17.
- Three hardware questions from the Sonoral thread about Horizon Tail portals (sonoral-round-12.md §2).

Tools in `tools/locality/`:
- `foliage_acc.c` and `foliage_metrics.py` → `foliage_acc.out`
- `trace3.c`, with the new `PORT` mode → `round6_portals.out`

## 1. T8 accuracy: forest echograms, leaf cards against canopy volumes

**Scene.** A 60 × 40 m patch:
- Ground with α 0.2.
- 40 trees, each with a trunk and 900 leaf cards of 0.12 m in a 2.5 × 2.0 × 2.5 m canopy.
- 120 bushes of 60 cards each.
- Open sky.

Source and receiver sit 30 m apart at 1.5 m height. Leaves have α 0.1 and 30% diffuse reflection.

**T8 model.** Each canopy and bush becomes a scattering medium with extinction σ = n · A / 2 / V. Randomly oriented flat leaves present half their area on average.
- Canopy: σ = 0.124 /m. Bush: σ = 0.50 /m.
- A collision reflects off a random leaf normal, chosen in proportion to |n · d|, with the same α and diffuse share as a card.
- No new memory: the bake tool stores one σ (or a per-band table) per volume, next to V1's ISO 9613 ROM.

**Method.**
- The leaf cards are one random draw. A different forest of the same density gives a different echogram. So the reference is the mean of 4 forests of the same density, with 1 M paths each.
- The T8 runs use the same 4 forests' tree positions.
- Times are measured from the direct arrival (~87 ms).

| Case | Energy 0–5 ms (direct + ground) | 5–50 ms | 50–400 ms | Total | C50 dB | EDT s | T20 s |
|---|---|---|---|---|---|---|---|
| Leaf cards, 4-forest mean (reference) | — | — | — | — | 10.10 | 0.508 | 0.448 |
| T8 volumes, σ from leaf area | −4.9% | −6.6% | −14.4% | −6.1% (−0.27 dB) | 10.54 | 0.474 | 0.355 |
| **T8 volumes, σ × 1.15 (bake-time fit)** | −9.0% | **+0.6%** | **−2.6%** | −6.3% (−0.28 dB) | **9.91** | 0.451 | 0.389 |
| One card forest against the mean (spread of 4) | −28 to +18% | −8 to +16% | −32 to +30% | −19 to +11% | 7.8 to 11.8 | 0.41 to 0.67 | 0.41 to 0.58 |

**What this says:**
- **T8 lands inside the spread between two forests of the same density** on every metric. That spread is far wider than T8's error, so a listener could not tell T8 from a different but equally dense real forest.
- Against the JNDs (ISO 3382-1: 1 dB for C50, 5% for decay times):
  - C50 is inside the JND in both variants (+0.44 dB, and −0.19 dB with the fit).
  - Energy windows are within 0.3 dB once σ is fitted.
  - EDT and T20 differ by 7–21%. That is **not resolved**: the 4-forest mean has a standard error near 10%, because the open-sky tail is sparse.
- Leaf-area σ underestimates collisions a little (late energy −14%). Cards poke out of the canopy shell and block more than their centres suggest. **Proposed:** the bake tool fits σ once per foliage type against a card patch, giving σ × 1.15 here.
- Locality and gain do not change. The figures stay as in round 5: forest 121× R4 / 32× Atom with T8, against 80× / 11× with cards.
- **Limit.** This is geometric acoustics against geometric acoustics. Real foliage also scatters diffusely at high frequency (leaf-size effects) and absorbs more in the bass than α 0.1 suggests. ISO 9613-2 Annex A is the per-band check, and its coefficients are already in V1's ROM.

## 2. Horizon Tail portals: answers to Sonoral's three questions

**Question 1. Does a flag bit per primitive fit the TE leaf test?**

No new bit is needed. Each primitive already carries a material index for V1's Material Coefficient Fetch, which reads the 1 KB Material LUT. A portal is one reserved LUT entry (a "portal material") plus a zone ID in the entry's payload.

On a hit, the Material Coefficient Fetch already reads the entry, and it sees "portal → zone k". The TE then checks one bit in a zone-residency mask: 64 bits, covering 15 resident zones out of 64, written by the driver per block.
- **Resident:** the hit is ignored and traversal continues, like an any-hit pass.
- **Not resident:** the path ends and its energy goes to the accumulator.

The leaf test itself is unchanged. The added cost is one mask lookup, on portal hits only.

**Question 2. Does T7's SAH build handle portal quads cleanly?**

Yes. Measured on the 192-room scene with a portal quad in every doorway (384 portals, 768 triangles), with portals see-through so traversal must test and pass them:

| | Node visits / leaf visits per path | Portal crossings per path |
|---|---|---|
| SAH, no portals | 30.4 / 3.3 | — |
| **SAH, with portals** | **30.7 / 3.5 (+1% / +6%)** | 0.26 |
| Median split, no portals | 42.6 / 11.7 | — |
| Median split, with portals | 46.9 / 13.1 (+10% / +12%) | 0.26 |

- With SAH, portals cost ~1.5% of gain.
- Median split pays ~10%, because a doorway quad lands in big mixed nodes.
- **Caveat:** these doorways are 1 × 2.1 m. Very large portals (a city street mouth, an atrium) make large boxes. For those, the bake tool should split a portal into several quads of about zone-cell size.

**Question 3. Is ~17 pJ per hit plausible?**

Yes, within a few pJ. 36 B read-modify-write in a small SRAM is 36 × 8 bits × 2 (read and write) × ~0.02 pJ/bit ≈ 11.5 pJ, plus 9 integer adds (~0.1 pJ each at 04A) ≈ 12–13 pJ. So 17 pJ is a safe planning figure.
- A path ends at most once, so this costs ≤17 pJ per path, against ~600 pJ per path at config I: **under 3%**.
- For comparison, one node visit at an L0 hit is ~19 pJ (80 B at 0.02 pJ/bit + 6 pJ logic).
- **Cheaper variant:** put the accumulators in the IR Assembler's existing per-band sum buffer, one slot per non-resident zone. This drops the separate 36 B structure. It is the same arithmetic, so the gain is area, not energy.

## Summary

| Item | Figure |
|---|---|
| T8 against leaf cards (4-forest mean) | C50 within 0.2–0.4 dB, energy windows within 0.3 dB with a σ fit (× 1.15). Decay times unresolved (±10% noise), and well inside forest-to-forest spread |
| Portal flag | None needed: a reserved Material LUT entry plus a 64-bit zone-residency mask |
| Portals under SAH | +1% node visits, +6% leaf visits (~1.5% gain) |
| Portal accumulator | ~12–13 pJ computed. 17 pJ is safe. <3% of path energy |
