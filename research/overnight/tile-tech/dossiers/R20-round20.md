# Round 20: one table across every V1 power mode (X9)

Status: synthesis of rounds 8-19; all items PROPOSED. Each cell says what the proposal buys in that mode, with its check.

| Proposal | Supersaver 0.5-0.8 W | Efficiency 5.7 W | Balanced 55 W | Performance 176 W | Unleashed 2 kW (dock) |
|---|---|---|---|---|---|
| R4-4 06E-M ≥10× retention | **ZAM SR 1.29 → 0.13 W; makes 0.8 W true** (C18, C75) | — | — | refresh loss small (ZAM ~80 °C) | refresh loss 20 → 2% at 42 TB/s; −0.8 K (C29, C67) |
| R15-1 event-driven root director | **TD 2.5 → 0.08 W** (C73, C75) | ~0.3 → 0.09 W (C73) | small | small | none (directors busy) |
| R10-1 (+R11-1, R12-1*) ZAM power-down | (ZAM in SR) | **ZAM idle 6.4 → 1.3-1.8 W; makes 5.7 W true** (C66-C70) | 6.4 → 3.8 W (C78) | small | none |
| R4-5 IVR + bypass <300 W | bypass: 0 | bypass: 0 | **bypass saves 7.5 W vs in-path** (C78) | **bypass saves 5.4-25 W, 1.7-7.4 K** (C39) | **required: 100.7 °C at 97%** (C67) |
| F1 athermal rings + NV trim | **rings parked at 0.06 W vs 106 W** (C40) | as Supersaver | — | — | **required: 117.8 °C without it** (C67) |
| A2 Lane Dimmer + R13 Skeleton + near-threshold comb | dark mode (decided) | **fabric 1.0 → ~0.03 W** (C71) | 1.0 → ~0.4 W (C78) | — | — |
| R2-ZAM-1 cool bank steering | — | — | — | — | ZAM ≤95 °C (88.8 °C, C34) |
| A1 V8 Redline | — | — | — | — | ripple ≤0.8 K (C14) |
| N2 tree Draft & Verify | — | 38.4 → 8.1 mJ/token (C41) | same | same | ZAM decode 10 → 2.1 TB/s (C38) |
| R2-IPU-1 IGZO eSRAM | **0.3 W → ~5 mW** (C42, C75) | idle µW | — | — | — |
| LPNPU retention + R18-1 VAD mics | 0.3 → 0.03 W; mics 2.4 → 0.26 mW (C75, C76) | same | — | — | — |

*R12-1 awaits Francis's ruling on the never-gate rule.

## Reading it
- **Every V1 power figure on the X9 has a route.** 0.8 W: R4-4 + R15-1 + IPU/LPNPU (needs Druid power-cut, question 9). 5.7 W: R10-1 + R13. 55 W: bypass + R10-1. 176 W: bypass. 2 kW: IVR + F1 + retention.
- **F1 and the IVR (with its bypass) are the only items needed at both ends of the ladder.** F1 is required at 0.5 W and at 2 kW. The IVR is required at 2 kW, and its bypass is what stops it costing power everywhere below ~300 W.
- **Only three items sit at the top of the ladder alone:** R2-ZAM-1, A1 and the IVR's in-path stage.
