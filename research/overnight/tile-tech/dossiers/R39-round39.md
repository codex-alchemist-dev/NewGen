# Round 39: audio (Klangkerne, Sonoral/SoRT, AcoustX) against physical limits (proposed, research only; not V2)

V1 read first (baselines and V1's own "Design Debts" in dossier 19). S1-S5 and round-2 R2-AUD-1 are not re-proposed. V1 rejected using the iGPU RTU for audio: not re-proposed.

## Checks (C97, sims/round39_audio.*); per-ray step counts are assumptions
**Ray budget.** V1's TE does 96M ray-steps/s, which is 256k steps per 2.67 ms block. At ~20 steps per bounce and 8 bounces:
| Sources | Rays/source/block | Rays after 50 ms | After 100 ms | Energy-response noise |
|---|---|---|---|---|
| 8 | 200 | 3,750 | 7,500 | 1.2-1.6% |
| 32 | 50 | 938 | 1,875 | 2.3-3.3% |
| 64 | 25 | 469 | 938 | 3.3-4.6% |
- Holds if impulse responses accumulate across blocks (the response converges over ~50-100 ms, while V1's 6.4 ms motion-to-ear path is the direct/early part). At 64 sources the late tail is ~4% noisy, below the ~1 dB (~12%) audibility of reverb-level changes.

**S5 laptop crosstalk cancellation, sized.** Speakers 30 cm apart at 60 cm (±14°), ipsi/contra delay 0.26 ms. The 2x2 inversion peaks near 1.9 kHz: +5.7 dB with contralateral head-shadow 0.7, +12.7 dB at 0.9 (worst case). With frequency-dependent regularization (BACCH practice) the boost stays ~6 dB, which is laptop-speaker headroom, not a showstopper. Head-position tolerance at 6 kHz is ~1.4 cm, and webcam tracking at 30 ms latency adds ~0.6 cm at 20 cm/s head motion. S5 holds.

**Power/latency:** V1's 412 mW peak / 118 mW benchmark / 6.4 ms are untouched by these checks. S1 Wave Lane (~17 mW) remains the largest addition.

## Item (proposed; what must come true)
**R39-1 · Audible-first ray allocation.** The TE hands its 256k steps per block out by audibility (loudness × proximity × change rate), not evenly across sources. Quiet, far, static sources get few rays and long accumulation; a nearby explosion gets most of the block. At 64 sources this brings the 2-4 audible ones to the 8-source quality (~1.5%). Must come true: the IRA (V1's impulse-response block) keeps per-source accumulation state across blocks; scheduling lives in TE firmware. Same "budget by importance" idea as the HWTD, applied inside SoRT. Small.
