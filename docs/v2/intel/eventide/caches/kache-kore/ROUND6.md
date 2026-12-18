# Kache Kore round 6: review answers (PROPOSED)

> **REJECTED (Francis, Dec 18, 11:03 UTC).** Every proposal in this file is rejected. Only Francis's own decisions stand (tiers, central placement, sizes, Heat-Aware Refresh Ladder; see `V1-AUDIT.md` §4). The verbatim V1 audit is `V1-AUDIT.md`.

Status: PROPOSED, Dec 18 2026. Docs only, product voice, no page plan. `kache_round6.py` prints every number here (output in `kache_round6.out`). This round answers the coordinator's review of Dec 18. Tags: `F` Francis / kept, `C` coordinator, `D` derived in earlier rounds, `A` assumption made here.

## 1. "Kache retention 220 mW vs X9 at 53 mW"

These are two different sums. Kache is the same in both.

- RETENTION §4's 223 mW is the whole X9 idle at 85 °C. It used the older round-3 ledger values for every other block: I/O 40, Killer 50, SONAR 30, PSM 15, ZAM 50.1 and HWTD 3 mW.
- The ledger's current figure is 58.8 mW at 85 °C (43.3 mW at ≤45 °C; the "53 mW" column). It has the shrunk blocks from five tile rounds (IDLE-LEDGER round 3e).
- **Kache's share is 0.38 mW at step 2 in both sums.** It is 18.0 mW during step 1, the first ~1.8 s of an idle at 85 °C, so X9 reads 76.4 mW for that window.
- The ~165 mW gap is all non-Kache. In order: I/O 39, Killer 34, SONAR 22, ZAM 33 and PSM 9.
- RETENTION.md §4 now carries a one-line note saying this. No figure changed.

## 2. Where cold data goes on step 2, and what refill costs

On X9 the hot tier is 4.57 GB (`A`: 1/3.5 of 16 GB). Step 2 keeps 64 MB at the 0.30 V rung and empties the rest, 4.51 GB. The IGZO tiers (11.4 GB) are normally full of their own lines, so moved lines need room. Two routes:

| Route | What happens | Move cost, 10% / 30% dirty (`A`) |
|---|---|---|
| R1 Demote all | Every hot line goes to IGZO. IGZO makes room by dropping its coldest clean lines, which ZAM already holds, and writing its coldest dirty lines back to ZAM. | 4.7–13.0 mJ into IGZO, plus 4.4 / 13.1 mJ of write-back |
| **R2 Drop clean, demote dirty (proposed)** | Clean hot lines are dropped, since ZAM holds them (round 8: the backing memory, which is DDR6 on Core i500). Only dirty lines go to IGZO. | 0.5–1.3 / 1.4–3.9 mJ, plus 0.4 / 3.9 mJ of write-back |

- **Nothing dirty is ever lost.** Dirty data stays on-chip in refreshed IGZO, or goes to ZAM. The Heat-Aware Refresh Ladder already gives dirty IGZO lines the shorter refresh interval (`F`).
- R1 refills faster: the first touch is an IGZO hit. R2 moves less data: the first touch on a dropped clean line is a ZAM access.
- HWTD picks per idle. Short predicted idles use R1, and long ones use R2. The input is the same LPNPU idle-time prediction that already sets the step-2 timer. (Round 8: Core i500 has no LPNPU and no ZAM. Its predictor runs on the HWTD director cores, and it defaults to R1; see ROUND8-FAMILY-AUDIT.md §3.)

Refill on wake, all from the moved 4.51 GB:

| Share touched again | From IGZO | From ZAM (decided 1.2 / rated 0.57) |
|---|---|---|
| 5% (0.23 GB) | 0.2–0.6 mJ, 5 µs bulk | 2.2 / 1.0 mJ, 5 µs bulk |
| 25% (1.13 GB) | 1.2–3.2 mJ, 23 µs | 10.9 / 5.2 mJ, 27 µs |
| 100% (4.51 GB) | 4.7–13.0 mJ, 94 µs | 43.6 / 20.9 mJ, 107 µs |

- First-touch latency: IGZO 8.6–13.0 ns (ACTIVE §1), ZAM 31–59 ns (ZAM round 5).
- What step 2 saves at 85 °C: 176 mJ after 10 s, 1.06 J after 60 s, 10.6 J after 10 min. The worst refill, all 4.51 GB from ZAM at 43.6 mJ, is paid back in under 3 s of step 2.
- **Wake Warm (proposed):** HWTD keeps a page-level list of the hot set taken at step-2 entry. On the wake signal it streams back the top of that list (CPU and display first) from IGZO or ZAM before the first miss. 1 GB comes back in about 20 µs at 48 TB/s, inside the wake time of the compute tile.

