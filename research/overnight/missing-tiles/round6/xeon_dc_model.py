"""Round 6: Xeon-only candidates at datacenter scale vs Xeon 6980P, Diamond Rapids, EPYC Venice. G = source, A = assumption, V1 = Eventide page."""
o = []; p = o.append
ref = {  # G: Intel ark 6980P; Tom's Hardware DMR (TDP not stated); Tom's Hardware EPYC 9996
 "Xeon 6980P (2024)":       dict(cores=128, W=500, llc_mb=504,  bw=12*8800*8/1000, io="96x PCIe 5.0, 6x UPI 24 GT/s, CXL 2.0 (A: not on ark page)", acc="4x QAT, 4x DSA, 4x IAA, 4x DLB"),
 "Diamond Rapids (2027)":   dict(cores=256, W=None, llc_mb=1280, bw=16*12800*8/1000, io="128 lanes PCIe 6.0 / CXL 3.0 / UPI 3", acc="2 complexes (QAT+DSA+IAA) per Fabric Hub x2"),
 "EPYC 9996 Venice (2026)": dict(cores=256, W=600, llc_mb=1024, bw=1600, io="128x PCIe 6.0 (1P)", acc="none listed"),
 "Eventide X9-599HKX 176 W (V1)": dict(cores=376, W=176, llc_mb=56, kache_gb=4, bw=5500, io="PCIe 6.0, TB6 x4, UPI 24 GT/s x4", acc="QAT/DSA/IAA/DLB listed (no count)"),
 "Eventide X9 docked 2 kW (V2 input)": dict(cores=376, W=2000, llc_mb=56, kache_gb=4, bw=20000, io="same + C3/C4 if adopted", acc="A1: 2 complexes"),
}
p("## Socket context (not a candidate, but it frames everything below)")
p("| Part | Cores | Power | LLC | Memory BW (GB/s) | BW per W | I/O | Accelerators |\n|---|---|---|---|---|---|---|---|")
for k, r in ref.items():
    llc = f"{r['llc_mb']} MB" + (f" + {r['kache_gb']} GB Kache" if r.get('kache_gb') else "")
    bpw = f"{r['bw']/r['W']:.1f}" if r["W"] else "n/a (TDP not public)"
    p(f"| {k} | {r['cores']} | {r['W'] or '?'} W | {llc} | {r['bw']:,.0f} | {bpw} | {r['io']} | {r['acc']} |")
p("Framing (trade-off up front): V1 Xeon 500 is a WORKSTATION LAPTOP part (55 W base, 176 W turbo, 2 kW docked), not a 500-600 W server socket. Its edge is memory bandwidth per watt (ZAM on package); a rack of laptops is not a datacenter. The loops below ask: if X9 were deployed at scale (V1 already lists 1S-8S), what do the 4 Xeon-only candidates buy?\n")

p("## C3 photonic external I/O (64 Tbps, 128 W at 2 pJ/b)")
c3 = 64e12 / 8 / 1e9                       # GB/s total
upi_link = 24e9 * 20 / 8 / 1e9             # A: UPI 24 GT/s x20 lanes ~ 60 GB/s per direction per link
pcie6_x16 = 64e9 * 16 / 8 / 1e9            # 128 GB/s per direction, raw
dmr_io = 128 * 64e9 / 8 / 1e9 * 2          # 128 lanes x 64 GT/s, both directions, raw
venice_io = dmr_io
x9_upi = 4 * upi_link * 2
for name, gbs, pj in (("X9 V1 UPI x4", x9_upi, 5), ("Diamond Rapids all 128 lanes", dmr_io, 5), ("Venice 128x PCIe 6.0", venice_io, 5), ("C3 photonic", c3, 2)):
    p(f"- {name}: {gbs:,.0f} GB/s total off-package, ~{gbs*8e9*pj*1e-12:.0f} W at {pj} pJ/b (A for SerDes)")
