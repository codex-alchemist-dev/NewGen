# Klangkerne V2 open questions (for the coordinator)

Each has a recommendation. None is decided.

- **Q1. Which bond joins SoRT to Klangkerne?** V1 tile, Sonoral, SKU and glossary text write "Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm pitch"; the hub and lithography rows write "FOveros 2.0 (FiberOptic-VEROS) — photonic". Recommendation: the face-to-face bond is the copper ASSI 2.0 hybrid bond, inside the FOveros 2.0 package, and V2 text names it that way. Not a typo claim; Francis's call.
- **Q2. Boundary with SoRT V2.** V1 puts "FDN and convolution engines" and Tiefton on the base die. Recommendation: keep that split; Wave Lane (dossier S1) and any Room Fit hand-off to .ablx (K8) are joint items. Please relay K4, K8 and K9 to the SoRT thread.
- **Q3. GNA: own tile or on Klangkerne?** V1 conflicts (#4). Recommendation: own tile as in the generator, with K5's direct reference path.
- **Q4. Tiefton wording.** Page (modal correction) vs catalog/SKU (resonance synthesis for reverb). Recommendation: the page's definition.
- **Q5. "Smart Sound: Yes" and "HDA: Yes" rows.** Recommendation: state them as compatibility interfaces Klangkerne presents to the OS, not as separate blocks in the path.
- **Q6. Sonica vs "Intel × B&O Sound API"; Alloy OS vs "Eventide OS".** Recommendation: Sonica and Alloy OS (tile page names). Francis's call.
- **Q7. Do the micro-voltage / micro-current / ~1 MHz clock steps apply to 14A-E?** Approved for 04A and 06E only. K2 benefits from them. Recommendation: ask Francis whether to extend to the Klangkerne islands.
- **Q8. Analog output route.** K10 needs 1.8 V-tolerant devices on 14A-E (unpublished). Recommendation: propose K10 to Francis with the external-amplifier fallback stated.
- **Q9. Klang Core count.** Recommendation: one die, 8 cores on every SKU, HWTD wakes what is needed; open whether X9/Xeon want more (a second Klangkerne or a larger die).
- **Q10. Node for the DSP array.** Klangkerne stays on 14A-E under the approved assignments. Recommendation: no change; raise only if Francis wants the always-on DSP on 06E.
- **Q11. Latency numbers.** 6.5 ms (tile) vs 6.4 ms (Sonoral); raw 2.9 ms with a 1.0 ms mixer path (K3). Recommendation: keep 6.5 ms (waterfall sum) and state the raw path's block size.
- **Q12. Cost items held under the security rule.** Hardware mic-mute switch with an indicator wired outside software control. Listed only; awaiting Francis.
- **Also for SoRT thread (not Klangkerne):** v1-conflicts #6 (412 mW peak vs 210 mW per TE cluster) and #8 (8 KB vs 1 KB material LUT).
