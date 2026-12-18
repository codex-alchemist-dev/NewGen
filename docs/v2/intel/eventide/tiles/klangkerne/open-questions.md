# Klangkerne V2 open questions (for the coordinator)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Each has a recommendation. None is decided. **Dec 18: for every question that is not a node or naming decision, the recommendation is taken as the default (Proposed) so work could finish; see REPORT.md §10.**

- **Q1. Which bond joins SoRT to Klangkerne?** V1 tile, Sonoral, SKU and glossary text write "Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm pitch"; the hub and lithography rows write "FOveros 2.0 (FiberOptic-VEROS) — photonic". Recommendation: the face-to-face bond is the copper ASSI 2.0 hybrid bond, inside the FOveros 2.0 package. Not a typo claim. **Coordinator (Dec 17): goes to Francis's report; his naming call.**
- **Q2. Boundary with SoRT V2.** V1 puts "FDN and convolution engines" and Tiefton on the base die. Recommendation: keep that split; Wave Lane (dossier S1) and any Room Fit hand-off to .ablx (K8) are joint items. Please relay K4, K8 and K9 to the SoRT thread.
- **Q3. GNA: own tile or on Klangkerne?** V1 conflicts (#4). Recommendation: own tile as in the generator, with K5's direct reference path.
- **Q4. Tiefton wording.** Page (modal correction) vs catalog/SKU (resonance synthesis for reverb). Recommendation: the page's definition.
- **Q5. "Smart Sound: Yes" and "HDA: Yes" rows.** Recommendation: state them as compatibility interfaces Klangkerne presents to the OS, not as separate blocks in the path.
- **Q6. Sonica vs "Intel × B&O Sound API"; Alloy OS vs "Eventide OS".** Recommendation: Sonica and Alloy OS (tile page names). Francis's call.
- **Q7. Do the micro-voltage / micro-current / ~1 MHz clock steps apply to 14A-E?** Approved for 04A and 06E only. K2 benefits from them. **Coordinator (Dec 17): goes to Francis's report; nodes locked, so no 14A-E electrical change is proposed.**
- **Q8. Analog output route.** K10 needs 1.8 V-tolerant devices on 14A-E (unpublished). Recommendation: propose K10 to Francis with the external-amplifier fallback stated.
- **Q9. Klang Core count.** Recommendation: one die, 8 cores on every SKU, HWTD wakes what is needed. **Coordinator (Dec 17): OK as proposed (still Proposed for Francis).**
- **Q10. Node for the DSP array.** Klangkerne stays on 14A-E under the approved assignments. Recommendation: no change; raise only if Francis wants the always-on DSP on 06E.
- **Q11. Latency numbers.** 6.5 ms (tile) vs 6.4 ms (Sonoral); raw 2.9 ms with a 1.0 ms mixer path (K3). Recommendation: keep 6.5 ms (waterfall sum) and state the raw path's block size.
- **Q12. Cost items held under the security rule.** Hardware mic-mute switch with an indicator wired outside software control. Listed only; awaiting Francis.
- **Also for SoRT thread (not Klangkerne):** v1-conflicts #6 (412 mW peak vs 210 mW per TE cluster) and #8 (8 KB vs 1 KB material LUT).

## Answers to the SoRT thread (Dec 17, via coordinator)

*Pointer: the S8 latency estimates below (≈3.7 ms full RT, Hallraum 0.95 ms) are round 1 history. They are superseded by round 6 (≈1.3 ms wired head turn), round 8 (Stream profile ≈0.36 ms) and Sonoral FIGURES.md (PR 627).*
- **S7 (energy-decay envelope per listener per zone, 8 bands, every 2.67 ms).** Yes. Preferred form: RT60 per band plus a per-band late-energy level (16 values, 16-bit each, 32 B per listener-zone per block). The FDN sets each delay line's per-band attenuation from RT60 (g = 10^(−3·m / (fs·RT60)) for delay m) and its output gain from the level; the convolution path takes the same values to shape a synthetic tail. A full energy-decay curve is not needed: an FDN can only follow an exponential decay per band. Gains are interpolated across the block so updates do not click. Payload: 64 zones × 4 listeners ≈ 8 KB per block ≈ 3 MB/s, which is negligible for the bond; the 0.02 ms handoff holds (estimate).
- **S8 (64-sample partitions, 1.33 ms).** Yes: with K4 the head FIR covers the first 64–128 taps, and partitions start at 64 samples. New motion-to-ear figures are estimates, for coordinator check. Assumes every block-bound stage halves and TLAS visibility does not: TLAS 0.8, traversal ≤1.05 (SoRT's figure to confirm), IRA 0.15, handoff 0.02, FDN/convolution 0.7, Hallraum 0.95 → about **3.7 ms** full ray tracing (V1 6.5 ms). Raw with K3 micro-blocks: mixer 0.3–0.5, Hallraum 0.95 → about **1.3–1.5 ms** (V1 2.9 ms). Hallraum's 1.9 ms split between buffering and filter delay is not given in V1; the halving assumes it is block-bound.
- **Runtime modal updates.** Taken: K13 Tiefton Live.
