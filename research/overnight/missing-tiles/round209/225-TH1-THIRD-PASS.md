# Round 209: TH1=T4 third pass (virtual hotspot sensors, + per-tier sensors if stacked)

Rank 5 (merged into tile-tech T4, which owns the item; status M). Research only, proposed; Francis decides. No second pass was run on TH1 because it is merged; this note checks the one number the missing-tiles side contributed.

## The assumption that could move
r12/r32: the gap between the hottest point and the nearest real sensor is ~3-6 K, and recovering that guard band is worth ~8-16 W on a 119 W CPU block (A). If real hotspot gaps are much smaller, TH1's value drops.

## New evidence
- Igor's Lab (2026, Blackwell hotspot / IBHE register findings): on an RTX 5070 Ti, NVIDIA's MODS tool read a 107 °C hotspot while Windows showed ~67-68 °C; ~100 °C after re-pasting. GB202/GB206 have an internal BJT sensor array (six entries) whose hotspot value is hidden from the public interface. Third-party tools can only estimate it from temperature, power and fan data ("a model value").
- This is a consumer GPU (edge vs hotspot, not the between-sensor gap on a dense CPU), so the 40 K figure is not directly comparable (A). But it shows that real dies run tens of kelvin above the reported sensor, and that hotspot estimation is already done in the field from power + temperature, the same inputs TH1 uses.

## Verdict
- The 3-6 K between-sensor assumption is conservative, not optimistic; TH1's guard-band value is safe. Also a product lesson: expose the virtual hotspot value to the OS (the Blackwell case shows users distrust hidden ones).
- No re-rank (merged item; tile-tech T4 owns confidence). Rank 5 holds; top 10 unchanged.
