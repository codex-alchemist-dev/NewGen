# Round 211: DBG1 third pass (cross-tile trace hub, global timestamp, Jank Ledger trigger)

Rank 7. Research only, proposed; Francis decides.

## The assumption that could move
r156: without the proposed F3 comb clock, sub-ns cross-tile ordering would come from a two-way exchange on each deterministic fabric link (PTP at package scale, A). That assumes link latency stays fixed after calibration.

## New evidence
- UCIe 3.0 (Aug 2025; Synopsys IP blog) adds **runtime recalibration** ("allows links to adapt to drift and environmental changes during operation"), **deterministic priority messaging over sideband channels**, sideband reach to 100 mm, and early firmware download. No timestamp or time-sync feature is named.
- Two consequences for DBG1:
  1. Deterministic priority sideband gives a bounded-latency channel for the sync broadcast (the Qualcomm-style preload-and-pulse from r156), which helps.
  2. Runtime recalibration can shift a link's latency mid-run. So the two-way offset measurement must re-run after every recal event (the link layer knows when it recalibrates, so this is a trigger, not a search). Without that, cross-tile ns ordering would silently drift. (A, design rule.)

## Verdict
- New design rule for the non-F3 fallback: re-measure tile offsets on every link recalibration and stamp a "sync epoch" in the trace. DBG1's main job (µs frame-level jank capture) is unaffected.
- Note: the electrical UCIe link is the fallback/partner path; tile-to-tile data in Eventide is photonic (FOveros 2.0), where the same rule applies to any retune of the optical link.
- Confidence kept at 0.9. Rank 7 holds; top 10 unchanged.
