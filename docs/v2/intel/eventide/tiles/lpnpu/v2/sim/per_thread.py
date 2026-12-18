"""Per-thread split of the video-call trace: rhythmic threads (what a forecaster
can learn) vs random office threads (no forecaster can). Same seed as round 6."""
import sys, numpy as np
import long_rhythm as lr
pdp = lr.pdp
rng = np.random.default_rng(29)
pdp.gaming(rng); pdp.compile_build(rng); th = pdp.video(rng)
names = ["video 30 fps", "audio 10 ms", "UI 30 fps", "office 1", "office 2", "office 3"]
for label, cls in [("HWTD <=250", pdp.Hybrid), (f"LPNPU <={lr.LMAX}", lr.LongRhythm)]:
    orig = pdp.Hybrid; pdp.Hybrid = cls
    try:
        for n, t in zip(names, th):
            acc, _ = pdp.evaluate([t], "hybrid", correct=True)
            print(f"{label:12s} {n:13s} " + "  ".join(f"d{d}:{100*acc[d]:5.1f}%" for d in pdp.DEPTHS), flush=True)
    finally:
        pdp.Hybrid = orig
