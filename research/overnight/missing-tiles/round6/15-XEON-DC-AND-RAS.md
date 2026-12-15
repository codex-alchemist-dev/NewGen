# Round 6: Xeon-only candidates at datacenter scale + RAS pass (all proposed)

Research only, not V2. Model: `round6/xeon_dc_model.py` (output in `.out`). Labels: **G** = source, **A** = my assumption, **V1** = Eventide page. Reference specs: Xeon 6980P from [Intel ark](https://www.intel.com/content/www/us/en/products/sku/240777.html); Diamond Rapids from [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/intel-xeon-7-diamond-rapids-comes-with-up-to-256-p-cores-1-28-gb-of-last-level-cache-next-gen-18a-p-cpu-also-brings-avx-10-2-and-uses-ucie-s-instead-of-emib) and the [Intel Hot Chips keynote](https://cdrdv2-public.intel.com/926846/diamond-rapids-hot-chips-2026-keynote-presentation.pdf); EPYC 9996 Venice from [Tom's Hardware](https://www.tomshardware.com/pc-components/cpus/amds-256-core-epyc-9996-venice-claims-up-to-a-3-4x-jump-over-intel-xeon-competition-20-percent-over-nvidia-vera-zen-6-comes-with-up-to-1024mb-of-l3-16-channel-memory-and-5ghz-clock-speeds), whose performance claims are AMD's own.

**Framing, up front:** V1 Xeon 500 is a **workstation laptop** part (55 W base, 176 W turbo, 2 kW docked, 1S-8S per its SKU page). It is not a 500-600 W server socket, so "datacenter scale" here means X9 deployed in numbers. Its real edge is memory bandwidth per watt.

## Socket context

| Part | Cores | Power | Last-level cache | Memory BW | BW per W |
|---|---|---|---|---|---|
| Xeon 6980P (2024) | 128 | 500 W | 504 MB | 845 GB/s (12 ch MRDIMM-8800) | 1.7 GB/s/W |
| Diamond Rapids (2027) | 256 | not public | 1.28 GB | 1,638 GB/s (16 ch MRDIMM-12800) | n/a |
| EPYC 9996 Venice | 256 | 600 W | 1,024 MB | 1,600 GB/s | 2.7 GB/s/W |
| **Eventide X9 @176 W (V1)** | 376 | 176 W | 56 MB L3 + 4 GB Kache | 5,500 GB/s ZAM | **31 GB/s/W** |
| Eventide X9 docked (V2 input) | 376 | 2,000 W | same | 20,000 GB/s | 10 GB/s/W |

## The four Xeon-only candidates

| Cand. | Loop 1 | Loop 2 (datacenter use) | Verdict |
|---|---|---|---|
| **C3** photonic external I/O | 8 TB/s off package at ~128 W (2 pJ/b). That is 3.9× Diamond Rapids' or Venice's entire 128-lane budget (~2 TB/s raw, ~82 W at 5 pJ/b, A) and 17× X9's V1 UPI (A: ~60 GB/s per link per direction). | An 8S X9 over C3 reaches every peer's ZAM at ~1 TB/s per pair, which is ~5× a Venice socket's own DRAM bandwidth. Cost: 128 W per docked X9. | **Holds for memory-bound scale-out** (LLM serving, graph analytics). Dock-only, per dark-lane push 6. |
| **C8** CGRA | ~8 TOPS INT16 at 15 W (0.55 TOPS/W, A: 4,096 PEs at 1 GHz) vs 6980P AVX-512 peak ~16 TFLOPS FP32 at 500 W (0.03 TFLOPS/W). The datatypes differ, so this is indicative only. | Targets kernels HNPU/XMX5 can't map (regex, parsing, compression variants, sparse/graph). Published CGRA work reports ~10-100× energy gain over CPU cores (A). 1-4 tiles would do 60-240 W of CPU work in 15-60 W. | **Holds only with a compiler story** (oneAPI/SYCL). Weakest product case of the four. |
| **A1** accelerator home tile | X9 with 2 complexes: 1.14 complexes per 100 W vs 0.8 on the 6980P (4 of each engine). Per core it has fewer (0.34 per 64 cores vs 1-2). | DSA at ~200 GB/s per complex: two complexes move ~7 % of ZAM bandwidth, enough for page migration and zeroing. QAT/IAA free whole cores per compression stream. | **Holds.** Size by ZAM bandwidth, not core count: 2 complexes on X9, 1 on X7. Matches Diamond Rapids' "2 complexes per Fabric Hub" pattern. |
| **C4** CXL home agent | CXL 3.2 x16 on PCIe 6.0 ≈ 128 GB/s per direction; CXL 4.0 x16 ≈ 256 GB/s (2-5 % of ZAM bandwidth). | Adds capacity, not bandwidth: a fourth "frozen" tier under Kache / ZAM / DDR6, at ~+100-200 ns (A). Diamond Rapids ships CXL 3.0 on all 128 lanes, so X9 without CXL trails the 2027 server baseline on memory expansion. | **Holds, and is the cheapest** (1.34 mm²). Closes a visible spec-sheet gap. |

Ranking for a datacenter deployment (proposed): **C4 > A1 > C3 > C8.**

## RAS pass against V1

What V1 already says: inline ECC on ZAM and DDR6 in every family; Xeon only adds **Run Sure: "machine-check recovery, memory mirroring, and rank-sparing"**, plus TDX/SGX. V1 has no mention of poison, scrub, SDDC/chipkill, lockstep, fabric CRC/retry, lane sparing or Kache ECC (grep of all 137 pages).

| RAS feature | V1 | Verdict | Proposed (cost) |
|---|---|---|---|
| Machine-check architecture + recovery | Run Sure on Xeon | **Covered (Xeon).** Partial elsewhere. | **R1.** Extend MCA *recovery* (not just reporting) to Core Ultra. 2 TB ZAM-class memory makes uncorrectable errors a laptop concern too. ~0 area (firmware + MCA banks). |
| Data poisoning + containment | not stated | **Gap** | **R2.** Poison bit carried in the FOveros 2.0 flit and in Kache lines, so a corrupt line kills only the consuming process, not the system. Needs 1 bit per flit/line. Pairs with B1 tags (both live in the ECC/metadata budget). |
| Patrol + demand scrub | not stated | **Gap** | **R3.** Patrol scrub of ZAM/DDR6. A full pass over 2 TB every 24 h is only ~23 MB/s, ~0.2 mW at 1.2 pJ/bit (trivial). HWTD runs it on the LPE island. |
| Symbol ECC (SDDC / chipkill-class) | "inline ECC" | **Partial** | **R4.** Specify a symbol code that survives a whole-chip or TSV fault, in the style of AmpereOne SymbolECC-64-14+2 (99.98 % unbounded-fault correction even with tags in the ECC bits, G). Plus ZAM post-package repair (PPR) and spare TSV lanes per stack (HBM-class practice, A). |
| Mirroring / sparing | Run Sure on Xeon | **Covered** | For ZAM, "rank sparing" maps naturally to a spare die per stack. Francis's call whether ZAM stacks carry one (capacity cost 1/N). |
| Lockstep (DCLS) | not stated (the only hit is Sonoral audio) | **Gap, narrow** | **R5.** Run the HWTD root director in lockstep with a spare director core. The HWTD is the single scheduling authority for the whole chip, and Francis's card already gives it spare director cores for redundancy. Cost: one director core (~0.85 mm² of the 6.8 mm² TD tile on X9, A). No lockstep for general compute (laptops, not automotive). |
| Fabric RAS (CRC, retry, lane sparing) | not stated | **Gap** | **R6.** CRC + link-level retry on FOveros 2.0, plus **wavelength / lane sparing**: dark lanes (push 6) double as spares, and ELSFP-style external lasers make the laser, photonics' main wear-out part, serviceable. |
| Kache SRAM + IGZO tier ECC | not stated | **Gap** | **R7.** SECDED on the SRAM tier and a stronger code on the IGZO tiers, which are multi-level with seconds-scale retention at 90 °C (round 2 loops). Refresh margins are set by the C1 refresh governor. |
| Silent data corruption (in-field scan) | not stated | **Already proposed** | A3 lifecycle monitor (Intel In-Field Scan lineage). |
| PCIe AER / DPC | PCIe 6.0 listed, AER/DPC not stated | **Minor** | Note only: implement AER + DPC on the I/O tile's PCIe 6.0 / CXL ports. |
