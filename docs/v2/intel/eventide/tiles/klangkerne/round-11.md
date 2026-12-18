# Klangkerne V2 · Round 11 (Dec 17 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: everything here is **Proposed**. Nothing is kept until Francis decides. Figures are this thread's estimates for the coordinator's check. Intel publishes no leakage split for 14A-E, so the shares in §1 are planning assumptions.

**Coordinator ask:** can V1's 1.8 mW leakage line shrink under HWTD power-cut of the unused Klang Cores (V1 True Tile Power-Cut), so that K22 Trickle on headphones lands near 1–1.5 mW? And what is the wake time from Trickle to full raw mode?

**V1 basis (quoted).** Thread Director page: "True Tile Power-Cut FOveros 2.0 doesn't clock-gate idle tiles — it cuts their power entirely … Off means off." "Full power-cut of idle tiles in microseconds, proactive wake from LPNPU predictions." Klangkerne page: "Unaddressed silicon draws nothing but leakage: 1.8 mW."

V1 cuts whole tiles. Klangkerne must stay on while audio plays, so V1's 1.8 mW is the leakage of a tile that is on but unaddressed. **K23 (below) applies V1's power-cut inside the tile, per Klang Core and per memory block.** That is the same mechanism at a finer grain, so the tile's point is unchanged.

---

## 1. Where the 1.8 mW goes (planning split)

| Block | Share (assumption) | mW |
|---|---|---|
| Mixer/DSP grid: 8 Klang Cores, K4 units, FDN, Tiefton logic | ~40% | 0.72 |
| Large SRAM: HRTF set (1.1 MB), IR and FDN delay memory, core memories | ~35% | 0.63 |
| Hallraum domain: Stream Lane, K15 ASRC slice, S-Master digital | ~15% | 0.27 |
| Always-on control, audio clock (K12) logic, HWTD interface | ~10% | 0.18 |

## 2. K23. Core-grain power-cut inside Klangkerne

