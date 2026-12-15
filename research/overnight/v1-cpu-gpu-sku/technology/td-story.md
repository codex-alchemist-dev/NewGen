# The V1 Thread Director + AFFINITY™ story: pitches and their backing

This is the companion to `cpu/09` and `gpu/08`, in the same format. It is research only, not V2, and makes no rulings. Quotes are verbatim from the TD page (`verbatim/Tech_ThreadDirector.txt`; line refs in `technology/thread-director-affinity.md`).

Headline: "Intelligence That / Never Waits." Lede: "The Hardware Thread Director is not a software scheduler. It is dedicated silicon … at sub-100ns latency. And through AFFINITY™, that same engine gives one physical chip many identities: the exact same silicon that sips 0.5W on a park bench becomes a 2,000W monster in its dock — without ever feeling like a different machine." Ranking line: "Eventide is the most segmented x86 design in history — five core classes across two process nodes."

| Pitch | Numbers | Status |
|---|---|---|
| <100 ns decisions; "1,000–10,000× faster than any scheduler tick" | A 1 ms tick ÷ 1 µs–100 ns = 1,000–10,000×. | **Backed** |
| "500× faster than OS scheduler context switches" | 50 µs ÷ 100 ns = 500×. | **Backed** |
| "4,000× AFFINITY Power Envelope" | 2,000 W ÷ 0.5 W = 4,000×. The generator's X9-599HKX has Unleashed 2,000 W and a floor of 0.5 W. | **Backed** (an X9 statement) |
| "5 Core Classes Managed" | UHP, DP, SPE, UHE, LPE, plus "A Sixth Class. MESH/BVH." | **Backed** |
| "372 CPU Cores Orchestrated" | The class sum and generator give 376 (TD-1). | **Extend**: 376 is the bigger, true number. |
| "Most segmented x86 design in history" | Five CPU classes on two nodes. Real Intel's maximum is three (P / E / LP-E on PTL). | **Backed** |
| "+48% Average PPW", "97% Performance Retention", "34% Throttling Reduction" | Stated as measured-impact claims; they have no derivation on the page. | **Extend**: each could get a one-line basis (workload, baseline), as the Elementalist page does for its multipliers. |
| "A Day In The Life · Core™ Xeon® 9 599HKX" (6 W → 1,850 W) | Every step sits inside the 0.5–2,000 W envelope. Its 120 W "Performance" step fits the TD page's 55–175 W band but not the overview's 55–95 W (TD-7). | **Backed with a reading**: the TD page's bands. |
| V8 sequencing "in the Ford Mustang V8 offset firing order" | The overview prints 1-4-6-3-8-5-7-2; the real Coyote order is 1-5-4-8-6-3-7-2 (R14). | **Extend**: using the real order makes the Ford collab literal. |
| LPNPU co-pilot (88 TOPS, <1.4 W) | Present on every line except Core i500 (TD-5, MD-1). | **Backed with a reading**: lines with an LP Island. |
| XeAPO "not a separate system, not new hardware" | Builds on real Intel APO (part of Dynamic Tuning Technology) and extends it to GPU dispatch knobs that exist on the Elementalist page. | **Backed**, grounded in a real Intel feature |

## Top Extend openings (TD)

1. "372 cores" → 376, the generator's own count.
2. Give the three measured-impact numbers (+48% PPW, 97% retention, −34% throttling) a one-line basis each.
3. Use the real Coyote firing order for the Ford V8 sequencing.
