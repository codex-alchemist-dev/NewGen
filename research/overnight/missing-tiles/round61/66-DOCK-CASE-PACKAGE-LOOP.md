# Round 61: "Start here" set on the X9 dock case (2 kW, canon VC-fin dock)

This is research only, and every item here is proposed for Francis to decide. The script is `dock_package.py` and its output is in `.out`. Inputs come from earlier rounds: B6c reaches 94.7 °C at 2 kW on the VC-fin dock, the A4 chain with R4-5 runs at 94.6 %, ZAM moves 42 TB/s at 410 W, MF1 needs 74 core-seconds a day, the TH2 canon chain is 0.0023 K/W, and DBG1 traces at 8 GB/s. Assumptions are marked (A).

## Results
| Item | At 2 kW docked | Conflict? |
|---|---|---|
| A4+PW2 + R4-5 (one chain) | 114 W loss, ~44 A in at 48 V (A); Tj 98.6 °C, 6.4 K margin to 105 °C | Fits. The margin it leaves sets TH2's abort line (below). |
| B1 tags at 42 TB/s | 656 G lines/s; no extra ZAM traffic, because tags ride in the ECC bits; ~66 mW of compares at 0.1 pJ each (A) | Kache must carry tags too: 3.1 % of its capacity, unless Kache's own ECC holds them. **New open point.** |
| MF1 scans on 372 cores | 370 scans a day, one every ~234 s; 2.3 ppm of throughput; ~8 scans a day land on UHP cores | An IFS hold of up to 200 ms is 5-25× longer than an 8-40 ms V8 window. |
| TH2 contact check on the thermal-gate ramp | Nominal ΔT is 4.6 K at 2 kW; a +50 % contact fault shows as 0.57 K even at a 500 W step | No conflict. TH2 is the natural "coupled" signal for the HWTD's 176 W → 2 kW release. |
| DBG1 trace | 0.64 mW of photonic energy; the 64 MB Kache ring holds only 8.4 ms | The ring competes with C1's KV and K2's lanes for Kache. |

## Proposed rules (additions; nothing in V1 changes)
1. **MF1 never scans a UHP core while V8 HyperBOOST is armed.** Scans are deferred until the dock is off or V8 is idle. That costs nothing: the ~8 UHP scans a day move to other times.
2. **TH2 gates the ramp.** The HWTD steps 176 → 500 → 1,000 → 2,000 W, and TH2 checks contact resistance at each step. Abort lines (stay at the current step and flag a dock fault):
   - With the A4 chain on package: R > 0.0055 K/W (2.4× nominal).
   - Without it: R > 0.0074 K/W (3.2× nominal).

   Trade-off: Francis's canon says full 2 kW within 1 s of docking. Whether four TH2 steps fit inside that second depends on how fast the vapor chamber settles, which this model does not capture. That is flagged, not assumed.
3. **DBG1's Kache ring is allocated only while a trace is armed.** It is off by default, so it takes nothing from C1/K2 in normal use. When armed, it comes out of K2's lane quota (3-6 % steps), not the KV pool.
4. **B1 tags in Kache:** the open point goes to Francis as part of Q17. One route is to widen Kache's SRAM ECC; the other is to strip tags at the Kache fill and re-attach them at eviction, from the ZAM copy.

## Net
The dock case adds no heat or bandwidth conflict beyond the A4 loss that is already known. It adds two scheduling rules (MF1/V8 and TH2/ramp), one allocation rule (DBG1), and one open point (B1 tags in Kache).


**Updates:** rounds 62-63 closed the B1-in-Kache point: TEC-QED plus tags on all tiers, at zero area. Rounds 65-67 closed the ramp-timing point: a live estimator with a 50 ms window fits the 1 s canon, using 5 sensor pairs.

> **Update (round 84):** X9 has 376 cores (round 76); MF1 figures rise ~1.1 %, no verdict changes.
