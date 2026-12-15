# Round 4: power, area and family-ladder scaling for H1-H5 (all proposed)

> **Correction (round 8 pre-pass):** V1 GNA already does "continuous, microwatt-class signal classification — telemetry, audio events, sensor streams" (Thread Director page) and V1 has Connected Standby (Darkmont page). A2 is re-scoped to sensor I/O, batching and fusion *feeding GNA*; it adds no new NPU. H5 DCIM is an implementation option for GNA/LPNPU, an addition, not a fix.

Research only, not V2. Model: `round4/h_items_model.py`, output in `.out`. Labels: **G** = grounded, **A** = my assumption, **V1** = from the SKU pages. Source status is in `SOURCES-VERIFICATION.md`.

## Summary

| Item | Where it lives | Eventide area | Power effect | Ladder: Atom · Atom Ultra · Core 500 · i500 · Ultra · Xeon |
|---|---|---|---|---|
| **H1** ZAM row-grain activation | ZAM logic base die | 1.7-3.3 mm² per stack, **inside the existing base die** (A, from AMD's 1.01 % routing figure) | Saves **6-10 W** at V1 ZAM rates (3.6-5.5 TB/s), **36 W** at X9's 2 kW input (20 TB/s), **76 W** at the 42 TB/s peak | ○ · ○ · ● (2-4 stacks) · ○ · ● (4-8) · ● (8) |
| **H2** per-bank PIM on LPDDR6X / DDR6 | DRAM device (vendor), plus PIM scheduling in our memory controller | ~0.2 mm² in the memory controller (A) | Saves ~0.8-1.1 W of memory energy for on-device LLM decode (3B @ 20 tok/s, 8B @ 10 tok/s); the 8× internal-bandwidth ceiling is a Samsung claim, **unverified** | ● · ● · ○ (has ZAM) · ● · ○ · ○ |
| **H3** Kache window as scratchpad | Kache controller | ~0.05 mm² (A, 06E) | ~15 % less energy per access inside the window (A); no evictions; deterministic latency | ○ · ○ · ● 0.25-1.5 GB window · ◐ 0.5-2 GB (no NPU: serves Druid/CPU) · ● 1-2 GB · ● 1.5-2 GB |
| **H4** decode lane in C1 | Kache (C1) | 0.46-0.61 mm² 04A at V1 rates; 2.2-4.7 mm² at the V2 20-42 TB/s inputs | ~1.3-1.7 W at V1 rates (HNPU efficiency, A) | ◐ tiny lane on the LP side · ◐ · ● · ◐ · ● · ● |
| **H5** DCIM micro-NPU in A2 | A2 sensor hub (in LPNPU tile per the fit study) | <0.002 mm² for 1 TOPS (TSMC C8.1: 511.9 TOPS/mm² at 2 nm, G) | 100 GOPS always-on: 0.43 mW vs 1.7 mW LPNPU-class, saving ~1.3 mW (2.6 % of Atom's 0.05 W floor) | ● ×2 · ● · ● · ● · ● · ● |

## Notes per item
- **H1 scales with ZAM bandwidth, not die count.** The saving is ~19 % of ZAM's dynamic power at every rate (my assumptions: 50 % of traffic is random row misses, 40 % of that energy is activation, and a 64 B grain opens instead of a 1 KB row). This makes H1 the largest power item in round 3 on docked X9, and the only H item that matters at 2 kW. **Trade-off:** fine-grained activation lowers row-buffer hit rates on streaming traffic, so the grain size should be per-request (the scheduler opens a full row for streams). This is the same split AMD's patent makes with its grain-select signal.
- **H2 is the phone and i500 answer to C5.** Families without ZAM can't use C5 (PIM in the ZAM logic layer), so H2 gives them PIM through the DRAM vendor. Eventide only adds scheduling and an API. **Trade-off:** PIM-capable LPDDR is a specific vendor part (Samsung today), which narrows sourcing.
- **H3 is near-free.** It turns 8-64× more memory than V1's 32 MB HNPU scratchpad into deterministic scratch. **Trade-off:** that capacity leaves the shared cache pool while the window is open, so HWTD/AFFINITY should own the window size per profile.
- **H4 is small because decode is bandwidth-bound.** At V1 rates it needs only ~16-22 TOPS. It grows to 80-170 TOPS only if the V2 20-42 TB/s inputs hold. Its value is running decode in parallel with HNPU/XMX5 prefill, not raw TOPS.
- **H5 matters only for Atom-class standby.** The TOPS/W figure is TSMC's peak macro number (precision and sparsity conditions not checked), so treat the saving as an upper bound.

## Ladder rule of thumb (proposed)
- **ZAM families** (Core 500, Core Ultra, Xeon): H1 + H3 + H4, with C5 PIM.
- **LPDDR / DDR families** (Atom, Atom Ultra, i500): H2 replaces C5 and H1; H4 is a tiny LP-side lane.
- **Everyone:** H5 inside the A2 sensor hub.
