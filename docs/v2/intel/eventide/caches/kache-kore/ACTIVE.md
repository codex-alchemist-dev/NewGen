# Kache Kore active-mode figures (round 2, PROPOSED)

> **REJECTED (Francis, Dec 18, 11:03 UTC).** Every proposal in this file is rejected. Only Francis's own decisions stand (tiers, central placement, sizes, Heat-Aware Refresh Ladder; see `V1-AUDIT.md` §4). The verbatim V1 audit is `V1-AUDIT.md`.

Status: PROPOSED, Dec 17 2026. Docs only, product voice, no page plan. `kache_active.py` and `kache_round3.py` print every number here. Coordinator ruling (Dec 17): 48 TB/s stays the proposed peak. The 60–100 TB/s aim goes to Francis as "needs a wider fabric". Tags: `F` Francis, `C` coordinator, `U` tile doc unchecked, `A` assumption made here.

## V1 framing kept

- V1: "the request hits Kache Kore at ~8 ns latency" (Elementalist). X9 SKU page: "9 ns typical" round trip.
- V1 gives no Kache bandwidth.

## 1. Hit latency per tier

Budget in ns, with hops from the FOveros 2.0 V2 model: 27.5 ps + 7 ps/mm, plus a router cost of 0 ns on a circuit path or 0.5 ns on a packet path (floorplan-x9 §4 note, PR 150).

| Step | ns | Tag |
|---|---|---|
| Requester miss detect and queue | 0.5 | `A` |
| Request hop: CPU over a 10 mm circuit path / GPU over a 37 mm packet path | 0.10 / 0.79 | model |
| Tag lookup (sector tags on 04A SRAM) | 1.0 | `A` |
| On-die route to the bank and back (about 2 × 8 mm) | 1.1 | `A` |
| Bank read: hot tier (04A SRAM) / IGZO tier (06E 2T0C, stacked) | 1.0 / 5.5–8.5 | `A` |
| Data hop back | 0.10 / 0.79 | model |
| Requester fill | 0.3 | `A` |

| Path | Hot-tier hit | IGZO-tier hit |
|---|---|---|
| CPU, circuit path | 4.1 ns | 8.6–11.6 ns |
| GPU, packet path | 5.5 ns | 10.0–13.0 ns |

Read: the hot tier lands inside V1's ~8 ns, with 2.5–3.9 ns left for load queueing, which matches V1's 9 ns typical. The IGZO tier fits the coordinator's 10–14 ns estimate.

## 2. Energy per bit on a hit

| Part | pJ/bit | Tag |
|---|---|---|
| Fabric data hop | 0.010 | FOveros 2.0 target, `F` (D4) |
| Tag read, amortised over a 512-bit line | 0.006 | `A` |
| On-die wire, 8 mm at 0.45 V: full swing / 0.1 V low swing | 0.16 / 0.036 | `A` |
| Hot SRAM bank read | 0.03 | `A` |
| IGZO bank read (read transistor and higher-voltage bitline) | 0.08–0.18 | `A` |
| **Hot-tier hit** | **0.08–0.21** | derived |
| **IGZO-tier hit** | **0.13–0.36** | derived |

Read: the coordinator's 0.4 pJ/bit planning figure sits above both, so it stays the conservative number. On-die wire is the largest term, and low-swing wire is the main lever.

## 3. Bandwidth against the fabric (X9)

- Fabric: 1 Pbps kept, or 125 TB/s (Elementalist multi-tile, Dec 15).
- Other traffic: 42 TB/s from the memory controller to clients, plus 16 TB/s of GPU bisection (floorplan-x9). That leaves 67 TB/s for Kache.
- Kache demand today is about 10 TB/s (floorplan-x9). To help KV decode, Kache must beat about 24 TB/s (memory NOTES, coordinator).

