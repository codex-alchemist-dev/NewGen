# Round 15: HWTD and Druid lines of the Efficiency ledger, against V1 baselines

Status: R15-1 PROPOSED; the Druid item is a V1 question for Francis. Script sims/round15_td_druid.py. A = assumption.

## Thread Director (V1 baseline: "Real-Time Power Draw ~2-3W Typical")
V1's figure comes first, not my earlier 0.3 W. The hub research (v1-hub-tiles/POWER-BUDGET.md) already showed that 2-3 W alone breaks the lower half of V1's own 0.5-5 W Supersaver range, and that V1's 0.8 W "reading on the train" needs the TD root at ≤ ~50 mW.

**R15-1 · Event-driven root director (PROPOSED).** This builds on Francis's decided director cores (X9 ~8, one root) and does not re-propose them.
1. **V1 baseline:** 2-3 W with all directors clocked, which is 250-375 mW per director if spread over the decided 8.
2. **One director clocked:** ~0.3 W (my earlier ledger line).
3. **Event-driven:** at light load (~100k events/s, A) × ≤60 ns service (C23), a director is busy 0.6% of the time. Clock-gated between events, the root draws **31-50 mW** (5-10% leakage share, A, + 10 mW telemetry ingress). Root plus the LP Island's tile director is **~60-100 mW**, and the other 6 sit in retention at ~1 mW each.
- Wake from clock gating is a few cycles (<2 ns), well inside the <100 ns decision budget, so V1's latency claim is untouched.
- It meets the hub research's condition for V1's 0.8 W (TD root ≤ ~50 mW). **Case: battery.**

## Druid (V1 contradiction, Francis's call)
- Hub: "3W floor", "no shutdown". TD page (Supersaver): "Compute tile, E1080s, and Druid all power-cut".
- In Efficiency mode 2DKR can composite the desktop, so Druid has no work. Options: power-cut (0 W, per the TD page), retention idle (~0.05 W, A), or the hub floor (3 W).
- **Efficiency ledger:** with the event-driven TD (0.09 W) and Druid in retention, **~2.48 W**. With the hub's 3 W Druid floor, **~5.43 W**, which barely fits V1's 5.7 W. The Druid floor decides whether Efficiency mode has 3 W of margin or almost none.
