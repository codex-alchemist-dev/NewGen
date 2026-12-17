# Druid V2 open questions (to the coordinator)

Each has a recommendation. None is decided.

- **Q1. Which way does "one ISA" run?** Elementalist V2 kept "Xe5 is Xe4E backward compatible, so one binary serves both GPUs". Backward compatibility only lets Xe5 run Xe4E code. For one binary to serve both, either (a) every binary targets the Xe4E baseline and gives up Xe5-only features, or (b) Druid decodes the full Xe5 ISA, running wide features (XeAVX-2048, 32-wide waves, inline XMX) over several clocks on its narrower datapaths. **Recommend (b):** Druid implements the Xe5 ISA functionally at Druid widths. It keeps one compile path, enables D5 and D8, and costs decode area, not throughput. Whether the architecture name stays "Xe4E" after this is Francis's call.
- **Q2. Lineup.** Page: D390 / D380 / D310 (14 / 10 / 6 cores). Generator and SKU pages: D390 / D360 / D330 / D310 (14 / 12 / 10 / 7). Elementalist V2 already uses the four generator names on HK/HX. **Recommend** the generator's four as canon, with D380 retired, since D380 has no host.
- **Q3. Clock.** Page 2.4 GHz vs generator 1.69–1.87 GHz. **Recommend** keeping the page's 2.4 GHz for D390 (it is the page's identity number and the ladder text uses it) and deriving smaller parts from it, pending the coordinator's power check.
- **Q4. Power.** Page 3–22 W (D390) vs SKU pages "max ~3W active". **Recommend** the page's ranges; the SKU rows look like a generator default.
- **Q5. API row.** Page DirectX 13 vs SKU pages "DirectX 12 Ultimate (FL 12_1)". **Recommend** matching Elementalist's API row on every SKU page.
- **Q6. Where Druid lives.** Separate tile (page, floorplan) vs inside the LP Island (SKU pages), and Core i500 has no LP Island. **Recommend** a separate Druid tile on 06E, as the floorplan already models.
- **Q7. Clock steps.** V1's "32-step frequency ladder" vs the approved ~1 MHz node micro steps. **Recommend** the micro steps for Druid, with D3 as the controller.
- **Q8. Druid bursts.** Elementalist has GPU V8 HyperBOOST. **Recommend** no V8 on Druid: 06E is built for moderate clocks, and HWTD hands burst work to Elementalist where both exist. On Druid-only parts, normal turbo to the V1 peak.
- **Q9. False "firsts".** RTU4 "first time in Intel's lineup" and "none at this tier" are false (v1-conflicts.md B1–B3). **Recommend** reframing RTU4 around quality-per-watt and area-light sampling, which stay true.
- **Q10. PPW claim.** V1's +58% vs B390 looks understated against V1's own shader count and clock (v1-conflicts.md B5). Needs the coordinator's physics check before V2 sets a number.