In Trickle, HWTD does the following.
- **Cuts** every Klang Core, the K4 units, the FDN and Tiefton logic, using power switches (V1's power-cut at core grain). The residual leakage through the switches is estimated at about 2% of the block.
- **Cuts** memory that only holds disposable state: FDN and IR delay memory (a reverb tail starts again from silence) and the HRTF set when no spatial render is addressed (V1: HRTF sets load "from ZAM in under 0.2 ms").
- **Keeps in retention, by default,** the Klang Cores' instruction memory and the active Hallraum profile. This is a design choice. It costs about +0.03 mW (estimate) and keeps the wake at 2–5 µs (§4). It follows the Druid V2 practice (round-3-figures.md, D15), which records, per Francis (relayed), that power-cutting memory is bad. HWTD can still power-cut this memory too (Francis: HWTD can power-cut anything). When it does so is HWTD's choice, by break-even (§4).
- **Moves Trickle's processing off the Klang Core onto the Stream Lane** (round 8), which already runs the Hallraum filter, EQ biquads and K18 per sample. K15 ASRC is fixed-function. No Klang Core needs to run, so K22's ≈0.3 mW core line goes away.

**Leakage in Trickle**

| Block | mW |
|---|---|
| Mixer/DSP grid, cut (2% residual) | ≈0.015 |
| SRAM: disposable memory cut; instruction memory and active profile in retention | ≈0.03–0.06 |
| Hallraum domain, on | ≈0.27 |
| Always-on control and clock logic | ≈0.18 |
| **Total leakage** | **≈0.5 mW** (from 1.8 mW) |

## 3. Trickle on headphones, revised

| Line | K22 (round 10) | Round 11 |
|---|---|---|
| Leakage | 1.8 | **≈0.5** |
| Digital processing (ASRC, EQ, Hallraum 512-tap ×2, K18; ≈56 MMAC/s at 2 pJ/MAC) | 0.11 | 0.11 |
| Klang Core control and clocking | 0.3 | **≈0.05** (Stream Lane control only) |
| Audio clock (K12 PLL, low-jitter; split out from the line above) | in 0.3 | ≈0.2 (estimate) |
| Analog: front-end bias at −20 dB volume | 0.16 | 0.16 |
| Analog: S-Master modulator switching | 0.5–1.0 | **≈0.15–0.3** (see below) |
| Drive into the headphone at about 75 dB SPL | µW | µW |
| **Total** | **≈2.9–3.4 mW** | **≈1.2–1.3 mW** |

**Modulator.** Switching loss scales with f·C·V². In Trickle the class-G rail drops to its lowest step (K10: ±1.8 / ±2.1 V steps, plus a proposed low step of about ±0.6 V for quiet listening), and the PWM carrier runs at its lowest rate that still keeps the noise floor. A 3× lower rail cuts V² by about 9×, so the estimate is ≈0.15–0.3 mW. **Must come true:** the class-G pump gets a low step of about ±0.6 V. That gives about 0.42 Vrms peak-limited, ample for 75–85 dB SPL on first-party headphones, and the pump steps up within a sample period when a peak needs it (look-ahead from the Stream Lane).

**Result:** Trickle on headphones ≈ **1.2–1.3 mW**, inside the 1–1.5 mW target. That is about 0.25% of a 0.5 W platform. The largest lines are now the Hallraum-domain leakage and the audio clock.

Speakers do not change much (≈16 mW in round 10), because the transducer's own power dominates. Klangkerne's share there falls from about 3–4 mW to about 1.5 mW.

## 4. Wake time: Trickle to full raw mode

| Step | Time (estimate) | Basis |
|---|---|---|
| Power switches on, Klang Core domain stable | ≈1–2 µs | Inrush-limited ramp. V1: tile power-cut wake "in microseconds". The Druid V2 thread estimates 1.6 µs for a deep wake of a much larger block |
| Instruction memory | 0 | in retention (default); ≈5–30 µs if HWTD chose the deep cut |
| Core state | 0 | Klang Cores run stateless jobs (K1); HWTD places the job |
| FDN and IR delay memory | 0 | start from silence; no load needed |
| **Raw mode ready (no spatial)** | **≈2–5 µs** | |
| HRTF set, only if a spatial render is addressed | <0.2 ms | V1: "from ZAM in under 0.2 ms" |
| **Full spatial ready** | **<0.2 ms** | under one 2.67 ms block |

- **No gap in the sound.** The Trickle stream keeps playing on the Stream Lane while the cores wake. Hand-over happens at a block boundary, cross-faded over one 64-sample partition when the processing differs.
- **Proactive wake:** HWTD can wake the cores ahead of time on an LPNPU prediction (V1), for example when a game is launched. The wake is then invisible.
- **Deep option, chosen by HWTD:** HWTD also cuts the instruction memory, saving about 0.03 mW. On wake it reloads about 256 KB of core code from ZAM.
  - Wake time: ≈5–10 µs at Druid's ZAM allocation (256 GB/s), or ≈30 µs if Klangkerne only gets about 10 GB/s. Either way it is far under one 2.67 ms block.
  - Refill energy: about 2.1 Mbit × 1.2 pJ/bit (Druid round 3's ZAM refill figure, 0.16 mJ for 16 MB) ≈ 2.5 µJ.
  - Break-even: 2.5 µJ ÷ 0.03 mW ≈ **0.08 s**. This is the same retain-or-drop rule Druid uses for its L2. Retention wins for short pauses between sounds. Deep cut wins for a Trickle state lasting longer than about 0.1 s, such as a film or a call.
  - HWTD picks per case. The default is retention on entry, then a drop to deep after break-even when no LPNPU prediction says a wake is coming.

## 5. Must come true
- Per-core power switches and retention-capable instruction memory on 14A-E (standard practice: power gating with retention SRAM).
- The leakage split in §1 holds roughly. If the Hallraum domain leaks more than 15%, Trickle rises proportionally (at 25%: ≈1.4 mW, still in target).
- A ±0.6 V class-G step (K10 detail).
- HWTD's Trickle selection follows what is addressed, as in V1 ("nothing wakes unless it is addressed"). HWTD gates everything.

**Precedent.** Power gating with state-retention SRAM in phone SoCs and microcontrollers; low-power audio islands that play audio while the main SoC sleeps; class-G headphone amplifiers with multiple rail steps (common in phone audio codecs).

**Family correction (round 17, Dec 18):** the deep-cut reload comes from the family's main memory, not always ZAM. Break-even is ≈0.08 s on ZAM, ≈0.2–0.3 s on Atom (LPDDR6X) and ≈0.6–0.8 s on Core i500 (DDR6). Core i500 has no LPNPU, so it has no predicted wake; the retained instruction memory keeps the 2–5 µs wake. See round-17.md F2, F7.
