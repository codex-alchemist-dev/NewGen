# Lunar Eclipse V2 notes (UHE, Intel 06E)

Scope: the Eventide release's efficiency core. Notes only: Kept and Proposed items, V1 framing, open questions. No page plan.
V1 source: `Intel/Eventide/CPU/LunarEclipse/index.html`, read in full on main.

## V1 framing (quoted verbatim)

- Heading: "Last-generation P-core performance. E-core power consumption."
- Tagline stats: "+68% PPW vs Panther Lake LP-E"; "≥ PTL P-Core ST Performance"; "4.8 GHz Max Turbo"; "1.2W – 8W TDP Range".
- Section: "The LP Island Is First Choice, Not Fallback".
- Pipeline heading: "6-Wide Balance: Speed Without Waste". Body: "A 6-wide front-end provides enough instruction dispatch bandwidth to sustain the 4.8 GHz turbo clock target without requiring the circuit complexity … of wider designs." and "The 6-wide UHE design sits at the bend in this power curve … while avoiding the steep power escalation that comes with the 8-wide and 10-wide designs."
- Power argument: "A wider decode pipeline requires proportionally wider rename/allocate logic, a larger physical register file, and a wider issue window — each of which adds active power draw that scales super-linearly with width."
- Absences, stated as deliberate: "AVX-512 is not present on the UHE core. This is an explicit 06E efficiency tradeoff"; "AMX (Advanced Matrix Extensions) and P-SMT are absent"; "SMT None".
- Spec rows: Pipeline decode width 6-wide; L2 3 MB / core; TD dispatch priority Class 0 — First Assignment; V8 HyperBOOST Not supported.
- Cache stack: L0 48 KB / core; L1 128 KB / core; L2 3 MB / core; LP Island shared L3 8 MB; Kache Kore L4 bLLC 4 GB.
- Performance chart title: "P-Core Performance at E-Core Power"; "~4.8W · Compute Tile still off".
- Architecture callouts: "Per-Cluster Granular DVFS", "Resonant Clock Mesh (−30% clock power)", "Multi-Vt Adaptive Body Biasing", "Sub-Nanosecond Power Gating (<1ns)", "CET Shadow Stack", "LPNPU Co-Pilot Ready".

What changes under V2: the 6-wide headline, the 6-wide power argument, and the "+68%" and "P-core at E-core power" framing are rewritten around the 9-wide decode. V2 must restate them in V1's identity wording, with the new numbers.

## Kept

Dec 18: Francis rejected every V2 proposal that was not his own decision ("imma reject ALL of your proposals for now"). The P, X and T items and Blink are marked REJECTED at their entries; earlier labels are kept for the record. The four items below, X2 (via the ISA baseline), Syzygy, Both-Edge Clocking, Umbra/Penumbra, the two-stage curve, the ISA baseline, the L0 0.5 ns target and his card declines stand as his decisions.

