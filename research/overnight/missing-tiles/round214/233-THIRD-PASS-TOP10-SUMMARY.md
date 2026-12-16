# Round 214: third pass on the value top 10 (rounds 205-214)

Research only; everything here is proposed. Each top-10 item had a first audit and a second pass. The third pass checked the one assumption that could still move, against a fresh 2026 source.

| Rank | Item | Assumption checked | Fresh 2026 evidence | Result |
|---|---|---|---|---|
| 1 | B1 | ChkTag tag geometry | Intel "x86: Simplifying LAM" patches (Feb-Apr 2026, LWN 1059658): "ChkTag will use 4-bit tags" | Width now G; granule still A. Wide-tag risk gone |
| 2 | TH2 | Sub-0.1 K on-die sensor | ISSCC 2026 21.4 (TU Delft): 0.05 °C (3σ), background-calibrated | Now G. NPN front ends go on 06E/14A-E, not 2D-CFET 04A |
| 3 | MF4 | eMRAM tied to mature nodes (Q22 physics side) | Samsung 8 nm MRAM (Feb 2026), 5 nm cell (VLSI Jun 2026, to 150 °C) | No node constraint from physics; Q22 stays Francis's |
| 4 | AUD1 | 2 pJ/MAC audio DSP | Cadence HiFi 1: relative gains only (14-63 %) | Still A; ≥28x margin carries it |
| 5 | TH1=T4 (M) | 3-6 K between-sensor hotspot gap | Blackwell RTX 5070 Ti: 107 °C hidden hotspot vs ~68 °C reported | Conservative; expose the virtual hotspot to the OS |
| 6 | ST4+ST5 | OS path (HW BitLocker) | Panther Lake HW BitLocker ships (CES 2026), up to 70 % CPU-cycle saving, keys in an in-SoC store | G; same design as ST4 |
| 7 | DBG1 | Fixed link latency for two-way time sync | UCIe 3.0 runtime recalibration + deterministic sideband | New rule: re-measure offsets on every recal, stamp a sync epoch |
| 8 | XB6 | ≤1 ms P2P service period | 802.11bn (Wi-Fi 8): P2P TXSPG/Co-CR, -25 % p95 goal, cert Dec 2027 | Helps; sub-2 ms stays S |
| 9 | A3+MF1 | Aging/in-field features Xeon-only | Intel BFF driver (Aug 2026) for a new bitfix filter, Diamond Rapids first | Client gap stands; filters need an agent (fits A3) |
| 10 | PW5+PH5 | −20 °C resistance ×3.5 | MSR 2026 (NMC811, 15-55 °C), Batteries 2025 (figure only) | Still A; sensitivity carries it |

**No confidence changed, no re-rank, top 10 unchanged.** MORNING-BRIEF (852 words) and HANDOFF (708) are untouched.

Design rules added in this pass (proposed): BJT sensor front ends off 04A (r206); virtual hotspot exposed to the OS (r209); time-sync re-measure on every link recal/photonic retune (r211); A3 agents manage hardware error filters (r213).
