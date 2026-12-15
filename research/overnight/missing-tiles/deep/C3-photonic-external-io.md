# Deep dive C3: photonic external I/O (numbers in c3_a2_numbers.out)

## The edge cliff
- Inside: FOveros 2.0, 448 Tbps aggregate (V1).
- Outside on Xeon 500: UPI 24 GT/s, up to 4 links (V1 X-SKUs). Assuming x24 links (my assumption; V1 gives no width): ~576 Gb/s per link per direction, ~2.3 Tbps for 4 links. Inside is ~194× outside.
- Outside on everything else: TB6 160 Gbps ×4 ports.

## What L200-class optics buy
| Config | Bandwidth | vs UPI est. | Link power at 1 / 2 / 5 pJ/bit |
|---|---|---|---|
| 1× 34 Tbps (L200) | 34 Tbps | 15× | 34 / 68 / 170 W |
| 1× 64 Tbps (L200X) | 64 Tbps | 28× | 64 / 128 / 320 W |
| 2× 64 Tbps | 128 Tbps | 56× | 128 / 256 / 640 W |

## The finding to raise up front
External light at full rate is a **big power consumer**: at today's co-packaged-optics range (a few pJ/bit end to end, industry claims), a 64 Tbps link costs 128-320 W. That fits only the 2,000 W Unleashed dock mode. On adapter (15-175 W) the link must run a small fraction of lanes, and on battery it must be dark. This matches V1's AFFINITY language that dark fibre "leaks nothing", so lane-count power-gating per profile is the natural design: e.g. Performance = 1-2 Tbps (UPI-class), Unleashed = full.

## Uses, in order of payoff
1. **Two docked X9s as one machine:** HWTD of one package schedules onto the other's cores and GPU tiles (the "scalability through cores" principle across packages). V1 UPI already makes them coherent; light makes it fast.
2. **Dock memory:** CXL.mem over light adds TB-class memory below DDR6 in V1's tier list (C4).
3. **Displays over fibre:** iDP 1.0 is "16K@1200Hz over PCIe 6.0 ×16×3" in V1; a fibre version reaches XCD-LED displays across a room (bonus, S).

## What would have to come true
- ≤2 pJ/bit end-to-end at the package edge for the 64 Tbps link to stay ≤128 W (S-leaning; vendors target ~1 pJ/bit).
- A dock connector for fibre arrays that tolerates thousands of mate cycles (expanded-beam connectors exist in aerospace; consumer-grade is unproven, S).
- Lightmatter L200 is UCIe-attached; Eventide tiles talk FOveros 2.0 photonics natively, so the chiplet could skip the electrical UCIe hop and couple waveguide-to-fibre directly (S, the natural NewGen push).
