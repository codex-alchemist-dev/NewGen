# r328 — Freshness pass, rank 50: A4+PW2 (on-package 48 V input stage with GaN power stages)

**Status:** extension. Kept (Francis card, Dec 16 19:33 PH; FRANCIS-DECISIONS.md l.100, 04A roster item 41): a regulator under each low-voltage island, **fed from a higher-voltage low-current rail**, thick backside rails as margin, regulator build with the 14A-E thread. The kept text does not say what that higher voltage is or what makes it. A4+PW2 is that input stage (48 V class, GaN), so it is not a duplicate. Also adjacent: FOveros 2.0 PROPOSED-TECHNOLOGIES #5 "Deep-stack power spine" (proposed, not kept). Proposed, Francis decides. No re-score (value 0.42).

## Trade-off first
A 48 V stage only pays off at the 2 kW docked case (Unleashed); at the 176 W undocked case a 12-20 V input is enough and the extra conversion step adds loss and package area. GaN stages need their own die (not one of the four locked nodes as logic), so they would be a separate small power tile or sit in the dock-side power path. Cost stays high (4.0), which is why A4+PW2 ranks low.

## What is new (2026)
- **Navitas + NVIDIA (GTC 2026):** 800 V to 6 V power delivery board; earlier 800 V to 12 V board. Data centres are moving to high-voltage input with GaN steps close to the chip.
- **Innoscience (TrendForce, May 2026):** "from 800 VDC to GPU core" all-GaN chain for the NVIDIA MGX ecosystem.
- **onsemi GaNexus GaN portfolio (Jun 9 2026)** and onsemi vertical GaN; **Infineon vertical power modules** feeding AI chips from beneath the board; **Ferric** integrated voltage regulator for AI processors; **Empower** embedded silicon capacitors (Feb 2026). The full "high voltage in, GaN steps, IVR at the die" chain is now shipping in pieces.
- Already counted: Intel 300 mm GaN chiplet (IEDM Dec 2025) and Vicor 48 V FPA (r142).
- v2-docs watch: new commit f6a274c (Elementalist V2 hero line, PR 331). GPU wording only. New watch base = f6a274c.

## Effect on A4+PW2
Unchanged score. Clearer framing: A4+PW2 names the "higher-voltage rail" the kept regulator decision already assumes.

Sources: https://www.barchart.com/story/news/779705/navitas-debuts-revolutionary-800-v-6-v-power-delivery-board-at-nvidia-gtc-2026 ; https://www.trendforce.com/news/2026/05/29/news-from-800-vdc-to-gpu-core-innoscience-all-gan-technology-provides-key-solutions-to-high-density-ai-power-delivery-for-the-nvidia-mgx-ecosystem/ ; https://www.onsemi.com/company/news-media/press-announcements/en/onsemi-introduces-ganexus-gallium-nitride-power-portfolio ; https://www.electronicdesign.com/technologies/power/video/55362417/electronic-design-infineon-unveils-vertical-power-modules-to-supply-ai-silicon ; https://www.eejournal.com/industry_news/ferric-launches-new-integrated-voltage-regulator-for-ai-and-high-performance-processors/ ; https://www.globenewswire.com/news-release/2026/02/10/3235362/0/en/empower-introduces-high-density-embedded-silicon-capacitors-to-advance-next-generation-ai-and-hpc-performance.html ; origin/v2-docs FRANCIS-DECISIONS.md l.77, l.100 ; foveros-2/PROPOSED-TECHNOLOGIES.md #5.
