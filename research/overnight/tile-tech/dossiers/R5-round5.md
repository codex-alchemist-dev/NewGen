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

## R5-3 · Audio Late-Latch (Klangkerne/SoRT) — PROPOSED
- **V1:** Sonoral motion-to-ear 6.4 ms (motion event to transducer drive), 128-sample blocks at 48 kHz (2.67 ms). No sub-block pose path in V1 text.
- **Waterfall check (C43):** the 6.4 ms is fully explained by IMU age + one compute block + one output block + codec. The two 2.67 ms blocks are 83% of it.
- **Idea:** the audio twin of the GPU late-latch/late-warp (decided V2 display items). Keep impulse-response updates at the 2.67 ms SoRT heartbeat (unchanged). Render sources into a 3rd-order ambisonic bus, and rotate that bus by the freshest head pose plus binaural decode in 32-sample sub-blocks with a 2 kHz IMU. Motion-to-ear drops to ~2.2 ms (16 samples: ~1.3 ms). Cost ~0.41 GMAC/s per listener, ~0.4 mW in a small fixed unit beside the BDU.
- **Why it matters:** it compounds with S3 Motion Cue (dynamic front/back cues work better with fresher pose), and it holds for VR and the CRT-VR headset.
- **Limit:** Bluetooth LE Audio adds ~17-20 ms. For wireless, the rotation should run at the earbud with its own IMU, and Klangkerne sends the ambisonic bus plus pose metadata.
- **Case:** both.
