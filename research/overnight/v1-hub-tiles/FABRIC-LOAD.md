# FOveros 2.0 fabric load vs V1's own bandwidth figures (reference only)

This is overnight research, not V2. It adds up every peak bandwidth V1 states that crosses the fabric, then sets the total against V1's "Up to 448 Tbps aggregate photonic bandwidth" at "0.08 pJ/bit" (hub, Elementalist, FOveros 2.0 page). DERIVED-NUMBERS row 74 already had the GPU-only slice (~6%); this file covers all the flows. Nothing here is a decision.

## 1. Fabric power at full load
- **448 Tbps × 0.08 pJ/bit = 35.8 W.** This matches the coordinator's check value of ≈36 W.
- The same bandwidth at V1's electrical comparison of 2.5 pJ/bit would be **1,120 W**. That is V1's ×31 claim in watts.
- 35.8 W is 1.8% of the 2,000 W Unleashed envelope and **20% of the 176 W Performance envelope**. In Performance the fabric can't run flat out, and it doesn't need to (§2).
- V1 calls 0.08 pJ/bit the "signal power". Whether laser wall-plug, modulator tuning and SerDes sit inside that figure is not stated in V1. That is a question for Francis or the FOveros V2 work, not a finding against V1.

## 2. What V1's own flows add up to (peak, Tbps)

| Flow | V1 figure (page) | Tbps |
|---|---|---|
| ZAM ↔ MC ↔ tiles | "5–6 TB/s effective" (hub, ZAM, Elementalist) | 40–48 |
| E1080 ↔ E1080 | "3.2 TB/s bisection" (Elementalist) | 25.6 |
| Display engine out | "≈4.7 Tbps" stated; 18.1 Tbps if 16K@1200 Hz × 96 bit is uncompressed (DERIVED-NUMBERS) | 4.7–18.1 |
| I/O tile | TB6 240 Gbps boost (port count not stated), PCIe 6.0 ×4 ~24 GB/s, USB4 80 Gbps | ~0.5–1.2 |
| Killer S1 | "Up to 11.5 Gbps combined" (×2 on dual-S1 SKUs) | 0.01–0.02 |
| CPU ↔ Kache, GPU ↔ Kache | **not stated anywhere in V1** | ? |
| **Total stated** | | **≈ 71–93 Tbps** |

- **V1's stated flows fill only about 16–21% of 448 Tbps.** At 0.08 pJ/bit that is about **5.7–7.4 W**.
- **The headroom has no stated owner.** The biggest flow in a Kache-centred chip, cores and GPUs to Kache Kore, has no V1 bandwidth. Kache traffic is the natural candidate for the remaining ~355 Tbps, but V1 never says so. It is listed as an open item, not a conclusion.

## 3. Context: the V2 inputs already exceed 448 Tbps
These numbers come from the V2 floorplan notes and are context only:
- ~42 TB/s ZAM peak = 336 Tbps.
- 10.5 TB/s MC → each GPU.
- 16 TB/s GPU bisection = 128 Tbps.

ZAM plus GPU bisection alone is about 464 Tbps, which is above V1's 448. V2 already moved to a **~1 Pbps fabric at 10 fJ/bit**, which is **about 10 W at full load**. That is lower than V1's 35.8 W even at more than twice the bandwidth.

## Findings (reference only)
1. V1's fabric numbers are internally consistent. 448 Tbps at 0.08 pJ/bit = 35.8 W, and every stated flow fits with about 5× headroom.
2. **The one missing number is Kache bandwidth.** For a design built around a central 4 GB bLLC, this is the most important unstated figure on the hub. It is already [OPEN-QUESTIONS](OPEN-QUESTIONS.md) #17; this file shows why it matters most.
3. The Display row is the only flow whose own V1 figure (4.7 Tbps) disagrees with its arithmetic (18.1 Tbps uncompressed). This was already in DERIVED-NUMBERS; DSC-style compression would reconcile it.
4. In Performance (176 W), a fully loaded V1 fabric would take 20% of the envelope. At V1's stated loads it takes about 3–4%. V2's 10 fJ/bit brings full load to about 6%.