- **Kept: 3×3 clustered decode, 9-wide.** Skymont's published point, read in the Chips and Cheese article: "three clusters capable of decoding a total of nine instructions per cycle", each cluster "a 3-wide decoder" plus its own micro-op queue. Rename is "limited to 8 instructions per cycle", and the core is "an eight-wide out-of-order core". Gracemont was 2×3 (6-wide). Lion Cove, the P-core, is 8-wide. Snappiness comes from the latency features below, not extra width.
  - Efficiency story (rewritten from V1's 6-wide argument): V1's power-curve logic holds per cluster. Each 3-wide cluster is small, independently gated, and only as active as the instruction stream needs. A monolithic 9-wide decoder would pay the super-linear cost V1 describes. Clusters spread it.
  - Trade-off stated up front: rename/allocate and the register file must still be sized for 8 per cycle. That cost is real and is the physics item for the coordinator.
- **Kept: load address and load value prediction, domain-isolated.** Predictor state is split per security domain and flushed on switches. Precedent: Apple M2+ (address), M3+ (value). Closes SLAP/FLOP-class leaks.
- **Kept: ahead branch prediction.** +4.4% IPC geomean at ~1.5× energy per prediction (ISCA 2025).
- **Kept: memory renaming.** Store-to-load forwarding at rename. Precedent: AMD since Zen 2.

## Proposed (awaiting coordinator)

Each item gives gain, area and power cost, and precedent. Area and power are not yet sized; the coordinator weighs them. Sizing tool: CACTI 7 in docs/v2/_toolbox.

- **P1. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: DECLINED (coordinator ruling, Dec 17, pending Francis's review, snappiness rule: adds latency). Decode-cluster power gating.** Idle 3-wide clusters gate off, so light work runs on one cluster. Gain: lower power at the core's main working point. Cost: gate switches and control, small area; power saved outweighs leakage of the gated cluster. Precedent: per-cluster gating in Skymont's cluster layout (cluster structure per the article; gating detail not stated there, to verify).
- **P2. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Cluster telemetry to HWTD.** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). Each decode cluster and rename group reports occupancy and temperature on the shared Island Sense sensors. Gain: HWTD sees the core at cluster granularity. Cost: sensor wiring only; sensing cost is shared HWTD telemetry under Francis's sensor rule.
- **P3. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Kept (coordinator ruling, Dec 17; pending Francis's review, under the "Yes, approve all" card; no net added latency). Deeper reorder buffer, 416 entries.** V1 says "OOO · efficiency-sized" with no number. Gain: more memory latency hidden at 8-wide rename. Cost: ROB area and wakeup/retire power, to size with CACTI. Precedent: Skymont 416 entries, up from 256 on Crestmont.
- **P4. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Kept (coordinator ruling, Dec 17; pending Francis's review, under the "Yes, approve all" card; no net added latency). Two-level branch target buffer.** A 1024-entry first-level BTB with zero-bubble taken branches, backed by an up-to-8K last-level BTB. Gain: taken branches cost no front-end bubble, which is what the clustered front end needs to stay fed. Cost: BTB SRAM area, sized with CACTI. Precedent: Skymont (1024 zero-bubble; 8K last level, up from 6K on Crestmont).
- **P5. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Hardware prefetch into L2.** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). Stride and stream prefetchers fill the 3 MB L2 ahead of demand. Gain: fewer L2 misses on streaming and array code, which the V1 "spreadsheet recalculation" case relies on. Cost: prefetch tables and the extra L2 traffic, small area and some power on wrong-path fetches. Precedent: standard in all current Intel and AMD cores; no specific core cited yet.

## Already decided, applied to this core (no new hardware)

- L1 and L2 SRAM use the approved 06E ECC and scrub, with upset counters to HWTD telemetry.
- The core's voltage islands use the approved 06E per-island regulators and Vmin Ladder.
- Gate-off leakage stays a separate static term under the "every chip idles below 1 W" rule.

## Rulings recorded (coordinator, Dec 16)

- The 9-wide (LNEC) above the 8-wide Solar Eclipse is intended: both widths were Francis's picks. The efficiency-versus-performance gap sits in back end and clocks, not the decoder.
- L1 stays at 128 KB unless a gain is shown worth the cost.
- Scope: the no-cost rule covers reliability and security add-ons only. Core design items are weighed on gain, area, power and precedent.

## Open questions

**For Francis (Dec 18, from V1-AUDIT.md):**
- V1 conflict: UHE max turbo is "4.8 GHz" on the CPU page and hub, but P9 SKU pages reach 5.1 GHz (P9-597DXL, P9-598DXXL) and Atom Ultra says "up to 5.0GHz". Which is right?
- V1 conflict: Atom Ultra has "2× Lunar Eclipse" on the family page and hub, but 4 UHE on the P9 SKU pages (3 on P9-599HF).
- V1 conflict: Atom 500 has "0-2× Lunar Eclipse" on the family page and hub, but 3 UHE on the A9 SKU pages.
- V1 conflict: Thread Director says UHE "16 cores". Only the Xeon X7/X9 SKUs carry 16; the rest carry 0 to 4.
- Rename width: the kept 3×3 decode item states rename at 8 per cycle (Skymont precedent), replacing V1's "6-wide register rename". Confirm 8, or set another width.

**Earlier notes:**
1. Skymont retire width is not stated in the article; 16-wide retire from the earlier search summary is unconfirmed.
2. Sizing of P1 to P5 with CACTI is not yet run.

## Sources

- Chips and Cheese, "Skymont: Intel's E-cores reach for the sky" (read in full, Dec 16): https://chipsandcheese.com/p/skymont-intels-e-cores-reach-for-the-sky. Decode, rename, ROB, BTB and cache figures above come from it.
- ISCA 2025 ahead branch prediction: +4.4% IPC geomean, ~1.5× energy per prediction (from the Elementalist V2 thread).
- Apple M2/M3 load address and value prediction; AMD Zen 2 memory renaming (from the Elementalist V2 thread).

## Bolder pass (Dec 16, second round)

Every item below was checked against V1 (page text above) and the v2-docs tree. Overlaps are named, not re-proposed. Gains are not yet simulated; they are stated as the reason for the item, and each needs a gem5 or equivalent run before a number is quoted.

Precedent facts are from the Chips and Cheese Skymont article, read in full on Dec 16:
- Integer schedulers 16 → 20 entries, four schedulers with two ports each.
- Seven AGUs: three load, four store. The data cache takes two stores per cycle.
- Store-to-load forwarding 2 cycles, against Crestmont's 3 to 7.
- L1 data latency 4 cycles (a regression from 3, not copied here).
- L2 TLB 3072 → 4096 entries; L1 DTLB 48 entries.
- Branch order buffer 96 entries, covering 23% of the 416-entry ROB.
- The article does not describe clock gating or clock stretching.

- **P7. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Adaptive clock stretch on LNEC clusters (extension, not new).** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). Solar Eclipse V2 proposes per-cluster critical-path monitors with adaptive clock stretch (its P1). LNEC would use the same mechanism on its 3×3 clusters. Gain: droop margin comes off the voltage floor, so the 0.25 V headline has more room. Cost: one replica monitor per cluster, small area. Precedent: AMD Steamroller adaptive clocking (RealWorldTech, https://www.realworldtech.com/steamroller-clocking/, read at summary level only). Physics of stretch under 3×3: to verify with the Solar Eclipse droop numbers.
- **P8. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Two-cycle store-to-load forwarding and two store ports to L1D.** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). V1 gives no forwarding latency for LNEC. Gain: store-heavy code and short dependency chains through memory; memory renaming (kept) already removes some of these, so the gain overlaps with it. Cost: forwarding network and store-queue CAM, small to moderate area. Precedent: Skymont 2-cycle forwarding and two stores per cycle.
- **P9. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Kept (coordinator ruling, Dec 17; pending Francis's review, under the "Yes, approve all" card; no net added latency). L2 TLB at 4096 entries behind a 48-entry L1 DTLB.** V1 names no TLB sizes. Gain: fewer page walks for working sets near the 3 MB L2. Cost: TLB SRAM. A 4096 × 8 B array is 32 KB, below CACTI 7's 16-way range at 22 nm, so it is unsized. Precedent: Skymont (3072 → 4096 entries, 48-entry L1 DTLB).
- **P10. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: 96-entry branch order buffer.** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). Sized against the 416-entry ROB in P3; covers about 23% of the ROB. Gain: how many speculative branches can be outstanding while the ROB runs deep. Cost: BOB storage, unsized. Precedent: Skymont (96 entries; the article notes it shrank relative to Crestmont, so the depth is a choice, not a default).

Items rejected in this pass, to keep the list honest:
- A third load port per thread: that is Sunset Cove's A4 and is a DP question. LNEC is single-thread (SMT None, V1).
- Wider L1 latency or a 3-cycle L1D: a V1-sized clock question for the 4.8 GHz target; not proposed here.
- Anything that changes L2 size: the kept decision is "L2 unchanged".

Open for the coordinator:
- Gains need a simulation. gem5 is in the toolbox. Say whether to run it before the merge.
- Skymont retire width is still not stated in the article.

## Addition to kept item: HWTD-gated load prediction (proposed)

Kept item: load address and load value prediction, domain-isolated (unchanged). Proposed addition, marked proposed, awaiting coordinator:

- **P11. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: HWTD gates the predictor and sets its confidence threshold.** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). Nothing in Eventide is envelope-gated. HWTD gates every block, and AFFINITY is an instruction to HWTD, not a gate of its own. HWTD sets the predictor's confidence threshold from its telemetry (including the memory-bound counter below) and from AFFINITY instructions. HWTD can also power-gate the predictor tables and re-enable them when its telemetry shows a memory-bound phase. No fixed tiers are specified here.
- **Gain:** the predictor issues only where HWTD telemetry says it is accurate enough to pay for a flush. Gain not simulated.
- **Cost:** per-entry confidence counters (small area); threshold logic in HWTD (negligible); power-gate switches on the predictor tables (small area); the memory-bound counter (below).
- **Trade-off:** the flush cost of a wrong prediction against the gain from the prediction. HWTD's threshold is the mechanism that sets the balance; the break-even point needs a simulation.
- **Memory-bound detector (V2 addition to HWTD telemetry, not V1).** A per-core stall counter in the style of top-down memory-bound analysis, fed to HWTD. It fits the sensors-everywhere rule. The V1 page names no such counter.
- **Precedent:** confidence-thresholded value prediction is the standard way predictors limit mispredict cost. Specific precedent for HWTD-set thresholds: none sourced; this is a Eventide design choice, not a precedent claim.


## Round 3 (Dec 16, evening): proposals, checked against V1 and v2-docs

V1 check: the V1 Lunar Eclipse page has no critical-path monitor, no clock stretch, and no ageing monitor (searched the page text for "critical", "stretch", "ageing", "monitor": no matches). The resonant mesh and multi-Vt ABB are the V1 clock and leakage items.

