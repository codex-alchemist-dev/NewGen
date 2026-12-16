**HERO (Francis, Dec 16 2026, final): "The world's first process node below half a nanometre."**

Supporting details sit below the hero, not in it: 85x logic density, the 0.25 V floor with the Vmin ladder, and V1's "most advanced transistor node Intel has ever mass-produced."

# 04A V2: headline decision (Dec 15 2026)

Francis chose **option C**: keep the X9 model's 04A numbers (85x logic, 0.08 energy/op) as supporting figures (the Dec 16 hero ruling above supersedes the word "headline" here), and move the SRAM off the 04A node onto a stacked tier (G1 in README.md), so 04A does not need the 12.3x SRAM figure.

Note: Francis first tapped option B, then asked to repost the question, and then chose C. C is the recorded answer.

## Revision (Dec 15, after Francis's stacking point)

Option C is broadened: 04A stacks anything, SRAM and logic tiers. Per tier, the headline numbers stay at 85x logic and 0.08 energy per op, and the SRAM tier keeps 12.3x. Stacking adds conditions that must come true: bond pitch (1 µm or finer for logic-on-logic), backside power through the tiers, and inter-tier cooling. See STACKING.md. Per-tile layer counts are left to the floorplan stacking study and the Elementalist V2 thread.

## What this means for the headline (SUPERSEDED Dec 16: see HERO above)
- Superseded: the 85x and 0.08 figures are supporting details under the hero, not headline numbers.
- Previously:  Logic 85x and energy 0.08 stay as headline numbers, with the conditions in README.md section 3 (two CFET tiers on top of A3 cells, and a 0.25 V floor, set by Francis on Dec 16).
- SRAM 12.3x is no longer a 04A claim. Kache Kore and GRF-L4 SRAM are on a hybrid-bonded stacked tier. Its node is still open.
- Kache Kore tile area: ~414 mm² is the current number. Stacking keeps it off the 04A node, so the reticle issue under option B does not arise. The stacked tier's area, cost and heat still need a model.

## Open items
1. Pick the mature node for the stacked SRAM tier, and model its area, cost and thermal path.
2. Rebuild `fp.py` for the new split: the SRAM tier becomes its own tile, 04A logic tiles shrink to logic-only area.
3. Confirm 85x and 0.08 with the coordinator (both still "est." in README.md).
4. Recheck the GRF-L4 SRAM under each GPU tile, which also moves to the stacked tier.
