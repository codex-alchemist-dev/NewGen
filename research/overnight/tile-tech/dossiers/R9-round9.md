# Round 9: checking proposals that had no check (batch 1)

Status: all PROPOSED. Script sims/round9_batch1.py (+ .out.txt). A = assumption.

| Check | Item | Result | Verdict |
|---|---|---|---|
| C45 | K4 Still Kache | Holding 4 GB as SRAM costs 4-41 W, which is over the whole 0.5 W Supersaver floor. Holding it in the decided IGZO 2T0C tiers costs ~0.02 mW of refresh (cells only; peripheral leakage A, mW-class). | Holds, **as a policy on the decided tier tech**: on Supersaver entry, flush the SRAM hot tier into IGZO and keep only the IGZO tiers alive. Battery. |
| C46 | E1 Live GPU handoff | A 4K frame's state (~464 MB) moves in 0.46 ms at 1 TB/s and 0.04 ms at 10.5 TB/s. Resources already in the shared ZAM pool need no copy; only on-die caches and bin buffers flush (<0.1 ms). | Fits one 120 Hz frame with ~95% spare. Battery. |
| C47 | D2 per-core LDO rails | LDO efficiency = Vout/Vin: 75% at 0.8→0.6 V, 94% at 0.8→0.75 V. | Use only as a 50-100 mV trim under a shared rail, not as per-core DVFS. Narrowed. |
| C48 | A3 Razor guardband reclaim | 5% / 10% margin removed gives −10% / −19% dynamic energy, or about +8% / +15% clock (A: f ∝ V^1.5). | Holds (precedent: Razor, Intel resilient circuits). Both. |
| C49 | IO1 PCIe 7.0; IO3 CXL dock memory | x16 is ~248 GB/s per direction. CXL.mem is ~190-270 ns vs ZAM ~100 ns (A). | PCIe 7.0 fine. CXL dock memory is a capacity tier, not a bandwidth tier. Dock. |
| C50 | N3 prefill on HNPU, decode near ZAM | 8B model, 4k-token prompt = 66 TFLOP: 0.66 s at 100 TOPS effective, 0.13 s at 500. Decode is bandwidth-bound (~250 tok/s at 1 TB/s). | Split is sound. Both. |
| C51 | S5 Sweet Spot Follow | 2×2 crosstalk-cancellation filters at 512 taps = ~98 MMAC/s, updated from 60 Hz head tracking. | Trivial on Klangkerne. Both. |
| C52 | A3' Ember Link | 1 Gbps of control traffic on copper at 1-2 pJ/bit = 1-2 mW. | Fits the Supersaver floor; matches the V1 "copper for control" rule. Battery. |
| C53 | F3 Comb Clock | A comb-locked clock has fs-class jitter (A, ~10 fs) vs ~1-2 ps on electrical trees. At 5 GHz that is 0.005% of a period. | Holds; the gain is jitter margin, not power. Both. |
| C54 | DS4 iDP-O optical link | 8K at 240 Hz and 4K at 1,000 Hz (30 bpp raw) both need ~240-250 Gbps. | Beyond copper DP80 without DSC; an optical link is justified. Dock. |

Still unchecked after batch 1: A2, B1-B3, C2, D1, T1, T3, A1', L1/L2, K2, K3, Z1, Z3-Z7, R3-3, E2, E3, N4-N8, I1-I4, B1'-B3', DS1-DS3, S2-S4, F2/F4/R3-5, F5. Batch 2 next.

## Batch 2 (sims/round9_batch2.py + .out.txt)

