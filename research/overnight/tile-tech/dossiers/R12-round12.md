# Round 12: ZAM base-die domain idling + the full Efficiency-mode (5.7 W) ledger

Status: all PROPOSED. Script sims/round12.py (+ .out.txt). A = assumption.

## R12-1 · Base-die domain idling inside a powered stack — PROPOSED, FLAGGED FOR FRANCIS
**Framing (kept rule: "stacks are never gated: DVFS keeps the full capacity").** This is not stack gating. Every stack stays powered, every bit stays in place, and the refresh sequencer keeps running. Inside the base die, only clock and power domains that have no work go idle, and they keep their state in retention flops.
- Domains (A, of 0.25 W base-die active idle):
  - controller + refresh sequencer + PHY clock, 0.06 W: **always on**, clock-gated only.
  - access datapath/buffers, 0.09 W: retention idle, wake ~50 ns (A, fine-grain header switches). Inside the HWTD's <100 ns.
  - compute engines (stack cores R3-3, codec, decode Z3), 0.10 W: retention idle, wake ~0.5 µs. They are off the first-access path, used only for offload.
- **Result:** base die in fast power-down 50 → 18 mW/stack (−0.26 W ×8). ZAM stack in power-down 127 → 95 mW. Efficiency-mode ZAM **1.55 → 1.32 W**.
- **Question for Francis:** does idling power domains *inside* a powered base die (refresh, contents and capacity untouched) sit within the never-gate rule? If not, R12-1 drops and Efficiency-mode ZAM stays at 1.55 W.

## R12-2 · Efficiency-mode package ledger (V1 X9: 5.7 W on battery)
| W | Line |
|---|---|
| 1.32 | ZAM, 8 stacks: R10-1 fast power-down + R11-1 PHY sleep + R12-1 domain idling |
| 1.00 | FOveros 2.0 at the decided battery rung (~0.1 Pbps × 10 fJ/bit; demand-scaled, so lower at light load) |
| 0.90 | CPU: 2 light-load efficient cores (A) |
| 0.40 | Druid idle / 2DKR compositing (A) |
| 0.30 | HWTD director cores (A) |
| 0.25 | I/O + Killer keepalive (A) |
| 0.15 | Kache IGZO tiers + small hot tier (A) |
| 0.15 | PMIC/VR quiescent (A) |
| 0.10 | LP Island, LPNPU, GNA, sensing (C61) |
| 0.04 | Display engine + Event Overlay path (C25) |
| **4.61** | **vs V1 5.7 W: ~1.1 W margin** |

**Without the ZAM proposals:** active idle alone is 6.4 W, so the package lands at ~9.7 W, 4 W over V1. **V1's 5.7 W Efficiency figure is only reachable with ZAM power-down states.** R10-1 alone gets there (ZAM 1.76 W → ~5.05 W total). R11-1 and R12-1 add margin. The fabric (1.0 W) is now the biggest single line after ZAM, which points to round 13: demand-scaled fabric below the battery rung.
