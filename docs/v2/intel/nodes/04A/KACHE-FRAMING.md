# 04A: Kache Kore framing, decided (Dec 15 2026)

Francis chose **option A**: reframe as native stacking. The section keeps its V1 title, "How Intel Beats x3D".

## Decision
- Keep the title "How Intel Beats x3D".
- Replace the V1 claim that Kache is a flat tile against AMD's stacked cache with: AMD bolts one cache die onto a finished CPU as a costly add-on, while Eventide stacks everything natively, logic and SRAM, through Foveros 2.0 on 04A.
- Keep the 4 GB size and the "40× AMD V-Cache" comparison from V1. These are V1 words and stay.

## Draft wording for the section (for the page, not yet applied)

**How Intel Beats x3D**

AMD's 3D V-Cache adds one cache die to a finished CPU, as a costly add-on bolted to the top of a die that was designed without it. Eventide stacks natively. Logic and SRAM are designed together and joined through Foveros 2.0 on Intel 04A, so the stack is part of the core design, not an extra step.

Kache Kore™ is a 4 GB bLLC built this way. It is shared across every tile on the SoC, and its SRAM stacks on 04A logic through Foveros 2.0 photonic short-paths. It is not just more cache: at 4,000 MB, it is 40× AMD's 3D V-Cache (up to 96 MB) and works as cache-latency DRAM for the whole APU.

Table (V1 rows kept, one row changed):
- AMD 3D V-Cache: "64 MB or 96 MB stacked SRAM" · "CPU-only benefit" · "Does not help GPU workloads" · "Add-on, stacked after the CPU is finished" (was "High cost: stacked silicon process") · "Fixed allocation, no dynamic sharing"
- Intel Kache Kore™ bLLC: "4 GB bLLC — 40× AMD V-Cache size" · "CPU, GPU, NPU all benefit" · "Shared across all APU tiles via photonics" · "Stacked natively on 04A through Foveros 2.0" (was "Intel 04A — cost-efficient at 0.4nm") · "HW Thread Director dynamically routes hot data"

## What changed, and why
- "High cost: stacked silicon process" is removed from the AMD column. Stacking is now Intel's own method, so calling it costly for AMD alone would read as a contradiction. The word "add-on" carries the difference.
- "Intel 04A — cost-efficient at 0.4nm" becomes "Stacked natively on 04A through Foveros 2.0". The cost claim is dropped from Kache, since its cost now depends on the stack yield (see STACKING.md).

## What must come true (for the stacked Kache)
1. Hybrid-bonded 4 GB SRAM tier on 04A, with yield at Kache's I/O count (STACKING.md, S1).
2. A thermal path through the bonded SRAM tier to the lid (STACKING.md, section 3).

## Open for the coordinator
- Coordinator ruling 3 said Option A is the recommended reframe. The draft above follows it.
- V1 page not edited. Applying the wording to `Intel/Eventide/index.html` is a separate step, and it needs the coordinator's go-ahead and the page owner's review.
