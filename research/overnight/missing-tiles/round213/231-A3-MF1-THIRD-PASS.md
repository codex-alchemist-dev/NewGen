# Round 213: A3+MF1 third pass (silicon lifecycle agents + HWTD-scheduled in-field scan / NPU known-answer tests)

Rank 9. Research only, proposed; Francis decides.

## The assumption that could move
r100 #6: Intel's in-field scan and silicon-aging features are Xeon-only, which is why A3+MF1 reaching client and phone SKUs is a real addition. If Intel had brought these to client parts in 2026, A3+MF1's client case would shrink to "adopt the existing feature".

## New evidence
- Phoronix (26 Aug 2026): Intel posted Linux patches for a new "BFF" driver (Tony Luck) to handle aging silicon with stuck bits. Some upcoming Intel CPUs have a hardware "bitfix filter" that suppresses repeated corrected-error reports; over weeks or months "the filters may become clogged with transient errors", so the driver clears them, timestamps it, and warns if the filter refills within ten minutes. It is wired up first for Xeon 7 Diamond Rapids (launch 2027); per LKML, no existing Intel model has the hardware.
- The kernel IFS documentation (latest) still describes In-Field Scan as a server feature.

## Verdict
- Intel is adding more in-field aging management, and still on Xeon first. The client/phone gap from r100 #6 stands, so A3+MF1's reach (6) holds.
- Lesson for A3: a hardware error filter needs a management agent, or it fills with transients and hides new faults. That fits A3's lifecycle agents directly (the agent clears and reports, HWTD schedules it in idle windows).
- Confidence kept at 0.9. Rank 9 holds; top 10 unchanged.