- **P12. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Critical-path monitors with clock stretch on LNEC clusters (extension of P7, not new).** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). Replica critical paths sit in each 3-wide decode cluster and report timing slack to HWTD. The clock stretches for a few cycles on a detected droop, instead of holding a static guardband. This is the Solar Eclipse P1 mechanism (solar-eclipse/v2-notes.md, P1) applied to LNEC's clusters. P7 above already lists clock stretch; P12 adds the monitor detail. Gain: guardband comes off the voltage floor. Cost: one replica monitor per cluster, small area; sensing cost is shared HWTD telemetry. Precedent: Solar Eclipse P1 cites adaptive clock stretching and droop monitors in server CPUs. Not simulated.
- **P13. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Ageing monitors feeding HWTD (core-level application of an approved node item).** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). The node decision already applies: ageing monitors on every island feed HWTD and the voltage ladder (nodes/04A/RELIABILITY.md; 06E RELIABILITY.md; FRANCIS-DECISIONS, Dec 16 19:46 PH). This item only asks that LNEC's clusters report through them. No new hardware is proposed here. Cost: zero beyond the approved sensors. Gain: Vmin tracking as the core ages, with no runtime derating. V1 has no ageing monitor on this core, so this is an addition at the core level.

## L0 target for UHE (Francis decision, relayed by the coordinator, Dec 16)

- **Target: L0 hit latency 0.5 ns.** One cycle up to 2 GHz. About 3 cycles at the 4.8 GHz turbo (0.5 ns × 4.8 GHz = 2.4 cycles, rounded up).
- **Mechanisms that reach it**, from caches/l0/ (proposals in the L0 rounds, not all decided for UHE): banking (cluster-banked L0, Q1 in ROUND2); way prediction (Q3); low-swing bitlines (Q7 in ROUND2, extended by E3 in ROUND3); early tag match (S6 in ROUND4); drowsy ways under HWTD (E1 in ROUND3, retention floor 0.30 V on 06E); predictive bank wake (E2 in ROUND3, with round-1 bank sleep).
- **Conflict to flag.** caches/l0/ROUND4.md sets a 0.2 ns, one-cycle-at-5-GHz target for UHP and DP and says UHE is exempt unless Francis says otherwise. The 0.5 ns UHE target is the coordinator's relayed decision and is not yet in the L0 docs. The L0 README also keeps the UHE L0 at V1's 48 KB. Recorded here as the UHE target; the L0 README should carry it too, to be confirmed by Francis.

## x86 efficiency (proposed round, Dec 16 evening)

Purpose (Francis): show that x86 efficiency is not a myth. Built on proof that exists, then on proposals. Gains are not simulated. Each proposal says whether HWTD gates it.

### Evidence base (sourced)

- **ISA does not decide energy.** Blem, Menon and Sankaralingam, "Power Struggles: Revisiting the RISC vs. CISC Debate on Contemporary ARM and x86 Architectures," HPCA 2013. Key finding 9: "ISA's impact on energy is insignificant." Abstract: "The ISA being RISC or CISC seems irrelevant." https://class.ece.iastate.edu/tyagi/cpre581/papers/HPCA13powerstruggles.pdf
- **x86 is not the instruction-count problem.** The same paper: x86 micro-op to macro-op ratio "often less than 1.3x" (P6), and executed x86 instructions "up to 25% shorter than ARM" (P8).
- **Hirki et al. (CoolDC 2016):** "the x86-64 instruction set is not a major hindrance in producing an energy-efficient processor architecture." Also: Haswell's decoder used "3-10% of package power." Quoted via Chips and Cheese, "ARM or x86? ISA Doesn't Matter" (https://chipsandcheese.com/p/arm-or-x86-isa-doesnt-matter). Its own heading: "Implementation Matters, not ISA."
- **Decode share bound.** Zen 2's fetch and decode path "consumes around 4-10% more core power" than the op-cache path (Chips and Cheese). This is the ceiling on what decode-once can save on hot code.
- **V1's own claims (verbatim, to restate with new numbers):** "+68% PPW vs Panther Lake LP-E"; "a core that meets or exceeds the single-threaded performance of the last-generation flagship P-core"; "Efficiency Is an Architecture, Not a Compromise"; "AVX-512 is not present on the UHE core. This is an explicit 06E efficiency tradeoff."
- **Not yet read:** Lunar Lake and Skymont measured battery and efficiency data. Not used as proof until a primary source is read.

### Proposals