p(f"L1: C3 gives {c3/dmr_io:.1f}x Diamond Rapids' whole lane budget and {c3/x9_upi:.0f}x X9's V1 UPI, at ~{2/5:.0%} of the energy per bit.")
p("L2 (datacenter use): 8S X9 over C3 = 8 x 5.5 TB/s ZAM reachable at ~1 TB/s per socket pair: remote-ZAM access is ~5x a Venice socket's own DRAM bandwidth. Cost: 128 W per docked X9 that a server would spend on cores. Verdict: holds only for memory-bound scale-out (LLM serving, graph analytics).")

p("\n## C8 CGRA tile (27.5 mm2 06E, 15 W)")
pes, ghz, ops = 4096, 1.0, 2               # A: PE count at 06E density, 1 GHz, MAC = 2 ops
cgra_tops = pes * ghz * ops / 1000
cpu_tf = 128 * 2 * 16 * 2 * 2.0 / 1000     # 6980P peak FP32: 128 cores x 2 FMA x 16 lanes x 2 ops x 2.0 GHz (A: AVX-512 all-core)
p(f"L1: CGRA ~{cgra_tops:.1f} TOPS (INT16) at 15 W = {cgra_tops/15:.2f} TOPS/W; 6980P AVX-512 peak ~{cpu_tf:.1f} TFLOPS FP32 at 500 W = {cpu_tf/500:.3f} TFLOPS/W (different datatypes: indicative only)")
p("L2: the CGRA's case is streaming kernels the HNPU/XMX5 can't map (regex, parsing, compression variants, sparse/graph): published CGRA work reports ~10-100x energy over CPU cores on such kernels (A, literature range). At 1-4 tiles per X9 that is 60-240 W of CPU work done in 15-60 W. Verdict: holds, but needs a compiler story (oneAPI/SYCL) to matter.")

p("\n## A1 accelerator home tile (2 complexes on X9, ~10 W each docked)")
for name, n, W in (("6980P", 4, 500), ("Diamond Rapids", 4, None), ("X9 + A1 @176 W", 2, 176)):
    p(f"- {name}: {n} complexes" + (f" -> {n/W*100:.2f} per 100 W" if W else " (TDP not public)") + "; per 64 cores: " + f"{n/({'6980P':128,'Diamond Rapids':256,'X9 + A1 @176 W':376}[name]/64):.2f}")
p("L1: X9 with A1 has more accelerator complexes per watt than the 6980P, fewer per core (376 cores).")
p("L2: DSA copy ~200 GB/s per complex (round-2 sizing) vs ZAM 5.5 TB/s: two complexes move ~7 % of ZAM bandwidth, enough for page migration/zeroing; QAT/IAA offload frees cores (Intel reports compression offload freeing whole cores per stream, G-ish). Verdict: holds; size by ZAM bandwidth, not core count -> 2 complexes on X9, 1 on X7.")

p("\n## C4 CXL home agent")
for name, gt, lanes in (("CXL 3.2 on PCIe 6.0 x16", 64, 16), ("CXL 4.0 x16 (Xeon, PCIe 7-class PHY)", 128, 16)):
    g = gt * lanes / 8
    p(f"- {name}: ~{g:.0f} GB/s per direction raw; = {g/5500:.1%} of X9's ZAM bandwidth")
p("L1: CXL adds capacity, not bandwidth: X9 ZAM 2 TB + DDR6 1 TB -> + CXL pool (tens of TB). DMR ships CXL 3.0 on all 128 lanes, so an X9 without CXL lags the 2027 server baseline on memory expansion.")
p("L2: latency: CXL memory ~+100-200 ns over local DRAM (A, widely reported) -> only cold data; V1's tiering (Kache hot / ZAM warm / DDR6 cold) gains a 4th 'frozen' tier. Verdict: holds; cheapest of the 4 (1.34 mm2) and closes a visible spec-sheet gap vs Diamond Rapids.")
s = "\n".join(o); print(s); open("xeon_dc_model.out", "w").write(s + "\n")
