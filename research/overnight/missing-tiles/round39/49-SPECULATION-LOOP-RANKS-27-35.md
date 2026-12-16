# Round 39: speculation loop on ranks 27-35 (the items not yet looped)

Research only, not V2. Everything is **proposed**; Francis decides. Numbers: `loop_ranks27_35.py` / `.out` ((A) = assumption).
Ranks 27-32 include three items already handled: ST1b, C9 (merged into tile-tech W1) and XB1 (merged into DS1/DS2). This round loops D4, C1, XB4, PW3+PW4, PW1 and B6.

## Overlap check
- **V1 repo grep:** no hits for EPR, USB PD, bypass charging, haptics or a KV cache. The only "charger" wording is the 599HF profile contexts.
- **tile-tech:** no hits for KV, haptics, bypass charging or EPR. Kache **K2 Kache Lanes** (per-client quotas) and **K6 Compressed residency** touch C1.
- **v1-hub-tiles:** INNOVATION-INVENTORY already maps C1 to "Kache Kore 4 GB bLLC" (E). REACH-DOWN R9 (docked envelope) touches PW1/PW3.

| Item | Status | Note |
|---|---|---|
| D4 luminance budgeting | stays N (S) | Complements tile-tech DS3 "Bits-to-the-eye budget" (bandwidth, not luminance). |
| C1 KV eviction/placement in Kache gain-cell tiers | stays E | **Pairs with tile-tech K2 + K6.** |
| XB4 Hexa RAW path in IPU 8.2 | stays N | **New dependency found**, see below. |
| PW3+PW4 charge-aware AFFINITY + bypass charging | stays N | Complements REACH-DOWN R9. |
| PW1 dual-EPR input | stays N | Complements R9. |
| B6 audio-haptic waveform engine | stays N | No overlap anywhere. |

## Pushes
- **XB4 needs a fatter camera link.** The α0 RAW is "16-bit native per channel (96-bit raw)", so it is 6× a Bayer stream.
  - 24 MP at 30 fps: 1.44 → 8.6 GB/s.
  - 61 MP at 30 fps: 22 GB/s.
  - 201 MP burst at 5 fps: 12 GB/s.
  - V1's USB 3.2 tunnel carries ~2.5 GB/s, and tile-tech I1's TB5 PCIe tunnel ~8 GB/s (A). Neither carries Hexa video.
  - So XB4 needs **CAM1-class in-chassis ports** (for an internal Hexa sensor) or a **TB6-class PCIe tunnel** to the α0 (V1 TB6 is 160-240 Gbps, i.e. 20-30 GB/s).
  - Stills fit: one 201 MP Hexa frame is 201 M × 12 B = 2.41 GB, so ~0.3 s over I1 (~8 GB/s) and ~1 s even over V1's USB tunnel (~2.5 GB/s). Video does not fit. (Corrected: an earlier draft said ~1.5 s.)
  - XB4 is therefore read together with CAM1 and tile-tech I1.
- **C1 + K2 + K6:**
  - A Kache Lane quota (K2) reserves KV capacity, so a GPU frame burst can't evict a running LLM's hot KV.
  - Compressed residency (K6) stacks with FP4 KV for more context per GB.
  - No change to the 2.05× vs the kept engine (round 18).
- **D4:** scale the dimming budget with the ambient-light reading from A2. At night, the eye's adaptation hides less of the dimming, so D4 backs off. This is a safety rail, not a new saving.
- **PW1/PW3/PW4:** with R9's per-family docked envelope, the charge-aware AFFINITY rule is simple. On the dock, battery charging comes from the dock budget, never from the 2 kW compute budget. On one 240 W EPR, round 11's ~19 W charge margin stands.
- **B6:** no push. It stays a small Klangkerne-side engine.

## Bookkeeping fix
Merged items still showed "N" in the ranking status column. The ranking now marks C2, C5, C9, C10, TH1, XB1 and CAM2 as **M (merged into tile-tech X)** so that nobody reads them as live new proposals.

## Net effect
- No re-labels.
- One new dependency: XB4 needs CAM1 or a TB6-class tether.
- One pairing: C1 with K2 + K6.
- Status-column cleanup for merged items.