## 3. Hit latency toward 3 ns

The round-2 budget on the CPU circuit path is 4.1 ns (ACTIVE §1; V1: "~8 ns", "9 ns typical"). On-die wire runs about 69 ps/mm (2 × 8 mm = 1.1 ns).

| Lever | What it changes | CPU hit |
|---|---|---|
| Today | | 4.10 ns |
| H1 Alloyed Tags | Tag bits stored beside the data in the same bank row. One read returns both, and the compare overlaps the burst (tag 1.0 → 0.1 ns). Precedent: Alloy Cache, Qureshi and Loh, MICRO 2012. Needs a way predictor; a mispredict costs one more bank read (~1 ns). | **3.20 ns** |
| H2 Near-Port Banks | HWTD places CPU-hot lines in the banks within 2 mm of each CPU port (route 2 × 8 → 2 × 2 mm). About 9 banks, ~105 MB per port (`A`: 553 mm² over 2 tiers, 384 banks). Precedent: NUCA, Kim, Burger and Keckler, ASPLOS 2002. | **2.38 ns** |
| H3 Early Probe | A miss predictor beside the L3 tag sends the Kache request in parallel with the L3 lookup (queue 0.5 → 0.25 ns). Precedent: MissMap, Loh and Hill, MICRO 2011. A wrong guess costs one wasted Kache probe. | 2.12 ns |
| H4 Fast near-port macro | Short-bitline 04A SRAM in the near-port banks only (bank 1.0 → 0.6 ns). | 1.73 ns |

- GPU on the packet path: 4.58 ns with H1 alone, 3.10 ns with all four. GPU with a reserved circuit path to Kache (H5): 3.58 and 2.10 ns.
- **Proposed headline: "~3 ns Kache hit" on both CPU and GPU**, with H1 + H2 on the CPU (2.4 ns) and H1 to H4 on the GPU (3.1 ns). That leaves margin for queueing under load, as round 2 did against V1's 9 ns.
- Fit with earlier rounds: the near-port banks are where the 64 MB idle-kept set and the 16 MB glyph tier already live. The fastest banks are also the ones that never leave the 0.30 V rung.

## 4. Max context and 70B KV at 48 TB/s

X9, ZAM 42 TB/s, Kache 48 TB/s. KV uses the kept XMX5 paged FP4 format and weights are INT4 from ZAM, as in round 5.

| | 8B (Llama-3-8B shape) | 70B (Llama-3-70B shape) |
|---|---|---|
| KV per token, FP4 | 32 KB | 80 KB |
| Max context in the IGZO tiers (11.4 GB) | **349k** | **140k** |
| Max context in the whole X9 Kache (16 GB) | **488k** | **195k** |
| Max context in a 12 GB Kache | 366k | 146k |
| Context up to which the KV read keeps pace with the weight stream | 140k | 488k |

Speed and memory energy per token (energy at the decided ZAM 1.2 pJ/bit):

| Model, context | All in ZAM | KV in Kache | Speed | Energy |
|---|---|---|---|---|
| 8B, 128k | 5,126 tok/s, 79 mJ | 10,500 tok/s, 43–51 mJ | 2.05× | 36–46% lower |
| 8B, 256k | 3,390 tok/s, 120 mJ | 5,722 tok/s, 47–63 mJ | 1.69× | 48–60% lower |
| 8B, 488k (fills 16 GB) | 2,100 tok/s, 194 mJ | 3,000 tok/s, 55–85 mJ | 1.43× | 56–71% lower |
| **70B, 128k** | 923 tok/s, 440 mJ | **1,200 tok/s, 350–369 mJ** | **1.30×** | 16–21% lower |
| 70B, 195k (fills 16 GB) | 824 tok/s, 494 mJ | 1,200 tok/s, 355–385 mJ | 1.46× | 22–28% lower |

- The 70B's 35 GB weight stream from ZAM sets its 1,200 tok/s, not Kache. At 48 TB/s the KV is never the limit on X9 inside Kache's capacity.
- The ZAM thread's In-Stack Decode (~2,100 tok/s for 70B, ZAM summary) is a different path, with weights decoded inside ZAM. Kache-held KV composes with it; that is for the HNPU and ZAM threads to run.
- A real allocation leaves room for other tenants. HWTD's partition (open since round 4) caps the KV share.

## 5. Open

1. Way-predictor accuracy for H1 at Kache sizes. Alloy Cache was direct-mapped.
2. The near-port bank count depends on the Kache bank floorplan, which is not drawn yet.
3. The dirty share at step-2 entry (10–30%) is an assumption. A trace would set it.
