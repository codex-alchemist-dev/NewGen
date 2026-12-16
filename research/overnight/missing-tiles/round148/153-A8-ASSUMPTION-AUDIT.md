# Round 148: assumption audit of A8 (high-speed Ethernet / RDMA NIC)

> **Update (round 204):** Second pass: V1 Ethernet = 2.5GbE on Tile/IO + hub only. Intel E830 (200 GbE, RDMA iWARP/RoCEv2, 1588 PTP + PTM) is the real IP base for Xeon. Rank 59 unchanged (round204/219).

Research only. Proposed; Francis decides. Not V2.

## What A8 is (r1)
On-package high-speed Ethernet (10 GbE up to 100-800 GbE or optical) with RDMA, NVMe-oF and IEEE 1588 hardware timestamps. It is for dock-class SKUs, on 14A-E, at 10-20 mm2. r1 had already narrowed it, because V1 X-SKUs list UPI 1S-8S, so socket clustering exists.

## V1 check (grep of Intel/Eventide/**, style and script stripped)
- The hub page and Tile/IO list "Intel 2.5GbE Ethernet", "2.5 Gbps x1 lane (PCIe Gen 3)", "802.3bz" and "2.5GbE on-package" on the 14A-E I/O tile.
- V1 has no 5/10/25 GbE, RDMA or RoCE (0 hits for 10GbE, 25GbE, RDMA and RoCE).
- I/O tile: TB6 160 Gbps symmetric (240 Boost), USB4 Gen 5 80 Gbps.

## Real-world precedent (web-checked)
- Intel E610 (shown at HPE Discover 2025; ServeTheHome, 5 Jul 2025): the dual 10GBASE-T card is rated **5.1 W at full dual 10GBASE-T** (~2.5 W per port), and the quad 2.5GbE card 7.2 W typical. (G)
- So a 10GBASE-T port costs ~2.5 W. That is 1.4 % of the X9's 176 W undocked envelope, and it stays on whenever the link is up.
- Real laptops reach 10 GbE through a Thunderbolt dock or adapter, which holds the PHY outside the laptop (industry practice, A).

## What changes
- **Laptops:** the fast-network need is met by the dock, not the package.
  - V1's TB6 (160 Gbps) already has room for a dock-side 25-100 GbE NIC.
  - r147's C3 fibre dock link (~6.4 Tbps, proposed) has room for anything.
  - The PHY's ~2.5 W/port and its magnetics then sit in the dock.
  - A8 adds nothing on-package for laptops beyond V1's 2.5GbE.
- **Xeon 500:** A8 still stands as a real gap. Gaudi-class on-die RoCE (r1) is the precedent for X9/X7 servers that cluster beyond UPI's 8 sockets. The NIC goes in the I/O zone; its node follows Francis's rule (PHY on 14A-E, packet engines on 06E).
- **IEEE 1588 timestamps:** small, and they can use the kept FOveros 2.0 global timestamp domain (DBG1, E).
- **Re-rank:** reach 2 -> 1 (Xeon only). Value 0.10 -> 0.05, rank 59. The reason comment is on the rank_all.py line.

## Trade-offs, stated up front
1. Keeping 10 GbE in the dock means no fast wired network when undocked. V1's 2.5GbE and Killer S1 Wi-Fi cover that case.
2. A Xeon NIC competes with C3 for the same external-I/O role. If C3 ships on Xeon, Ethernet over the optical engine may replace a separate copper NIC (r1 overlap note).

## Open question for Francis
None needed for laptops (covered by TB6 and the dock). For Xeon, fold it into the C3 question: optical scale-out vs. an on-die RoCE NIC.
