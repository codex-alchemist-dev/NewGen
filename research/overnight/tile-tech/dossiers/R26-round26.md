# Round 26: Xeon check of the HWTD items (376 cores, 1S-8S)

Status: check plus one PROPOSED item. Script sims/round26_ledger376.py (M/D/c, 8 directors × 60 ns, re-run at V1's 376 cores; missing-tiles r76 found that V1 says 376, not 372).

- **376 cores per socket:** at 1M events/s/core with the Ledger absorbing 90%, p99.9 is 69 ns, and at 97% it is 60 ns. At 300k/s/core without the Ledger, p99.9 is 251 ns (util 0.85). **No verdict changes** (C23, C33 hold within 1%).
- **V1 (TD page):** "<100ns Decision Latency" and "Decision Latency <100ns ~10-50μs" (HW Thread Director vs OS scheduler). This is the latency of a scheduling decision.
- **Multi-socket (V1 Xeon: 1S-8S, UPI 24 GT/s × 4):** a UPI round trip is ~100-200 ns (A), so the way a multi-socket Xeon keeps V1's <100 ns decision latency is to make every decision inside its own socket.

## R26-1 · How a multi-socket Xeon keeps V1's <100 ns: socket-local decisions, coarse cross-socket balance — PROPOSED (addition)
- Each socket's director set makes all <100 ns decisions locally, so V1's claim holds per socket.
- The root directors of the sockets exchange load summaries over UPI every ~100 µs-1 ms (A) and migrate threads across sockets only at that granularity, alongside NUMA page placement. Precedent: Linux NUMA balancing and the per-node scheduler domains used in multi-socket servers.
- Traffic: 8 sockets × ~1 KB summaries every 100 µs ≈ 80 MB/s, under 0.1% of one UPI link.
- **Case:** Xeon only. Builds on the decided director cores, with one root per socket.