| Check | Items | Result | Verdict |
|---|---|---|---|
| C55 | K3 Belady-trained replacement | **Trace sim**, 4,096-line cache, 200k accesses. LRU vs OPT hit rate: Zipf 58.7 vs 74.7%; scan + hot set 36.4 vs 57.6%; loop larger than the cache 0.0 vs 79.9%. | The gap is real (16-80 points). Learned policies (Hawkeye/Mockingjay) recover ~30-60% of it. Holds. Both. |
| C56 | A2 Hot-State Handoff; B3 Continual Flow; C2 Loop Lock; D1 ISA-uniform UHE | Handoff moves 64-512 KB in 43-341 ns at 6 GHz (≪ 1 ms slot). CFP gives a ~1-2k effective window from a 128-512 ROB (ASPLOS'04 precedent). Loop Lock cuts core energy on loop code by 12-18% (A: 60% residency). Double-pumped AVX-512 = full ISA at half peak, +5-8% area (Zen 4 precedent). | All hold. B1 P-SMT and B2 Constable rest on published results (Constable +5.1%/+8.8% SMT). |
| C57 | T1 Foresight; T3 Context Vault; L1/L2 retention + mailbox | Predictor ~50 MMAC/s (~25 µW). Vault 5.8-23 MB for 372 cores × 4 contexts. 256 KB retention ~0.13 mW. | Hold; all battery-friendly. |
| C58 | K2 Kache Lanes; Z1; Z3-Z7; R3-3 | Way quotas in 3-6% steps (CAT/MBA precedent). Stack cores 2-5 mm² per base die = 1.2-3% of the 166 mm² ZAM die. In-stack bulk zero: 2 GB per ~0.4 ms per stack, off-fabric. Z1 IGZO stays a note: decided 06E-M kept, and IGZO density can't reach 2 TB. | Hold (Z1 = note only). |
| C59 | E2 Gaze-Stage Render Map; DS2 foveated transport | Stage areas (A: fovea 5% full, mid 25% at 1/4, edge 70% at 1/16) → 16% of full-res shading and link payload (6.4×). | Holds; the stage fractions need CRT-VR's real map. |
| C60 | E3 frame-deadline DVFS | 20 / 40% slack → −36 / −64% dynamic energy (V ∝ f, upper bound; the Vmin floor caps it). | Holds. Battery-led. |
| C61 | N4 MX/ternary; N5 Loihi Lane; N6 802.11bf; N7/N8 GNA analog FE | 70B weights: MXFP4 37 GB, MXFP6 55 GB, ternary 14 GB. Spiking lane ~0.1-1 mW; Wi-Fi sensing +1-5 mW DSP; analog filterbank ~10-50 µW vs 0.5-1 mW digital. | Hold. Battery for N5-N8. |
| C62 | I1 PCIe tether; I2 event lane; B1' JPEG AI; B3' genlock | 50 MP@120 RAW = 72 Gbps, 200 MP@30 = 84 Gbps. Event lane 32 Gbps peak. JPEG AI ~2 TMAC per 4K image, so it runs on NPU/XMX-class engines, not a fixed codec. Genlock <1 µs skew. | Hold; B1' re-scoped to an NPU lane. |
| C63 | DS1 Puretone Mapper | 4K@240 × 6 primaries × ~20 ops ≈ 239 Gop/s per pipe. | Fixed-function sized, fine. |
| C64 | S2 Live Proxy; S3 Motion Cue; S4 Room Fit; F2/F4/R3-5; F5 | Proxy 35M voxel/s; Motion Cue 3 MMAC/s; Room Fit offline. Spare colours 6% ring area; topology swap <1 µs. Comb standby seed fits the 0.5 W floor only at ≤5 mW (vs full comb 1-2 W). | Hold; F5 needs a ≤5 mW seed laser. |

**Round 9 result:** every row in INDEX now has a check (C1-C64).

## C59 redone on CRT-VR canon (coordinator request)
Source: Sony/CRT-VR page on main, read-only. Shared model: refresh = 120 Hz × 3,024 grid dots ÷ dots scanned (72×42, marked illustrative on the page). Stages: 1 full-res core, 2 interlaced mid-zone, 3 low-res non-interlaced edge. Under MAFR the whole screen goes to stage 3 in fast motion and the fovea snaps back as motion slows. Script: sims/e2_crtvr_stages.py. Resolution per eye assumed ~24K × 24K = 576 MP (A).

| Mode (page figure) | Dots per pass | Render every pass | 240 Hz content + scan-out reuse |
|---|---|---|---|
| Still, mild (227 Hz) | 52.9% | 69.1 Gpx/s/eye | 73.1 |
| Still, demo (637 Hz) | 18.8% | 69.1 | 26.0 |
| Still, stage demo (836 Hz: core 156 + mid 240 + edge 38) | 14.4% | 69.1 | 19.8 |
| Slowing (1,423 Hz) | 8.4% | 69.1 | 11.7 |
| Motion, all stage 3 (2,400 Hz) | 5.0% | 69.1 | 6.9 |
| Motion, max (3,000 Hz) | 4.0% | 69.1 | 5.5 |

**Finding:** in CRT-VR's own model the foveation saving is spent on refresh. If the GPU shades fresh content for every scan pass, its pixel rate is **always exactly the full-res 120 Hz rate** (~69 Gpx/s per eye, ~138 for two eyes) in every mode, still or moving. So E2 does not cut GPU load. It holds the load flat while the refresh climbs 2-25×, and it tells the GPU which dots to shade on each pass. Rendering content at a lower rate (e.g. 240 Hz) with late warp on the display tile (decided) cuts shading to 5-26 Gpx/s/eye, except in the mild case. The cost is that in-motion passes reuse warped content, which weakens the motion-clarity story. The trade-off is Francis's call. My earlier assumed-fraction row (16%, 6.4×) is replaced.
