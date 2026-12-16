# Round 62: do B1's tags fit inside Kache's own ECC?

This is research only, and every route here is proposed for Francis to decide. The script is `kache_tags.py` and its output is in `.out`. It follows round 61's open point that Kache must hold B1's 16 tag bits per 64 B line.

**Assumption (A):** V1 gives no Kache ECC layout, so I assume the usual LLC layout: SECDED per 64-bit word, which is 64 check bits per line (12.5 %).

## Routes
| Route | Area | Latency | Power | Protection | Verdict |
|---|---|---|---|---|---|
| A. Widen ECC by 16 bits | +2.8 % array | 0 | +2.8 % array energy | Unchanged | Simple fallback |
| B. Repack as a line-wide code | 0 | +1 cycle (A) | ~0 | DEC-TED (21 bits) fixes any 2 errors per line, leaving 27 bits spare. TEC-QED (31 bits) fixes any 3, leaving 17 spare. Per-word SECDED fixes up to 8 errors, but only when each is in a different word. | **Proposed**, with TEC-QED |
| C. Strip tags at fill, re-attach at eviction | 0 in Kache | ZAM read-modify-write on every dirty eviction | 20-50 % more eviction reads | n/a | **Rejected.** It breaks B1: Kache hits carry no tag, so they can't be checked without a separate tag store, and that is route A in another place. |

**K6 compression:** a compressed line always has room for the 2 B tag, with 19 B spare on hot lines (1.5×) and 39 B on cold ones (2.8×). Compressed lines can therefore carry their tag in the data slot and keep full ECC. Incompressible lines still need route A or B. That includes FP4 KV, which K6 must never touch.

**Page-level untagged mode (A):** GPU, NPU and KV pages carry tag 0, meaning match-all. Only CPU-tagged pages need the bits. This matches how ChkTag-style tagging is opt-in per mapping.

## Trade-off to raise up front
Kache's IGZO gain-cell tiers lose charge over seconds, so their errors come from retention. If those errors cluster within one line, a line-wide TEC-QED code (3 errors) may be weaker than 8 independent SECDED words. Route B on the IGZO tiers needs a retention-error model before it is final. The safe split:
- B on the SRAM hot tier.
- A (+2.8 %) on the IGZO tiers until that model exists.

## Net
B1 fits Kache at zero area on the SRAM tier, and at most +2.8 % on the IGZO tiers. This closes round 61's "3.1 %" point; the figure is lower because the 16 bits ride on a 576-bit line, not a 512-bit one. It is added to Q17 as a sub-point.


**Update (round 63):** the retention model shows TEC-QED is also safe on the IGZO tiers, and stronger than per-word SECDED there, given 8-way interleave and row sparing. The +2.8 % IGZO fallback is dropped. See `round63/`.
