# Round 96: TH2 assumption audit

Proposed research, not decided. Francis decides. G = grounded, A = assumption, S = speculative.

TH2 = online thermal-path resistance (R = ΔT/ΔP from ordinary power steps) + the HWTD "thermal ping" (a known step on an idle tile, undocked) + the dock ramp gate (live estimator, 5 sensor pairs). Sources: round12/21, round31/41, round61/66, round65/70, rounds 66-67.

| # | Assumption | Label | Check | Could it change the verdict? |
|---|---|---|---|---|
| 1 | On-die sensing resolves ~0.1 K (r12, r31) | **A, exceeds what Intel exposes today** | Intel's DTS is read out at **1 °C resolution** (Linux coretemp: "measurement resolution is 1 degree C"). Remote-diode parts reach 0.125 °C LSB raw and 0.031 °C filtered, at ±0.75 °C absolute (TI LM95231) | **Yes, for the undocked ping.** A 10 % path degradation shows as 0.30 K (small tile) or 0.80 K (ZAM), below a 1 °C step. ΔT needs resolution and low noise, not absolute accuracy, because offsets cancel. **Proposed requirement:** TH2 reads raw sub-0.1 K sensor codes (precision diode/ΔΣ readout at the ping tile and ZAM stacks), not the 1 °C register. That is cheap and has shipping precedent in discrete sensors |
| 2 | Dock RTDs 0.05-0.1 K rms at 1 kHz (r65, r67) | G-derived | Analog Devices RTD ~7 mK at 10 sps scales to ~70 mK at 1 kHz (r67, verified) | No |
| 3 | Power known to ±1 % from regulator telemetry (r65) | A | Per-rail current sense is folded into PW5/PH5 (r12). Shipping PMIC telemetry is typically a few %, not stated here | Small. ±3 % power error gives ±3 % on R. The 2.4× abort line has wide margin; trend detection (10 %) needs repeated pings |
| 4 | Dock chain 0.0023 K/W, contact τ ~119 ms, skin 52 J/K (r61, r65) | A/S, derived from the coordinator's canon VC-fin dock and thermal-gate design | Not public hardware | Only the timing. The ramp gate fits the 1 s canon at these values; a slower VC (τ ≫ 300 ms) would push abort decisions later (r61 trade-off, already flagged) |
| 5 | Die-to-VC ~0.15 K/W per small tile, ZAM ~0.4 K/W (r31) | A | Not checked against HotSpot per tile | Moderate. Halving R halves the ping signal (0.15 K). Still detectable with #1's requirement and ~25-ping averaging (5×, r12) |
| 6 | Ping = 20 W step on one idle tile (r31) | A | 20 W on a laptop idle tile is fine. **On a phone a 20 W step is impossible.** | Scaling note, not a verdict change. A phone ping of ~1-2 W against a higher die-to-chassis R (several K/W, A) gives a comparable ΔT. Proposed: ping power scales per family (laptop ~20 W, phone ~1-2 W) |
| 7 | Lumped path; lateral faults need several pairs | Addressed | r66: 5 pairs catch a half-pad gap one pair misses | No |
| 8 | Precedent for online thermal-path degradation monitoring | G (research) | Power-electronics literature monitors solder/thermal-path degradation from a few sensors plus known power (Nottingham, Warwick, NREL theses and reports). arXiv 2508.10515 estimates solder degradation at ~1-4 % area MAE with ±1 K junction noise, **in simulation only** | Supports the method. No CPU ships it, so TH2 stays a NewGen addition |

## Verdict
- The dock ramp gate holds: its sensors (#2) are grounded and the signal at 2 kW is large.
- The undocked ping holds **only with requirement #1**, a sub-0.1 K raw readout. Today's 1 °C DTS register cannot see a 10 % TIM or VC change. That is a firm, cheap requirement, not a blocker.
- Phone ping power scales down (#6).
- **Confidence: keep 0.85.** #1 is solvable with known parts, and the dock half, which carries most of TH2's value, is unaffected. No re-rank.

## Edits
- None outside this round. The HANDOFF dock rules stand. The appendix and README note the sub-0.1 K readout requirement and the per-family ping power. SOURCES entry.
