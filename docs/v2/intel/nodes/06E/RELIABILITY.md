# 06E reliability: 30-year design point

Status: post-lock change, Francis card (Dec 16, 19:46 PH). Docs only. Internal working below the summary.

## Summary (product voice)

06E is designed to run for 30 years at use conditions, with at least 20 years as the floor. Cumulative failures stay at or below 0.1% over that life. Margin is built into the design, not added later. The chip keeps aging in check while it runs: idle islands recover, ageing monitors watch every island, and the voltage ladder steps up where an island has drifted. None of this costs performance or efficiency at runtime.

## Target

- Life: 30 years at use conditions (design point). Floor: 20 years.
- Cumulative failure: ≤ 0.1% over the life.
- Chip-wide rate: 0.001 / (30 × 8,766 h) = **3.8 FIT** [C].
- 06E share: **1.2 FIT** [coordinator allocation, Dec 16].

## Mechanisms and their FIT share

| Mechanism | Share (FIT) | How it is held inside the budget |
|---|---|---|
| Inversa matched-mode drift (C_fe/C_ox match over years) | 0.4 | Margin in the match; ageing monitor; idle recovery |
| SRAM Vmin drift | 0.4 | Vmin Ladder steps up per island on aging readout; spare-island redundancy |
| IGZO 2T0C threshold stability | 0.2 | In-poor IGZO channel (≤17% In) on the 2T0C tiers; 125 °C PBTI qualification |
| Regulator and output-mesh electromigration | 0.1 | Mesh sized to a stated average current density; via-crowding check |
| Other 06E mechanisms (retention flip-flops, Vault Ferro, cold registers) | 0.1 | Each covered by its own decided design |

Sum: 1.2 FIT. [C]

## Fixes included

0. **Back-bias re-tune (first fix, Francis card Dec 16 20:05 PH, "Both").** A thin buried bias layer sits under each island, like 04A's dynamic back gate. When an island ages, its threshold is re-tuned through the bias. The re-tune runs before any other step.
   - Targets the threshold drift behind SRAM Vmin drift. It does not correct the Inversa C_fe/C_ox match, which is a separate mechanism.
   - Open: the bias layer's cost, and its effect on standby leakage. At the 44 mV/dec swing in ELECTRICAL.md §2, a 100 mV bias shift moves Ioff by about 10^(0.1/0.0444) ≈ 180× [C, from A]. The bias range must be bounded to keep standby leakage inside the ≤1 pA/µm figure.
1. **In-poor IGZO channel** for the Kache 2T0C tiers. Read: arXiv 2412.07362 reports no detectable hydrogen-induced PBTI shift at 125 °C in the best case for ≤17% In. The 40% In channel degrades. Not measured on DRAM-relevant devices.
2. **Vmin-drift ladder step (fallback).** Used only when back-bias re-tuning runs out of range. The per-island Vmin Ladder steps up over life as aging readout shows drift. Read: a 2026 NBTI/HCD model (28 nm) shows read static noise margin falling 18% over 3,000 s in simulation. No lifetime Vmin number is sourced.

## Zero runtime cost

- **Idle self-healing.** BTI recovery runs in idle states. Idle time is not on the performance path. [design]
- **Back-bias re-tune.** Runs in idle or sleep states. Whether it can run without a performance cost during activity is open.
- **Ageing monitors.** Island Sense Mesh readings feed HWTD and the ladders. Their sensor cost is booked as shared HWTD telemetry (Francis, Dec 16 11:08 UTC), not as ladder overhead.
- **Fencing.** HWTD fences a unit only on a real failure. Twins and replaceable tiles apply to edge choke points, not to 06E compute or memory.

## Open items (internal)

