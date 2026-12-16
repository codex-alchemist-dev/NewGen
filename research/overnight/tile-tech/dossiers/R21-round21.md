# Round 21: the Thread Director in true standby (Atom/phone Connected Standby, X9 lid closed)

Status: PROPOSED. Script sims/round21_director_standby.py. A = assumption.

**Gap found:** R15-1 (event-driven root director, 31-50 mW) was sized for X9 light load with an LPE core running. On a phone in Connected Standby, the missing-tiles PH1 budget is ~10 mW for the whole SoC and has no Thread Director line. R15-1 as sized would be 3-5× that whole budget.

## R21-1 · Director deep sleep with a µW wake controller — PROPOSED
- When nothing is runnable (Connected Standby, X9 lid closed), the director core (Atom: 1, decided) parks its state in 06E ferroelectric NV flops (kept for 06E per project notes), which hold at 0 W, and powers off.
- An always-on wake controller in the PSM/LP Island (RTC + interrupt aggregator, ~30 µW, A) wakes it on a modem DRX page, an A2 batch, a push notification or a GNA wake word.
- Each wake: ~1-10 µs to power up and restore (A), then the director runs as usual. V1's <100 ns decision claim applies once it is awake. In standby nothing is latency-critical, because A2 and GNA buffer their events.
- **Average:** wake controller 30 µW + wakes ~3 µW (DRX 1.28 s at 100 µs, A2 ~4/s at 50 µs, 12 pushes/h at 2 ms; Atom director 10 mW active, A) ≈ **33 µW, 0.3% of PH1's 10 mW**.
- **X9 lid closed:** root 31-50 mW (R15-1) → ~0.03 mW. The 0.8 W reading case still uses R15-1, because an LPE core is running.
- **Modes:** R21-1 (standby, nothing runnable) → R15-1 (light load, event-driven) → fully clocked directors (V1 "~2-3W Typical" under load). All three are policy on the decided director cores. **Case: battery (Atom/phone and X9).**
- Cross-ref missing-tiles: PH1 (gives the TD a line of ~0.03 mW), A2 (wake source) and C7 (NV flop retention on 04A/14A-E; on 06E it is the kept FE NV flops).