- **X1. DECLINED (Francis card, Dec 17, "Skip it": "Store Lunar Eclipse's decoded instructions in Kache across context switches?"; "Hot code decodes again after switches."). Persistent µop store in the Kache IGZO tier ("decode once").** Decoded µOPs of hot code persist across context switches and sleep. The x86 decoders stay power-gated while the hot set replays. Gain: capped at the measured decode share, about 3 to 10% of package power (Hirki et al., Haswell). The Zen 2 figure (4 to 10% of core power, Chips and Cheese) is a cross-check only. Eventide's own share is not sized. Cost: IGZO tier capacity and refresh energy; a µOP tag and invalidation on self-modifying code. Overlap: extends V1 µOP cache and round-2 Q1 (hybrid byte and µOP lines, L0 side); this is the persistent store. HWTD-gated: yes (HWTD decides what persists and when decoders gate). Precedent: Transmeta code-morphing translation cache; µOP caches (Zen 4 op cache, Golden Cove decoded stream buffer, per the L0 docs).
- **X2. DECIDED via the ISA baseline (Francis, Dec 16; see the ISA baseline section). APX on the UHE (32 GPRs).** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). V1 lists no APX: the Lunar Eclipse ISA list is AVX2, VNNI, CET, SSE4.2, with AVX-512 struck and AMX absent. So APX is new for this core. Intel's prototype on SPEC CPU2017 Integer: about 10% fewer loads, more than 20% fewer stores, about 10% fewer instructions. No energy or power figure in the source; Intel says register accesses use "significantly less dynamic power" than loads and stores. Cost: register file growth (the 32-register file doubles the GPR SRAM), area not sized. Whether Eventide's ISA includes APX is not in any V1 page; the coordinator's note that "Arctic Wolf has it proposed" is not in the repo and is unverified. HWTD-gated: no (ISA choice). Precedent: Intel APX, https://www.intel.com/content/www/us/en/developer/articles/technical/advanced-performance-extensions-apx.html.
- **X3. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Kept (coordinator ruling, Dec 17; pending Francis's review, under the "Yes, approve all" card; no net added latency). Narrow-width operand gating.** Operations on small values power only the low lanes. Gain: the paper's narrow-operand fraction is the bound; not re-read here. Cost: operand-width detection, small area. HWTD-gated: yes, per block. Precedent: Brooks and Martonosi, "Dynamically Exploiting Narrow Width Operands to Improve Processor Power and Performance," HPCA 1999 (from memory; not re-checked).
- **X4. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Kept (coordinator ruling, Dec 17; pending Francis's review, under the "Yes, approve all" card; no net added latency). Silent-store elimination.** Stores that rewrite the same value never write. Gain: store-port and L1D write energy on silent stores; fraction not sized. Cost: a read-before-write check on the store path, small area. Overlap: memory renaming (kept) and P8 (store ports). HWTD-gated: yes. Precedent: Lepak and Lipasti, "On the Value Locality of Store Instructions," ISCA 2000 (from memory; not re-checked).
- **X5. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Kept (coordinator ruling, Dec 17; pending Francis's review, under the "Yes, approve all" card; no net added latency). Instruction reuse (memoization).** Results of repeated instructions with the same inputs are reused. Gain: skipped execution energy on repeated pure instructions; not sized. Cost: a reuse buffer with input tags, area and a read per instruction. HWTD-gated: yes. Precedent: Sodani and Sohi, "Dynamic Instruction Reuse," ISCA 1997 (from memory; not re-checked).
- **X6. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Kept (coordinator ruling, Dec 17; pending Francis's review, under the "Yes, approve all" card; no net added latency). Extended macro-op fusion at decode.** Fewer µOPs per instruction. Gain is bounded by the micro-op ratio: Blem's "less than 1.3x" leaves little to remove, so the gain is small. Overlap: round-3 H5 (fused macro-ops at fill) on the L0 side. HWTD-gated: no. Precedent: Intel Core macro-fusion of compare-and-branch pairs (2006, per the L0 round-3 notes).
- **X7. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: DECLINED (coordinator ruling, Dec 17, pending Francis's review, snappiness rule: adds latency). Clockless islands for bursty units.** Asynchronous blocks for units that idle in bursts, so they draw no clock power between bursts. Gain: clock power of the island while idle; not sized. Cost: handshake logic and design flow risk. Overlap: per-cluster DVFS and gating (V1). HWTD-gated: yes. Precedent: ARM AMULET, the asynchronous ARM cores from Manchester (Furber et al.; not re-checked by search).
- **X8. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Energy-per-instruction counters to HWTD, exposed to the OS.** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). A live energy-per-instruction count per core. Gain: this is the measurement the proof rests on, and it lets HWTD and the OS trade efficiency against work. Cost: counter logic, small area. V1 Thread Director has telemetry from tiles but no energy counter (searched the page text). HWTD-gated: it is the HWTD input. Precedent: Intel RAPL energy counters (from memory; not re-checked).

### Summary (for the coordinator's physics pass)

- Strongest sourced point: ISA does not set energy (Blem 2013; Hirki 2016). The efficiency case rests on microarchitecture, which is what this core spends its design on.
- Sourced savings bounds: decode share 3 to 10% (Haswell) and 4 to 10% (Zen 2) for X1. APX prototype gives fewer loads and stores (X2), not an energy number.
- Everything else is unsimulated. Gains marked as ranges only where a source gives one.
- Items from memory are marked "not re-checked": X3, X4, X5 and RAPL in X8.

## Eclipse Syzygy: shared state with the Solar Eclipse (decided, Dec 17)

Decision (Francis, Dec 17): keep it, as a sensible shared feature and not as the core's secret sauce. Lunar Eclipse and Solar Eclipse share one internal state format. Recorded here as decided; the Solar Eclipse thread mirrors it.

### What the shared state contains

- Decoded µOPs for hot code (from X1, the persistent µOP store).
- Branch-predictor history.
- Value-prediction confidence (the kept load address and value predictor, with P11's HWTD-set threshold).
- Hot L0 traces (the L0 trace store on UHP, round 2 Q2 and decided hot-paths-only).

### What it does

When HWTD promotes a thread from Lunar Eclipse to Solar Eclipse, or demotes it back, the thread's state in this format migrates with it. The target core starts warm rather than cold. Migration is HWTD's decision; the transfer is over the on-package fabric. X1's µOP store is the source of the decoded µOPs in the state.

### V1 check

- V1 has thread migration between UHE and Compute Tile cores. Lunar Eclipse page: "A thread can migrate from a UHE core on the LP Island to a DP core on the Compute Tile (or vice versa) without paying a cache coherency penalty at the bLLC level."
- That V1 claim covers the shared bLLC only. V1 does not carry private state (L0, L1, L2, predictor state) across a migration, and it does not describe any migration of predictor or µOP state. Syzygy is new, and it must not be read as contradicting the bLLC statement.
- V1 pre-warming: the only pre-warm in the V1 pages is "2D Kanvas is pre-warmed" (Thread Director page, a GPU block). No CPU cache or predictor pre-warm is in V1, so Syzygy adds one.
- V1 Thread Director migrates threads and "remember[s] the lesson", meaning the prediction model learns from each migration. That is the decision input for Syzygy; the state transfer is new.

### Constraints this creates (for the coordinator's check)

1. **Domain isolation (kept).** Predictor state is split per security domain and flushed on switches. A migrated state keeps its domain tag. A cross-domain migration flushes, so Syzygy cannot carry state between domains.
2. **Format independence.** The L0 is 48 KB on Lunar and 96 KB on Solar (V1 sizes). The shared format must not assume either size; a trace or µOP entry is one unit that either core can hold.
3. **Transfer cost.** Each migration moves the state over the on-package fabric. The state size is not sized here. Break-even is the migration's energy against the cold-start cost it avoids; the same break-even form used for decode gating (Sunset Cove notes) applies.
4. **HWTD-gated: yes.** HWTD decides promotion and demotion, and the transfer.

### Proposals

- **S-1. Shared state format (Lunar and Solar).** One format for µOPs, predictor history, value confidence and L0 traces. Gain: a promoted thread starts warm. Cost: format logic on both cores, small area; the state buffer is not sized. Precedent: none sourced yet.
- **S-2. HWTD-driven migration of that state.** Promotion and demotion move the state with the thread; the target restores it into its private structures. Gain: no cold-start penalty after a switch between the cores. Cost: transfer energy and fabric bandwidth, not sized. Precedent: none sourced; V1's Thread Director migration is the decision side.
- **S-3. Domain-tag preservation across migration.** Migrated state carries its security domain tag, and cross-domain migration flushes (kept isolation rule). Gain: keeps domain isolation intact under migration. Cost: tag bits per entry. Precedent: the kept domain-isolated predictor.

### Open for the coordinator

- Sizing of the state and of the transfer, once the format is fixed.
- A sourced precedent for predictor-state migration; none has been found yet.
- The Solar Eclipse thread mirrors this section; its L0 numbers (96 KB) are V1 and are not restated here.

### Transfer cost (coordinator estimate, not sized in these notes)

- Migratable state: about 100 to 200 KB (predictor tables, the hot slice of the L0 and µOP store, value confidence).
- Transfer over the photonic fabric at about 1 TB/s per link: 100 KB is about 0.1 µs; 200 KB is about 0.2 µs. The coordinator's comparison to a V8 window rests on the V8 window length, which is not stated in these notes.
- The state can stream lazily, hottest first, so the target starts on its hottest entries before the full transfer completes.
- Caveat: the 1 TB/s figure is per link. A migration that uses one link is the case above; more links would shorten it, not lengthen it.

## Both-Edge Clocking for UHE (decided, Francis, Dec 16 evening; name TBD)

Decision: kept for the Lunar Eclipse. Flip-flops latch on both clock edges, so the clock grid runs at half frequency for the same work. NOT on Solar Eclipse: V8 start and stop makes duty-cycle control fragile there.

### V1 check

- V1 has the resonant clock mesh: "the resonant mesh reduces clock network power by approximately 30%". V1 has no dual-edge or double-pumped clocking on this core. The grep of V1 text found no "edge" or "duty" entries.
- The v2-docs grep found only the L0 double-pump rejection (caches/l0 ROUND3 H6, for DP at 5.2 GHz, which would need 10.4 GHz) and the Venusmont AVX-512 double-pump item (T1, dropped). Neither conflicts: UHE runs at 4.8 GHz, and Both-Edge Clocking is a clock-grid change, not an array double-pump.

### Figures (coordinator estimates, not measured)

- Clock power saved: about 35 to 45% on top of the resonant mesh. The two multiply rather than add: the resonant mesh recycles energy per cycle, and both-edge latching halves the cycles. Against a conventional mesh, the combined clock-network saving is about 55 to 62% (0.70 × 0.55 to 0.70 × 0.65 of the conventional figure).
- Core dynamic power saved: about 8 to 12%, because the clock network is a smaller share of Lunar's dynamic power than the earlier 10 to 15% estimate assumed.
- Flip-flop area: +10 to 20%, about 1 to 3% of the core.

### Points to settle before these figures go in a node or a page

1. **Baseline (settled by the coordinator).** The 35 to 45% is measured on top of the resonant mesh's 30%, not against a conventional mesh. The savings multiply; they do not add.
2. **Duty cycle.** Both-edge latching needs a clean 50/50 duty cycle. The resonant mesh gives one (coordinator note). Skew and hold margin at both edges are not sized.
3. **Flip-flop area.** The +10 to 20% flip-flop area is the cost; it is shown as a share of the core, not of the clock network.

### Precedent

- Dual-edge-triggered flip-flop research (general; no single paper cited here).
- Pentium 4 double-pumped ALUs (V1 Eventide does not reference it; the precedent is general knowledge, not re-checked by search).

### HWTD

Not stated by the coordinator; no HWTD gate is recorded for this item.

## Umbra and Penumbra execution (kept, Francis, Dec 16 evening)

Kept as the Eclipse family's signature technology, shared by Lunar Eclipse and Solar Eclipse. Product voice. Gain is a coordinator estimate; nothing here is simulated, and no area is sized.

V1 check: no Umbra, Penumbra, slack-based steering, or split register file appears in any V1 Eventide page (searched every CPU, family and tile page text). V1's execution text stays as V1 wrote it: "INT EXECUTION PORTS: ALU · AGU · branch" and "FP / VECTOR PORTS: AVX2 · VNNI · SSE4.2". The umbra and penumbra split is new.

### What it is

1. **Two lane clusters, each with its own scheduler and queue, both issuing every cycle.** Umbra is a few fast lanes. Penumbra is wide lanes, running near Vmin on their own regulator island. A cross-cluster bypass costs one extra cycle. Precedent for a cross-cluster bypass penalty: the Alpha 21264 integer clusters and the AMD Bulldozer integer clusters (from memory; not re-checked).
2. **Steering by slack, not only by critical or non-critical.** An instruction with one cycle or more of slack goes to penumbra. Precedent: Fields, Bodík and Hill, "Slack: Maximizing Performance Under Technological Constraints," ISCA 2002 (confirmed from its ISCA 2002 listing). The earlier criticality-prediction paper by the same group is from memory and not re-checked; its year is not used in any claim here.
3. **Split register files.** A small hot register file sits on umbra; a larger, slower one sits on penumbra.
4. **Umbra owns the L0 load path; penumbra uses L1.** On Lunar Eclipse the L0 target is 0.5 ns: single-cycle up to 2 GHz, about 3 cycles at the 4.8 GHz turbo (Francis, decided; round 4).
5. **HWTD sets the umbra-to-penumbra ratio, live.** At the lowest operating points umbra is gated and penumbra carries all work. Under heavy instruction-level parallelism, HWTD can raise a penumbra island's voltage so it acts as extra umbra lanes. The ratio is HWTD's decision from its telemetry and AFFINITY instructions. Nothing here is envelope-gated.
6. **Estimate (coordinator, not measured):** about 25 to 35% lower energy per instruction at equal performance on Lunar Eclipse.

### Ruling (coordinator, Dec 16)

The conflict is resolved in favour of the 0.5 ns L0 target. Umbra owns the L0 load path, which is about 3 cycles at 4.8 GHz, not a single cycle. The single-cycle figure applies only up to 2 GHz.

### Open checks

- Area of the second scheduler and queue, and of the split register files.
- The cross-cluster bypass cost against the 25 to 35% estimate, once the bypass rate is measured.
- Regulator behaviour when HWTD raises a penumbra island's voltage (interacts with the Vmin ladder and the per-island regulators already kept for 06E).

## Two-stage performance-per-watt curve (kept, Francis, Dec 16 evening)

Kept. Lunar Eclipse has two stages on its performance-per-watt curve. Stage 2 is where its efficiency techniques relax and performance keeps climbing.

### Stage 1: the steep efficiency curve

- Penumbra-heavy steering (Umbra/Penumbra, kept).
- Near-Vmin island voltages on the 06E ladder.
- All saving techniques on: drowsy L0 ways (E1), predictor thresholds set high by HWTD (P11), bank sleep (round 1), decode-cluster gating (P1).
- Performance rises steeply per watt. This is the range the V1 page describes as the "UHE operating zone".

### Stage 2: the plateau and the lift

- The curve flattens when stage 1 runs out of cheap performance.
- HWTD then opens umbra, raises island voltages (within the per-island regulator range) and relaxes the saving techniques: predictor thresholds drop, L0 ways wake, banks stay awake.
- Performance keeps climbing toward the 4.8 GHz turbo. Performance per watt falls in this stage, but it keeps climbing in absolute terms.

### Why Lunar still runs at all-core maximum (coordinator physics)

- On the X9-599HKX at all-core maximum, the marginal performance per watt of a Lunar thread stays above the marginal performance per watt of the UHP, DP and SPE cores. Those cores sit high on their own voltage-frequency curves, so their marginal cost per added unit of performance is steeper.
- HWTD therefore keeps UHE threads active at maximum load. This is the same logic as hybrid E-cores adding multithreaded throughput.

### Sketch (shape only, no numbers)

```
performance
   ^                                         stage 2: relaxed savings, voltage up
   |                                       ____________________________
   |                              ________/   (still rising, slope lower)
   |                   ________/
   |        ______/   <- knee: HWTD opens umbra, lifts voltage
   |  _____/          <- stage 1: steep efficiency curve, all savings on
   |_/
   +---------------------------------------------------------> power
```

- The knee is not placed on a power or performance value. Its location depends on the stage-1 voltage floor (06E ladder) and the stage-2 voltage ceiling (per-island regulators), neither of which is fixed by a V1 number.
- The V1 page's "UHE operating zone (1.2–5 W)" is the V1 range for the whole curve, not the knee.

### Consistency checks

- Stage 2 uses only HWTD decisions, not an envelope tier. This matches the rule that nothing in Eventide is envelope-gated; AFFINITY sets the instructions and HWTD acts on them.
- The voltage lift in stage 2 is the same HWTD-driven penumbra-to-umbra promotion as in the Umbra section (point 5).
- The ledger (perf-per-watt) measures the stage-1 point. Stage 2 is above it in performance and below it in performance per watt. Ledger numbers do not cover stage 2 yet.

### Open

- Where the knee falls, in watts and in performance: needs the node voltage ceiling and floor, and a simulation.
- Whether the stage-2 marginal performance per watt stays above the UHP, DP and SPE marginal at all-core maximum. The coordinator's argument is physics, not measured; it needs the X9 power envelope to test.

## ISA baseline: APX and AVX10.2 on every Eventide core (decided, Francis, Dec 16 evening)

Decision: every Eventide core gets the Nova Lake ISA baseline: APX and AVX10.2, with 512-bit vectors. This supersedes the V1 Lunar ISA list where they conflict, and X2 (APX on Lunar) moves from proposed to decided.

Public basis: Intel confirmed AVX10.2 and APX for Nova Lake (TechPowerUp, Nov 13, 2025, https://www.techpowerup.com/342881/intel-officially-confirms-avx10-2-and-apx-support-in-nova-lake). TechPowerUp reported AVX-512 on both P-cores and E-cores (July 7, 2026, https://www.techpowerup.com/350572/intel-nova-lake-to-feature-avx-512-on-both-p-cores-and-e-cores). The headlines were checked by search; the articles' bodies were not read.

### V1 override, stated plainly

- V1 Lunar Eclipse page: "AVX-512 is not present on the UHE core. This is an explicit 06E efficiency tradeoff." The ISA line strikes AVX-512 ("Strikethrough = not available on UHE tier. AVX-512 excluded — 06E efficiency tradeoff.").
- V1 Lunar also says: "When a workload genuinely requires AVX-512 ... the Thread Director will route it to UHP, DP, or SPE cores." That routing is superseded for Lunar by the baseline below.
- V1 Darkmont page strikes AVX-512 too. The Darkmont V2 notes already list the same question as open (P6, AVX10 at 256-bit only). This decision should be read across to Darkmont by the coordinator.
- AMX stays absent on Lunar (V1). The baseline lists APX and AVX10.2 only.

### What Lunar gets

- **APX (decided, was X2).** 32 general-purpose registers, as in the Intel APX article. Prototype figures (about 10% fewer loads, more than 20% fewer stores, about 10% fewer instructions on SPEC CPU2017 Integer) are the only sourced figures; the power claim is qualitative. The ledger's row D moves from "unverified ISA" to decided baseline; its multiplier range (1.00 to 1.11) is unchanged.
- **AVX10.2, 512-bit (decided).** Coordinator ruling: 512-bit operations run double-pumped on the 256-bit penumbra lanes. Each 512-bit op takes two cycles on those lanes. Cost is per-op latency and throughput at 512 bits, not extra 512-bit silicon. V1's argument for leaving AVX-512 out of Lunar was idle leakage through large datapaths; a double-pumped datapath is the answer to that.

### Points to settle

1. **Double-pump on Lunar vs full width on Venusmont.** Francis decided full-width AVX-512 on Venusmont and dropped the double-pump there (Venusmont notes, T1 dropped). The coordinator's Lunar ruling is double-pumped. These are different cores with different tradeoffs, but the reason should be stated in the record. Francis to confirm.
2. **Performance on 512-bit code.** Two cycles per 512-bit op halves that code's throughput on Lunar. This is the stated cost; no simulation yet.
3. **Darkmont.** The same baseline question applies to the LPE core and is not decided here.

## Technology sweep (proposed, Dec 17)

Brief from the coordinator, relaying Francis: push Lunar Eclipse to the extreme of its niche (efficiency at office and web work, plus the burst IPC that keeps it snappy), with every technology that helps, new or old. Everything below is PROPOSED. Nothing here is decided, and no area or power figure is sized. V1 was re-read first: the items below do not repeat V1's resonant clock mesh, multi-Vt ABB, sub-ns power gating, CET, VNNI, the LPNPU link, the L0/L1/L2 sizes, the photonic Kache path, or the APX and AVX10.2 baseline. They also do not repeat anything in P1–P13, X1–X8, the Kept list, S-1 to S-3, Umbra/Penumbra, Both-Edge, or the two-stage curve.

Each item gives: what it does, gain, cost, precedent, and a V1 check. Items marked **conflicts with V1** or **parked (zero-cost rule)** need a Francis call. Francis's rule for Lunar (Dec 17): last-gen P-core snappiness, and nothing that slows work. Under it, T1, T4, T5, T6 and T12 are declined; T9 and T10 are declined from their own cards.

- **T1. Pipeline gating on low-confidence branches. DECLINED (Francis, Dec 17, rule: last-gen P-core snappiness, nothing that slows work).** Loses performance on hard branches. Original proposal kept below for the record. Fetch stops when a branch's prediction confidence is low, so less wrong-path work is done and less energy is spent on squashed instructions. Gain: energy on mispredicted paths. Cost: some IPC is lost while fetch is held. The confidence threshold is set by HWTD, as in P11. Precedent: Manne, Klauser and Grunwald, "Pipeline gating", ISCA 1998. V1 check: not in the V1 Lunar page.
- **T2. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Kept (coordinator ruling, Dec 17; pending Francis's review, under the "Yes, approve all" card; no net added latency). Store-set memory dependence prediction.** Loads predict which earlier stores they depend on, so they wait only when needed and memory-order replays drop. Cost: two small tables, sized with CACTI. Distinct from memory renaming, which forwards at rename. Precedent: Chrysos and Emer, "Memory dependence prediction using store sets", ISCA 1998. V1 check: absent.
- **T3. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Move and zero-idiom elimination at rename.** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). Register moves and zeroing idioms are resolved at rename and cost no execution port. Gain: fewer ALU operations on common office code. Cost: small. Precedent: shipping x86 cores since Ivy Bridge (move elimination). V1 check: absent from the Lunar page. Check against Skymont before merge, since it may already be standard there.
- **T4. Compressed L2 lines. DECLINED (Francis, Dec 17, rule: last-gen P-core snappiness, nothing that slows work).** Decompression adds latency on the L2 hit path. Original proposal kept below for the record. Base-delta-immediate compression of 3 MB L2 lines raises effective capacity and cuts fabric transfers, and the photonic link's energy per transfer makes that the bigger saving. Cost: compressor and decompressor on the L2 path, with a few cycles of latency. Gain figures are coordinator estimates until simulated. Precedent: Pekhimenko et al., "Base-Delta-Immediate Compression", PACT 2012. V1 check: absent.
- **T5. Gain-cell (IGZO) tier for cold L2 ways. DECLINED (Francis, Dec 17, rule: last-gen P-core snappiness, nothing that slows work).** Slower access. Original proposal kept below for the record. Lightly used L2 ways move to a denser, lower-standby-power gain-cell array. This reuses the IGZO tier already in X1, and does not add a new tier. Cost: retention and refresh control, with extra access latency on cold ways. Precedent: IBM POWER7 eDRAM L3, and the IGZO tier in X1. V1 check: the Lunar page lists L2 as SRAM only.
- **T6. Selective cache ways with way prediction on L1D. DECLINED (Francis, Dec 17, rule: last-gen P-core snappiness, nothing that slows work).** A wrong way prediction costs a cycle, and the rule allows only a zero-latency fallback. Original proposal kept below for the record. Way prediction reads one way per access, and idle ways are gated. Gain: less energy per load. Cost: a way-predictor table, and a cycle lost on each misprediction. Precedent: Albonesi, "Selective cache ways", MICRO 1999. V1 check: absent.
- **T7. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: Register-file cache for the operand hierarchy. DECLINED as a latency-bearing cache (coordinator, Dec 17, under Francis's snappiness rule).** A register-file cache miss adds read latency, so it fails the rule. It stays open only as a pure energy filter that is never on the critical read path. Original proposal kept below for the record. A small hardware-managed register-file cache catches most operand reads, so the main register file is read less often. Cost: a small cache, and it must sit alongside the split register files already in Umbra/Penumbra. Precedent: Gebhart et al., ISCA 2011. V1 check: absent.
- **T8. REJECTED (Francis, Dec 18: "imma reject ALL of your proposals for now"). Earlier label kept for the record: More L1D fill buffers for memory-level parallelism.** Kept (Francis card, Dec 17, "Yes, approve all": "Mark every listed core technology as approved in the notes?"). More outstanding misses let the L2 streaming work from P5 overlap. Cost: fill-buffer area and some control power, sized with CACTI and the physics pass. Precedent: standard in every modern OOO core, sized per core. V1 check: no fill-buffer count given.
- **T9. Sub-threshold penumbra lanes with Razor-style replay. DECLINED (Francis, Dec 17, card "Add a sub-threshold mode to Lunar Eclipse's penumbra lanes?": "Skip it").** No sub-threshold mode on the penumbra lanes. Original proposal kept below for the record. Penumbra lanes run below the nominal Vmin, with error-detecting latches. A detected error replays the instruction, at a cycle cost that only occurs on errors. Gain: lower energy per operation at the penumbra's floor. Cost: detection latches (area) and replay logic. Extends the Umbra/Penumbra penumbra lanes and the 06E Vmin ladder already decided. Precedent: Ernst et al., "Razor", MICRO 2003; Intel's sub-Vt IA-32 "Claremont" processor, ISSCC 2012. V1 check: no sub-threshold mode in V1. Reliability rule: replay has no steady performance cost, but the error detectors are added area.
- **T10. Dynamic SMT2 burst on the penumbra cluster. DECLINED (Francis, Dec 17, via the coordinator's card "Give Arctic Wolf or Lunar Eclipse a 2-thread SMT mode?": "Neither").** No SMT burst on the penumbra; V1's no-SMT wording stands. Original proposal kept below for the record. When HWTD sees two runnable threads, the penumbra cluster can run a second thread, and SMT turns off otherwise. Gain: throughput for multi-threaded bursts without a second always-on core. Cost: thread arbitration on the penumbra cluster. V1 says the UHE has no SMT, and that P-SMT "would add thread arbitration complexity that conflicts with" its design. Francis needs to decide whether this reverses that. Precedent: IBM POWER7 dynamic SMT switching.
- **T11. Memory tagging on L1D. Parked (zero-cost rule).** ARM-style memory tags of 4 bits per 16-byte granule catch out-of-bounds and use-after-free access. Cost: about 3% of L1D storage, so it is not zero-cost. It is parked as proposed under the security rule. Precedent: ARM MTE, shipping on Armv8.5 cores, including phones in 2023. V1 check: x86 ChkTag is in the overnight research, not in the V1 Lunar page.
- **T12. Compressed instruction lines in the front end. DECLINED (Francis, Dec 17, rule: last-gen P-core snappiness, nothing that slows work).** Expansion at fetch adds latency. Original proposal kept below for the record. Instruction lines held in L1I are compressed and expanded at fetch. This overlaps X1, which stores decoded µops in the IGZO tier, so it is kept only as the fallback if X1 is cut. Cost: expansion logic on the fetch path. Precedent: IBM CodePack for code compression. V1 check: absent.

**Open for the coordinator's physics pass:** gains for T1, T2, T4, T6 and T7 are unsimulated. The gem5 run on P8–P10 is the nearest check. T9 and T10 are declined. T11 stays parked under the zero-cost rule. T1, T4, T5, T6 and T12 are declined under Francis's Dec 17 snappiness rule. Still proposed: T2, T3, T8. T7 is declined as a latency-bearing cache; it stays open only as a pure energy filter off the critical read path.

## Highlight: Precision Power, fine-grain micro-steps (decided on 04A and 06E, Dec 16–17; highlight for Lunar, Dec 17)

Francis's card: "Add micro-voltage and micro-current steps to 06E's per-island regulators?", answered "Add to 06E and 04A". The 04A version is in `docs/v2/intel/nodes/04A/ELECTRICAL.md` (fine-grain steps section) and the 06E version is §7e of `docs/v2/intel/nodes/06E/ELECTRICAL.md`. Both are decided and nothing here changes them. Francis confirmed the 1 MHz clock steps on Dec 17.

**What the node gives** (decided, both nodes):
- Voltage steps of about 1–2 mV on the per-island on-package regulators.
- Current budgets of about 10 mA per island, allotted by HWTD.
- Clock steps of about 1 MHz from a fractional-N digital PLL, with glitch-free switching that takes zero stall cycles.

**V1 check.** V1 Lunar gives per-cluster granular DVFS and multi-Vt ABB, but no step size for voltage, current or clock. The micro-steps add the missing grain and do not repeat anything in V1.

**Roster entry (approved by Francis, Dec 17).** "Precision Power. Lunar Eclipse adjusts its voltage in 1–2 mV steps, its clock in 1 MHz steps, and its current in 10 mA slices. Every core runs on exactly the power its task needs, so it stays as fast as before and wastes less energy."

**Why it fits Lunar.** The zero-stall clock steps mean a speed change costs no stall cycles, and the voltage and current steps set the power a task gets, which is how Lunar keeps its snappiness at low energy. HWTD gets a near-continuous dial for power and performance, which fits the way Lunar is scheduled as the first-assignment tier.

**Gain.** Not sized on the Lunar side. The 04A notes say the saving shows up as turbo under power limits, and the 06E notes list the step sizes as computed inputs, not gains. Any gain figure for Lunar needs the coordinator's physics pass.

**Cost.** Regulator control logic and the PLL's fractional divider. Nothing is added to the compute path. Not sized in area or power.

**Open (carried from the node notes, not measured):**
- Regulator resolution at 1–2 mV steps at 10 A/mm² is not checked against the C2VR paper.
- Island ripple of 2 mV peak is a budget, not yet measured. Ripple larger than the step would hide it.
- Settling time at 1–2 mV steps, and retune settling for 1 MHz fractional-N steps, are not measured.
- The 10 mA budget's accuracy under the ageing monitors is not measured.

**Solar Eclipse.** Francis's note "and solar eclipse ig" (Dec 17) suggests the same grain for Solar. That belongs in the Solar notes, not here, and is not written here.


## Card round, Dec 17: status after "Yes, approve all"

Standing rule (Francis via Lumen, Dec 18 04:06 PH): nothing decided without him gets locked or Kept. Items he approved on cards keep their status. Coordinator rulings are pending his review.

Francis chose "Yes, approve all" on the card "Mark every listed core technology as approved in the notes?" (Dec 17, 18:54 UTC). Moved to Kept: P2, P5, P7, P8, P10, P11, P12, P13, X2, X8, T3, T8.

Declined under the snappiness rule (coordinator ruling, Dec 17; pending Francis's review): P1 (cluster wake latency) and X7 (clock-domain crossings).

Kept on the coordinator's ruling, Dec 17 (pending Francis's review): P4 (an L1-BTB miss into a larger L2 BTB still beats a full BTB miss), P3 (ROB size adds no per-task latency if wakeup is banked), P9 (the L2 TLB cuts page-walk latency), T2 (store-set removes false waits), X3 (width tag computed at writeback, off the operand path), X4 (silent-store check uses spare store-port reads), X5 (reuse lookup runs in parallel with issue), X6 (fusion cuts µops).

X1 (persistent µop store in the Kache IGZO tier) is DECLINED on Francis's card of Dec 17 ("Skip it"): hot code decodes again after switches.

Declined and parked items stay as they are: T1, T4, T5, T6, T7, T9, T10, T12 declined; T11 parked.

## Signature technology: Blink (REJECTED for now, Francis, Dec 18: "imma reject ALL of your proposals for now")

Francis favours Blink as Lunar Eclipse's signature invention. It is PROPOSED, not locked or Kept, until he approves it. The coordinator is still polishing it, so the constraints below are working values, and a visual report goes to Francis when the core is fully polished. Nothing here changes a decided node item.

**What it does.** The core's logic fully powers off between keystrokes and frames, and wakes in nanoseconds. Its state is kept in the 06E ferroelectric non-volatile flops.

**Node basis (decided, verified on v2-docs).**
- Retention flip-flops, ferroelectric on the same HZO stack as Inversa, keep sequential state through sleep with zero standby power (`docs/v2/intel/nodes/06E/TECH-STACK.md`, "Retention flip-flops").
- Cold-state registers keep register-array state across sleep in a ferroelectric polarization state (same file, "Cold-state registers").
- RELIABILITY.md is explicit that these flops keep state through sleep, not through a radiation strike during activity, and that a flop not in sleep still needs normal logic protection. Blink does not change that: an upset during an active burst is not covered.

**Working constraints (coordinator estimates, not measured or in the node docs).**
- L1 and L2 are NOT powered off. They stay in low-voltage retention so caches stay warm across a Blink.
- HWTD triggers Blink only when predicted idle exceeds the break-even point, about 1 µs (estimate).
- Restore is parallel across all non-volatile flops, about 10–50 ns (estimate), and is hidden behind the wake signal.

**Snappiness (coordinator ruling, Dec 17; pending Francis's review).** The restore runs in parallel with the island rail ramp, so total wake from Blink is at most about 50 ns (estimate). Today's shallowest C-state exit is about 1 µs or more. HWTD also pre-wakes the core on known timer events, and it blinks only when predicted idle exceeds about 1 µs. The snappiness rule covers active work. Blink makes idle wake faster than any existing sleep state, so it adds no latency against the baseline. Blink (nanoseconds) and deep sleep (microseconds, from the retention flops in TECH-STACK.md) are separate mechanisms and must be stated apart on any page.

**Open.** Restore time and break-even are estimates. Area of the added flops and the power of the sequencing logic are not sized. The 1 µs break-even depends on the flop write cost, which the node docs do not give.

## V1 technologies carried into V2 (from V1-AUDIT.md, Dec 18)

Francis's rule (Dec 18): every V1 technology stays in the V2 docs unless V2 explicitly supersedes it, and the replacement is named. The full verbatim record and the coverage table are in `V1-AUDIT.md` in this folder. This section carries the V1 items the notes above did not yet state. Only Francis's own decisions supersede V1. On Dec 18 he rejected every other V2 proposal for now, so the P, X and T items, the coordinator rulings and Blink do not replace anything here.

**Carried as V1 wrote them:**
- Node traits: "efficiency-biased Vt (threshold voltage), ultra-low standby leakage under 0.3 nA/µm".
- Clocks and power: "Base clock 1.6 GHz"; "Max turbo 4.8 GHz"; "Idle power (gate off) <0.2W"; "UHE OPERATING ZONE (1.2–5W)"; "−55% Min Operating Power vs Panther Lake LP-E"; "ST performance +52%" vs PTL LP-E; P-core parity named against "Cougar Cove on Panther Lake".
- Front end: "efficiency-tuned TAGE" branch predictor (the kept ahead branch prediction builds on it); "µOP CACHE / LOOP STREAM DETECTOR · hot loops bypass decode → power savings during sustained workloads".
- Back end: "REORDER BUFFER · OOO · efficiency-sized"; "SCHEDULER · µOP dispatch queue"; "INT EXECUTION PORTS · ALU · AGU · branch"; "LOAD / STORE PORTS · L2 3MB → bLLC 4GB"; "RETIRE / WRITEBACK · architectural state commit · per-cluster DVFS feedback".
- ISA and features: "AVX2", "VNNI", "SSE4.2", "CET", "06E-DVFS". AMX stays absent ("AMX matrix tiles are dedicated to the DP core's compute-intensive workloads."). SMT stays absent.
- Caches: L0 "48 KB" as an "Instruction buffer — efficiency-optimized for LP Island workloads"; L4 miss path "↓ miss → ZAM / DDR6"; "FOveros 2.0's photonic latency is roughly 70% lower than DDR6 DRAM round-trip latency"; thread migration with "no cache coherency penalty at the bLLC level".
- V8 HyperBOOST: "Not supported — the thermal burst architecture requires the GaNSi substrate of the 04A node, not available on the 06E LP Island."
- LPNPU co-pilot: "Deep integration with the 88 TOPS always-on LPNPU. Wake-on-voice, predictive dispatch, and AI-assisted power state management."
- Role: "handling the workloads that constitute 80–90% of what most users do"; workload cards "Sustained Productivity", "Web Browsing", "Video Conferencing", "Battery-Critical Mobile".
- Scheduling: escalation order LPE → UHE → Compute Tile (Darkmont page); "UHE primary; LPE overflow" (hub, Balanced mode); "UHE + LPE Primary; background tasks" (hub, Efficiency mode); the MESH/BVH Stage 1 "DP → UHE fallback · AFFINITY-selected" (Thread Director, Elementalist).
- Darkmont comparison: "Primary role Efficiency P-core".

**Superseded, with the replacement named (Francis decisions only):**
- "6-wide" decode → 3×3 clustered decode, 9-wide (Kept above). "6-wide register rename" goes with it. The rename width of 8 rides on the kept item and needs Francis's confirmation.
- "AVX-512 is not present on the UHE core" → ISA baseline, APX + AVX10.2 with 512-bit vectors (section above).
- "+54% performance per watt over Intel 14A at node level" → 2.96× perf/W vs 14A (06E node, locked).
- "+68% PPW vs Panther Lake LP-E" → Francis's V2 target: office work at last-gen P-core speed at about 5 W platform. The V2 number is open (ppw-ledger.md).
- "0.6nm-class FinFlex GAA" → 06E with the FinFlex name dropped; the transistor is Inversa (06E node docs).
- "SCHEDULER · µOP dispatch queue" and the execution ports → organised as Umbra and Penumbra lane clusters (Francis, Dec 16). V1's ports stay; the grouping changes.
- Per-cluster DVFS, the resonant clock mesh and the L0 stay. Micro-steps (06E node), Both-Edge Clocking and the L0 0.5 ns target are additions on top, not replacements.

**V1 conflicts to settle (V1 against V1, see V1-AUDIT.md §6b):** UHE max turbo (4.8 GHz on the CPU page vs up to 5.1 GHz on P9 SKUs); Atom Ultra UHE count (2 on the family page vs 4 on P9 SKUs); Atom 500 UHE count (0–2 vs 3 on A9 SKUs); Thread Director's "16 cores".
