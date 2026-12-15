# Round 5: latency chains and cross-tile items (all PROPOSED; Francis decides)

## R5-1 · Event Overlay: game events at display rate (check C22)
- **V1 baseline:** XeLL Pro+ warps the finished frame to the newest input, so camera latency drops to ~3 ms even with 4× generation (C22). Game **events** (muzzle flash, hit marker, UI click feedback) still wait for the next rendered frame. Under interpolation that is ~45 ms against 27.6 ms native.
- **Proposal:**
  - Titles register small event sprites or vector glyphs through a new XeLL call.
  - On the input edge, the display tile composites them onto a **direct-scanout overlay plane**, a decided V2 display item, at the next refresh. It uses the decided direct HID-to-warp path.
  - The rendered frame later replaces them.
  - Click-to-feedback becomes ~4 ms at 240 Hz and ~1.5 ms at 1,200 Hz.
- **Precedent:** the hardware cursor plane (why the mouse pointer never lags), and NVIDIA Reflex 2 Frame Warp (camera only).
- **V1 coverage:** extends XeLL Pro+. It doesn't touch the frame-gen choices.
- **Verdict: PROPOSED.**

## R5-2 · Director cores need a fast path at storm load (check C23)
- With 372 cores, the decided ~8 director cores hold V1's <100 ns p99 up to ~100k scheduling events/s/core, provided each decision takes ≤60 ns.
- At 300k/s/core (interrupt storms, thread-pool bursts) the tail grows to ~220 ns, and 90 ns decisions go unstable.
- **Refinement of T2 Dispatch Ledger:** each director keeps per-class hardware run-queues. Routine wakeups (same class, same tile, idle core available) are served by the Ledger in ~10 ns without a director decision. Directors handle only migrations and DVFS/thermal calls, which cuts their load by an estimated 5–10× (assumption).
- **Scaling:** the director count per SKU (decided) sets throughput. The Ledger keeps every SKU's tail under 100 ns.
- **Verdict: PROPOSED.** Sim-backed requirement: ≤60 ns service plus a Ledger fast path.
