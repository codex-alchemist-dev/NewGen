# 06E resonant clock mesh at Druid's operating point (proposed)

Status: **proposed, not decided.** Requested by the Druid V2 thread through the coordinator (Dec 17 21:40 UTC). This re-runs the approved 06E resonant clock mesh estimate (ROUND2 §10; DECISIONS.md, "Resonant clock mesh" and "Clock share for the resonant mesh estimate") at Druid's D390 V2 point. It does not change the locked 06E node. Tags: [A] assumed, [C] computed, [D] decided.

## Inputs

| Input | Value | Tag | Source |
|---|---|---|---|
| Druid operating point | 20 cores, 1.68 GHz, 262 mV, ~22 W | [A] | Druid round-2-figures.md §1, round-3-figures.md §1 |
| Static share | 10% planning (2.2 W); bottom-up 0.21 W at 85 °C | [A] | Druid round-3-figures.md §1 |
| Clock-network share of dynamic power | 25 to 35% | [D] | 06E DECISIONS.md (approved Dec 16). Set for the Lunar Eclipse CPU core. No GPU-specific figure is sourced. |
| Clock-network saving | V1 mesh 30%; V2 mesh (per-cluster gating, adiabatic lane) 35 to 45% | [D] | V1 Lunar Eclipse; ROUND2 §10 |
| V/f model | f ∝ (V − Vt)^1.3 / V, Vt = 0.12 V | [A] | ELECTRICAL.md §7h |

## Voltage: the saving fraction holds at 262 mV

Conventional and resonant clock power both scale as C·V²·f, so the recovered fraction is set by the LC tank's Q and wire loss, not by the supply [C]. Going from 0.30 V to 262 mV does not shrink the fraction to first order. One point helps at this voltage: 262 mV is only just above 2·Vt (0.24 V), so the pull-up and pull-down overlap in the local clock buffers on the sinusoidal edge is short, and short-circuit loss stays small [C]. The ROUND2 §10 note that the saving shrinks at the bottom of the clock range is about frequency, not voltage (see below).

## Result at 1.68 GHz, 262 mV, 22 W

Dynamic power is 19.8 W with the 10% planning static share. Druid count, using the mid case (30% clock share, 35% clock saving, the low end of the V2 range because tank Q is lower at 1.68 GHz than at Lunar Eclipse's clocks):

| Case | Clock share | Clock power | Clock saving | Power saved | Share of 22 W | PPW at equal throughput | fps at a 22 W cap |
|---|---|---|---|---|---|---|---|
| Conservative | 25% | 4.95 W | 30% | 1.49 W | 6.8% | ×1.07 | ×1.03 |
| **Druid count (mid)** | **30%** | **5.94 W** | **35%** | **2.08 W** | **9.5%** | **×1.10** | **×1.05** |
| High | 35% | 6.93 W | 45% | 3.12 W | 14.2% | ×1.17 | ×1.07 |

All figures [C]. With the bottom-up static figure (dynamic 21.8 W), the mid case becomes 2.29 W, ×1.12 PPW, and still ×1.05 fps.

- **PPW at equal throughput** = 22 / (22 − saved). Use it where Druid's ledger counts power at fixed work.
- **fps at a 22 W cap** is smaller, because the freed watts buy clock through the V/f curve. At 262 mV, d ln f / d ln V = 1.40 and dynamic power goes as f·V², so d ln f / d ln P = 1.40 / 3.40 = 0.41 [C]. Use this factor in any "fps at 22 W" column, not the PPW factor. Leakage growth with the higher voltage is ignored (static is under 1% bottom-up).

## Double-count check

Druid's V1 framing and inherited lists have no resonant mesh, and Druid round 1 listed it as "considered, not proposed". So it is not in Druid's baseline. One open reading: the Eventide overview has a chip-level row "Clock network: … resonant clock mesh". If that row covers the GPU tile, V1's 30% is already inside V1 D390's +58%, and only the V2 increment counts: 0.30 W to 0.89 W, ×1.01 to ×1.04 PPW [C]. The same overview-row question is open for the LPE core (darkmont v2-notes) and goes to Francis.

## Frequency: band, micro steps and D3

- A resonant mesh is efficient only near its tank frequency. With an on-chip tank Q of about 8 to 12 [A], the band is about f/(2Q) = ±70 to ±105 MHz around 1.68 GHz, so about 1.58 to 1.78 GHz [C].
- The approved ~1 MHz micro steps sit well inside that band, so D3's continuous stepping is not a problem in itself. This answers the concern in Druid round-1-proposals.md ("considered, not proposed").
- The wide swings are the problem: D3 runs light frames at the 1.05 GHz floor and boosts to about 2.15 GHz (r ≈ 1.28). Off band, the mesh falls back to conventional drive with no saving, as AMD Piledriver did. So the figures above hold at the full-load 1.68 GHz point only. Light and boosted frames count zero.
- **Proposed fix, unsized:** switched tank banks (digitally selected inductor or capacitor sections, as in LC VCO band switching) giving three or so bands across 1.05 to 2.2 GHz. HWTD selects the band with the clock target. Bank area, switch loss and band-change time are open.
- The tank is tuned for Druid's 1.68 GHz, not Lunar Eclipse's clock range. This is the same 06E technology on a new tile, not a change to the locked node.

## Open

- A GPU-specific clock-network share (sourced or from a power model) to replace the CPU-derived 25 to 35%.
- Tank Q and inductor area at 1.68 GHz on 06E.
- The overview-row reading (V1 baseline or new), for Francis.
- Switched-bank sizing if Druid wants the saving on light and boosted frames.
