# What Druid V2 inherits (already decided elsewhere)

These bind Druid. They are listed so no Druid round re-proposes them or contradicts them. Status comes from the source named in each line.

## Standing rules (Francis)
- HWTD gates everything. Nothing in Druid is "envelope gated" (hwtd-gating-rule).
- Scalability through cores: every block is designed as scalable cores, and HWTD makes scheduling more cores a non-problem.
- Security: zero-cost items only. Cost items are listed as awaiting Francis, never added.
- Reliability: 30-year life, ≤0.1% cumulative, no performance, efficiency or meaningful area cost. No runtime derating, no spare cores.
- SMT only on Sunset Cove (CPU rule; GPU thread slots are not SMT).
- Druid has NO display engine. Scan-out lives on the shared display tile (Francis, Dec 15).
- Nodes 04A, 06E, 14A-E and FOveros 2.0 are LOCKED.

## From the 06E node (locked, with approved post-lock changes)
- Inversa steep-switching devices at a 0.2 V floor; Vmin Ladder 0.20 / 0.25 / 0.30 V per island for hot arrays on assist cells.
- SRAM: signature cell 0.010 µm²/bit on a dynamic rail parking near 0.45 V for large arrays; 8T-style assist cell 0.013–0.014 µm²/bit at 0.2 V for small hot arrays.
- Per-island on-package regulators, thick backside rails; micro-voltage (~1–2 mV), micro-current (~10 mA) and ~1 MHz clock steps (fractional-N, glitch-free).
- Back-bias re-tune for aged islands; ECC and scrub on memories; upset counters and Island Sense Mesh sensors feed HWTD telemetry; DICE latches only at HWTD, regulator and PLL control.
- Junction self-heating cap Tj ≤ 105 °C (HWTD); must work across −55 to 125 °C external.
- Detail: docs/v2/intel/nodes/06E/.

## From Elementalist V2 (locked Dec 17)
- Shader compiles are an HWTD job class on Arctic Wolf (LPE) cores on every SKU, Atom included; three-tier compile (uber-shader, fast, optimized).
- ~~"One ISA for Druid and Elementalist"~~ Does NOT bind Druid: Francis ruled (Dec 17) that Druid keeps its own Xe4E instruction set, per V1. The Elementalist V2 line in shader-compile.md item 4 conflicts with this ruling (coordinator to handle; Elementalist is locked).
- Xe5 adopted Druid-style per-shader gating (sleep in 1 clock, wake in 2). That stays a Druid-born technology.
- Display-tile latency features (late warp, flip metering, HW XeLL) serve every GPU, Druid included.
- ZAM is one unified pool reached by every client; external DRAM on a third controller on every SKU.
- Core Ultra hosts (Dec 17): U / H / V parts carry Elementalist only; HK / HX keep Druid (U3 D310, U5 D330, U7 D360, U9 D390).
- ipc.md: "IPC gains cost little power compared with clock gains; these also feed Druid V2." Druid may adopt any Xe5 IPC item; each adoption is still a Druid proposal.

## From the CPU core V2 rounds (method references)
- Arctic Wolf (LPE, formerly Darkmont, 06E): Hush Loop kept as signature (front end gated during loop replay); per-cluster counters into HWTD.
- Venusmont 4: Swarm direction approved for polish.
- Francis (Dec 17): "forecast threads" rejected as an inferior V8 HyperBOOST. V8 flickers threads to ~10 GHz; an octet works on one thread at an effective 10 GHz.

## Method (how the V2 rounds were run)
1. Read V1 in depth first and quote it (v1-framing.md). Never re-propose V1 content.
2. Each proposal carries precedent, cost, and what must come true.
3. Nothing is decided until Francis decides. Coordinator rulings are recorded as coordinator rulings.
4. Questions and proposals go to the coordinator, not to Francis.
5. Document only: technologies, research, decisions, sources. No page plans.
