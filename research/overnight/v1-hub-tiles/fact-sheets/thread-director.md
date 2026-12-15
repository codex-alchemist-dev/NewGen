# Thread Director: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Technology/ThreadDirector/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `threaddirector`. Dossier: [14-ThreadDirector](../dossiers/14-ThreadDirector.md).

## Specs on `Technology/ThreadDirector` (verbatim)

**Eyebrow / headline** (Technology/ThreadDirector): "Dedicated Scheduler Silicon · Hardware Thread Director · AFFINITY™" — "Intelligence That Never Waits."

| Field | V1 value (verbatim) |
|---|---|
| Decision Latency | <100ns |
| AFFINITY Power Envelope | 4,000× |
| Core Classes Managed | 5 |
| CPU Cores Orchestrated | 372 |
| SUPERSAVER | 0.5 – 5W |
| CASUAL | 1 – 12W |
| BALANCED (capped) | 15 – 45W |
| BALANCED | 15 – 45W |
| PERFORMANCE | 55 – 175W |
| Efficiency set | Still available |
| PERFORMANCE+ | 175 – 300W |
| UNLEASHED | Up to 2,000W |
| V8 HyperBOOST | Enabled |
| Average PPW Improvement | +48% |
| Performance Retention | 97% |
| Throttling Reduction | 34% |
| Decision Overhead | <100ns |
| Tile Type | Dedicated Scheduler (in-fabric) |
| Process Node | Intel 04A |
| Decision Latency | <100 nanoseconds |
| Core Classes | 5 (UHP/DP/SPE/UHE/LPE) |
| GPU Dispatch Class | MESH/BVH · 2-stage (DP/UHE → SPE/LPE) |
| Per-Title GPU Tuning | XeAPO (via LPNPU co-pilot) |
| Co-Pilots | LPNPU (88 TOPS) + GNA |
| AFFINITY™ Contexts | Battery / Adapter / Dock |
| AFFINITY™ Envelope | 0.5W – 2,000W (SKU-dependent) |
| Interconnect | FOveros 2.0 Photonic |
| Thermal Monitoring | Per-Core Real-Time |
| Power Draw | ~2-3W Typical |

| Decision Type | Latency | Mechanism |
|---|---|---|
| Packet steering (Killer S1 fabric) | <1 ns | Real-time demux inside the controller fabric |
| Core wake / sleep | 1–10 ns | Direct cache-coherency signal — no OS in the loop |
| Frequency & voltage scale | 10–100 ns | PMIC pre-programmed from predicted load |
| GPU path swap (Druid ↔ 2D Kanvas) | 100–500 ns | Frame-end detection, display tile redirect |
| Full tile power-gate (FOveros 2.0) | <1 µs | Hardware rail cut; dark photonic links leak nothing |
| OS scheduler tick (reference) | ~1,000,000 ns | Software timer interrupt, fairness pass, migration |

| Capability | HW Thread Director | OS Scheduler |
|---|---|---|
| Decision Latency | <100ns | ~10-50μs |
| Core Class Awareness | ✓ | ✓ |
| Tile-Level Power Cut (FOveros 2.0) | ✓ | ✗ |
| Real-Time Thermal Monitoring | ✓ | ✗ |
| Predictive AI Co-Pilot (LPNPU + GNA) | ✓ | ✗ |
| Pre-Thread Frequency Scaling | ✓ | ✗ |
| AFFINITY™ Contract Enforcement | ✓ | ✗ |
| Display Refresh-On-Demand Coordination | ✓ | ✗ |
| V8 HyperBOOST Coordination | ✓ | ✗ |
| GPU/NPU Escalation | ✓ | ✗ |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| THREAD CLASSIFICATION → CORE DISPATCH | Scheduling latency | <100ns hardware |
| THREAD CLASSIFICATION → CORE DISPATCH | Core classes managed | 5 (UHP, DP, SPE, UHE, LPE) |
| THREAD CLASSIFICATION → CORE DISPATCH | Process node | Intel 14A-E (scheduler logic) |
| THREAD CLASSIFICATION → CORE DISPATCH | LPNPU AI assist | Yes — predictive dispatch |
| THREAD CLASSIFICATION → CORE DISPATCH | OS dependency | None — fully hardware-native |

## Catalog entry `threaddirector` (verbatim)

- **Name:** Thread Director · **Codename:** Dedicated Scheduler Silicon · **Category:** Platform
- **Node:** Intel 04A
- **Tagline:** "Intelligence that never waits."
- **Short:** "A dedicated in-fabric scheduling tile — not a software layer — making sub-100-nanosecond core, GPU and NPU placement decisions."
- "Hardware-native 5-class core scheduling (UHP/DP/SPE/UHE/LPE) plus a sixth GPU-coupled dispatch class for RT/BVH work."
- "Decisions are made in under 100 nanoseconds, in silicon — not polled by an OS scheduler."
- "Co-pilots with LPNPU and GNA for predictive, AI-assisted task placement, and drives AFFINITY™ power-profile transitions across Battery / Adapter / Dock contexts."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Total CPU cores"**.
- NUMBERS-TABLE row **"TD decision latency"**.
- NUMBERS-TABLE row **"Supersaver reading"**.
- NUMBERS-TABLE row **"Performance band"**.
- NUMBERS-TABLE row **"Balanced profile name"**.
- NUMBERS-TABLE row **"Performance+"**.
- RESOLUTION-OPTIONS §4, §8