| Kache peak | Fabric load | Kache power at 0.4 pJ/bit | at 0.21 pJ/bit |
|---|---|---|---|
| 10 TB/s (today's demand) | 68 TB/s, 54% | 32 W | 17 W |
| 24 TB/s (KV threshold) | 82 TB/s, 66% | 77 W | 40 W |
| 32 TB/s | 90 TB/s, 72% | 102 W | 53 W |
| **48 TB/s (proposed)** | **106 TB/s, 85%** | 154 W | 80 W |
| 64 TB/s | 122 TB/s, 98% | 205 W | 107 W |
| 100 TB/s | 158 TB/s, 126% (over the fabric) | 320 W | 167 W |

- Proposed peak: 48 TB/s. That is 2× the KV threshold and about 5× today's demand, and it keeps the fabric at 85%. The 32 W at 10 TB/s matches the floorplan's 30 W Kache budget.
- Conflict: the memory notes aim for 60–100 TB/s. Anything above about 64 TB/s needs more than the 1 Pbps fabric.
- Array side at 48 TB/s: about 375 hot-tier banks at 2 GHz × 64 B (384 proposed, about 12 MB each on X9). If the IGZO tiers carry 30% of the traffic, they need about 225 banks at 1 GHz × 64 B.
- HWTD sets Kache's port bandwidth at runtime. The 48 TB/s figure is a peak, not a fixed draw.

## 4. What a 64–100 TB/s Kache would cost the fabric (sketch for Francis)

FOveros 2.0 is locked, so widening it needs Francis's explicit go-ahead. The numbers below use FOveros docs only:
- 200 G per wavelength and 6.5 fJ/bit (ledger 200 G column, proposed).
- 4 Tb/s per mm of shoreline (arXiv 2509.20584, in the ledger).
- 2 combs per 1 Pbps with margin (ledger).
- The memory controller's 0.3 TB/s per mm² of optical area I/O (floorplan), taken as a capability (`A`).

Other fabric traffic stays at 58 TB/s.

| | F0, today (kept) | F1 | F2 |
|---|---|---|---|
| Kache peak | 48 TB/s | 64 TB/s | 100 TB/s |
| Fabric | 1.0 Pbps (125 TB/s) | 1.25 Pbps (156 TB/s) | 1.5 Pbps (188 TB/s) |
| Fabric load | 85% | 78% | 84% |
| Lanes at 200 G | 5,000 | 6,250 (+1,250) | 7,500 (+2,500) |
| Combs (lasers) | 2 | 3 (+1, +0.4 W overhead) | 3 (+1, +0.4 W) |
| Fabric link power | 6.5 W | 8.1 W (+1.6) | 9.8 W (+3.3) |
| Shoreline for the whole fabric | 250 mm | 312 mm (+62) | 375 mm (+125) |
| Kache optical I/O area | 160 mm², 58% of the 276 mm² footprint | 213 mm², 77% | 333 mm², **121%: does not fit** |
| Kache array power at peak, 0.4 / 0.21 pJ/bit | 154 / 81 W | 205 / 108 W | 320 / 168 W |
| Hot-tier banks (2 GHz × 64 B) | 375 | 500 | 781 |

**Read:**
- The fabric itself is cheap to widen: a few watts and one more comb.
- The real costs sit at Kache. One is array power at peak, 100–320 W against the 2,000 W Unleashed budget. The other is optical I/O area on Kache's face: 100 TB/s needs about 333 mm² at the controller's density, more than the two-tier footprint. F2 would need about 1.2× denser area I/O, a larger Kache footprint, or a third tier carrying I/O.
- F1 (64 TB/s) fits as it stands. It needs 1,250 more lanes, one more comb, and 77% of Kache's face.
- The reliability spare stays separate. N7's unpowered spare comb would make 4 combs for F1 and F2.
- HWTD sets Kache bandwidth to demand. Peak power is drawn only when the GPU or an AI job pulls it.

## 4. Open

1. Bank and on-die wire timings are assumptions. A 04A SRAM macro figure would replace them.
2. IGZO bank read time (5.5–8.5 ns) needs an imec 2T0C array read figure.
3. Ruled: 48 TB/s proposed. 60–100 TB/s needs a wider fabric (section 4), which is on Francis's list.
4. Per-family port bandwidth is not set here. Smaller packages carry less fabric.
