# Round 42: CPU-core hotspot density at V1 turbos (proposed, research only; not V2)

V1 read first (CPU/SolarEclipse etc.): Solar Eclipse "Max turbo (any 1 core) 6.00 GHz", "V8 HyperBOOST clock 10.00 GHz", "Burst window 8–40 ms", firing order 8-5-7-2 "(offset thermal spread)". Sunset Cove 5.2, Lunar Eclipse 4.8, Venusmont 3.6, Darkmont 3.0 GHz. Project memory notes a V2 Solar Eclipse max turbo of 6.5 GHz (Francis). V2 decode widths are decided and not touched.

## Result (C100, sims/round42_cpu.*); per-core power and V/f are assumptions
- Solar Eclipse core on 04A: ~0.84 mm² (fp.py shrink of a 4.4 mm² N3B-class core + 25%).
- Per-core power (Lion-Cove-class 30 W at 5.7 GHz on N3B, scaled by 04A energy 0.08/0.33 and f·V²):
  | Clock | Power | Density | Spreading rise, bare Si | With a diamond spreading layer |
  |---|---|---|---|---|
  | 6.0 GHz | 8.4 W | 9.9 W/mm² | ~43 K | ~3.4 K |
  | 6.5 GHz | 9.9 W | 11.7 W/mm² | ~51 K | ~4.0 K |
  | 10 GHz (V8 burst) | 20.7 W | 24.6 W/mm² | ~106 K | ~8.5 K |
  (Semi-infinite spreading; a real thin die on a vapour chamber is lower, but the ratio holds.)
- **The limit at 04A density is heat spreading out of a sub-1 mm² core, not total power.** 04A shrinks the core ~7.7x more than its energy, so W/mm² roughly triples vs today.
- V1's V8 design already answers the time side: a core-sized hotspot in silicon has a thermal time constant of ~12 ms, and V1's 8–40 ms burst windows with an "offset thermal spread" firing order rotate heat at that scale. Short windows (~8-12 ms) see ~50-60% of the steady rise; 40 ms sees ~96%. So the 10 GHz burst at long windows also needs the spreading fix.

## Item (proposed; what must come true)
**R42-1 · Diamond carrier under backside power.** 04A already has backside power (decided), so the transistor layer's front side bonds to a carrier wafer. Make that carrier polycrystalline CVD diamond (k ~1,500-2,000 W/m·K) instead of silicon, within ~10 µm of the devices. Spreading rise at 6.5 GHz drops from ~51 K to ~4 K, which makes V1's 6.0 GHz (and the V2 6.5) and the V8 10 GHz burst windows hold at the upper end. Must come true: wafer-scale diamond bonding with a thin, low-boundary-resistance interlayer (precedent: GaN-on-diamond RF parts; diamond wafer bonding research for 3D chip cooling); matched CTE handling across the bond. Applies to every busy 04A tile (CPU, E1080) and fits the decided 04A inter-tier heat pipes (#3) as the lateral spreader they feed.