- **Back-bias re-tune range and leakage cost** (above): open. The bias layer's area and cost are not sized.
- **The zero-cost claim and the ladder step do not fully agree.** Moving an island from 0.20 V to 0.30 V raises its energy per switch by (0.30/0.20)² = **2.25×** [C]. A step-up therefore costs energy on that island. The zero-cost claim holds only if steps are rare (aged islands only) or if the margin is set at design time. Francis to confirm which.
- **Ageing rates are not measured.** No source gives a 30-year drift number for the Inversa match, SRAM Vmin, or IGZO Vth at 105 °C Tj. The shares above are allocations, not results.
- **FIT data** does not exist yet for any of these mechanisms. The ≤ 3.8 FIT check is not yet possible.
- **Electromigration** has no sourced limit. The Sapatnekar 2026 paper (read, abstract only) gives no values. The OCP copper-sintering BGA paper is unread.
- **Retention at 105 °C.** The Sci. Adv. 2025 array figure is >100 s at room temperature only. The 85 °C figure is unverified.
- **Dropped:** the Inversa cycling-endurance line (10¹⁷ cycles) was based on full polarisation reversal. Matched mode is decided, so the line is removed. Dwell-Gated switching is not included, because it would add a performance cost.

## Sources

- Back-bias re-tune: Francis card (Dec 16 20:05 PH) picked "Both". The 04A dynamic back gate is the reference, per coordinator; not re-read here.
- Khakimov et al., Nanomaterials, 2022 (PMC9459922). HZO wake-up, fatigue and retention on TiN and Ru electrodes. **Read.**
- Kho and Ahn, 2025 (RSC, Lorentz-tail HZO). 93% retention after 10.8 years equivalent at 85 °C, under an assumed 1.0 eV activation energy. The paper is inconsistent on its cycle count (10⁵ vs 10⁷). **Read.**
- arXiv 2412.07362, "In-poor IGZO." **Read.**
- Sci. Adv., May 2025, DOI 10.1126/sciadv.adu4323. IGZO 2T0C array, above 100 s at room temperature. **Read.**
- NBTI/HCD coupling model, 2026 (PMC12843605). 28 nm SRAM margin shifts. **Read.**
- Sapatnekar, arXiv 2603.14318 (2026). EM review. **Read, abstract only.**
- OCP copper-sintering BGA for AI power delivery. **Unread.**

## Soft errors

Francis's card pick (Dec 16 20:36 PH). Radiation bit-flips are handled with free fixes everywhere, and with hardened latches only at a few choke points.

### Summary (product voice)

06E tolerates radiation bit-flips. Memories carry error correction and a scrubbing pass. Upsets are counted and reported to HWTD telemetry. The few control blocks where one flip could cost the whole chip use hardened latches. Ordinary logic keeps standard latches.

### Free fixes (no added area beyond the blocks named)

1. **ECC and scrub on memories.** Applies to the IGZO and ZAM gain cells and to SRAM. The correcting scrub and ECC are already planned for the cold tiers (LOW-VOLTAGE-0.2V.md, Heat-Aware Refresh Ladder; Kache tiers). No new hardware is added here. [design; not re-specified]
2. **Non-volatile flops.** Two decided or approved items apply, and the docs say which is which:
   - Retention flip-flops (TECH-STACK.md): decided. Ferroelectric flops in the core and LP Island keep state through sleep. An upset in a flop that is not in sleep is not covered by the non-volatile state, so these flops still need the normal logic protection.
   - Vault Ferro (TECH-PROPOSALS.md entry 1): approved by Francis (Dec 16 02:31 PH). Flops are written only at sleep. Write-on-sleep does not protect the live state during activity.
   - Neither item is a soft-error fix on its own. They keep state through sleep, not through a radiation strike during activity.
3. **Upset counters.** Counters report upsets to HWTD telemetry. They use the sensors already approved for HWTD. No new sensor area. [design]

### Hardened latches at choke points (only)

Radiation-hardened latches (DICE-style) are placed only at three choke points, where one flip could cost more than one island:

- HWTD director state.
- Regulator control.
- Clock and PLL control.

Coordinator estimate: a few percent of area in those blocks only, not derived. Ordinary logic latches stay standard. [coordinator estimate; not re-derived]

### Open items

- The DICE area figure is a coordinator estimate. It is not derived from a latch count or a cited source.
- Upset rates for the 06E process in the target environment are not in the repo. No FIT figure for soft errors is set here.
- Whether the ECC and scrub cover multi-bit upsets is not stated.
