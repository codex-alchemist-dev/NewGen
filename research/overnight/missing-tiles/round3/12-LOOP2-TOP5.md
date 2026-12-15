# Second speculation loop: top 5 by value per mm²

Research only. Ranking script: `round3/value_per_mm2.py` (output in `.out`). Value = impact (from the rev-2 rank, 0-5) × family reach (file 09: ● = 1, ◐ = 0.5, out of 6) ÷ mm². Loop numbers come from `round3/loop2_top5.py`. Labels: **G** = grounded, **A** = my assumption. All items are **proposed**.

**Caveat on the metric:** dividing by mm² rewards very small blocks, so A9 (0.08 mm²) ranks first. Among the high-impact candidates, C1 is the best value per mm² (8th overall).

| Rank | Candidate | mm² | Loop 2 result |
|---|---|---|---|
| 1 | **A9 camera privacy engine** | 0.08 | **Holds.** Blurring faces in 4K30 video needs ~0.62 GMAC/s; a 16-lane MAC at 1 GHz gives 16, so the area is ample and latency stays under 1 frame. Face boxes come from V1's LPNPU presence sensing, so A9 is only the redaction datapath plus a PSM-signed "frames never left the IPU" flag. |
| 2 | **C2 PQC engine** | 0.4 | **Re-scoped.** Throughput is not the reason: software ML-KEM / ML-DSA is ~100-400k cycles (~50-200 µJ), so 1,000 handshakes an hour is <0.01 % of a core. The reasons are constant-time hardware for the PSM's long-term keys (no side channel), PQ secure boot and attestation (~1.3 ms verify), and Xeon TDX attestation volume. |
| 3 | **B1 memory tagging** | 0.66 | **Holds.** 4-bit tags catch a random mismatch 93.75 % of the time. Sync mode costs −7.6 % SPEC geomean (AmpereOne, G); async costs ~1-2 % (A). Memory-safety bugs are ~70 % of high-severity security bugs (Microsoft / Chromium, G). Proposed default: async for apps, sync for browser, kernel and hypervisor. |
| 4 | **A3 lifecycle monitor** | 0.8 | **Grows.** A new use: release the 3-5 % end-of-life ageing margin while the part is young (A), worth ~3-5 % clock or ~6-10 % dynamic power, reclaimed as the agents see real ageing. This benefits every family. Healthiest-octet (+3.7 %) and wear rotation (−24 % ageing) apply on X7/X9 only. |
| 5 | **A2 sensor hub** | 0.75 | **Holds.** On a 5,000 mAh Atom phone (A), moving sensor wakes off the LPE takes standby from 387 h to 466-595 h (+20-54 %). Caveat: I used V1's 0.05 W Supersaver floor as the standby draw, which overstates the gain if real standby is higher. |

The same loop also sized **H1 ZAM row-grain activation** (from the horizon scan) at ~36 W saved at 20 TB/s for ~1 % of the ZAM logic die. If those assumptions hold, H1 would outrank all of the above on value per mm² at 2 kW.
