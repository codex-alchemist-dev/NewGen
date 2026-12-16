# r321 — Freshness pass, rank 43: A5 (DLB inside the HWTD for every family)

**Status:** extension. V1 lists Intel DLB only on the Xeon 500 X7/X9 SKU pages. V2 keeps "HWTD = scalable director cores (Atom 1, X9 ~8, one root, spares)" (FRANCIS-DECISIONS.md l.5) and Thread Director = 8 director cores, 6.8 mm2 on 06E (floorplan-x9.md l.9, l.319). V2 has no DLB decision, so A5 is not a duplicate. Proposed, Francis decides. No re-score (value 0.70).

## Trade-off first
DLB is a packet/event queue manager (producer-consumer queues, atomic flow ordering) for networking and server work. On a laptop there are few such flows, so its value outside Xeon is mostly feeding work queues to the many core types with low software overhead. Folding it into the director cores adds queue SRAM and credit logic to a 6.8 mm2 always-on 06E tile; that tile's area and always-on power would grow. Keep it as a mode of the director cores, not a separate block.

## What is new (2026)
- Intel still ships and supports DLB on Xeon 6 (drivers, VMware ESXi driver, proof-points page). Xeon 6+ Clearwater Forest (18A, 288 E-cores) launched in 2026; Diamond Rapids was presented at Hot Chips 2026 and is teased for 2027. I did not confirm from the search results whether either keeps DLB, so no claim is made here.
- No sign that any client (laptop) chip has a hardware queue manager. A5 stays a NewGen extension, in line with the "scalability through cores" principle: when there are many kinds of cores, cheap hardware queuing helps the HWTD hand work out.

## Effect on A5
Unchanged. A5 fits under the kept director-core HWTD as an optional queue-manager function; on X7/X9 it keeps V1's DLB name.

Sources: https://www.intel.com/content/www/us/en/developer/articles/technical/proof-points-of-dynamic-load-balancer-dlb.html ; https://www.intel.com/content/www/us/en/download/757792/intel-dynamic-load-balancer-driver-for-vmware-esxi.html ; https://www.techspot.com/news/112618-intel-launches-xeon-6-clearwater-forest-288-e.html ; https://cdrdv2-public.intel.com/926846/diamond-rapids-hot-chips-2026-keynote-presentation.pdf ; origin/v2-docs FRANCIS-DECISIONS.md l.5, packaging/floorplan-x9.md l.9 and l.319.
