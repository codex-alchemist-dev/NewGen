# 328 · Freshness pass, rank 25: D4 (luminance-only perceptual budgeting on NPU)

**Item:** reuse V1's LPNPU saliency map (today feeding VRS 3.0) to scale luminance down outside the region being read. Luminance only (Puretone-safe), opt-in, off in viewfinder and creator/reference modes. Proposed only; Francis decides.

**New since r122 (DPST 8.0 / OPST 1.1 precedent):**
- Intel SmartHDR (prototype name SmartPower HDR, co-developed with Samsung Display) now ships on Panther Lake vPro, e.g. HP EliteBook X 14. The PC computes per-frame max and average luminance, the driver passes it to the panel TCON, and the panel drives itself more efficiently. Intel claims about 20% panel luminance power saving (up to 22% in the Samsung announcement). It is global and per-frame, with no spatial dimming.
- Intel + BOE (Oct 2025, OEM laptops 2026) announced Multi-Frequency Display, which uses AI screen analysis to set different refresh rates for static and moving regions. That is spatial, but it acts on refresh, not luminance.
- Still no shipping product dims luminance by saliency region.

**Check against V1 and kept decisions:** grep of origin/v2-docs and V1 Intel pages for SmartPower, OPST, DPST and multi-frequency finds no text hits (only binary/SVG noise). Nothing kept covers it. The kept display-tile items (late-warp, overlay planes) are untouched.

**Trade-off (up front):** SmartHDR-class global savings are a second precedent that shrinks D4's unique increment, as r122 already found with OPST. D4's only new part stays the spatial, saliency-driven dimming, and its main risk stays visible pumping.

**Verdict:** no re-score. D4 stays rank 25. SmartHDR raises confidence that panel-side luminance budgeting pays off, and cuts the increment by about the same amount; the two cancel, as in r122. A SmartHDR-class global stage is worth noting as a cheap companion to D4 (driver + TCON, zero area), but it is a display-tile and panel matter for Francis, not a new tile.

Sources: https://www.semiaccurate.com/2026/04/02/intel-cuts-hdr-oled-panel-power-with-smarthdr/ ; https://www.tomshardware.com/laptops/samsung-and-intel-co-develop-smartpower-hdr-for-panther-lake-oled-laptops-with-up-to-22-percent-power-savings-dynamic-voltage-control-lowers-power-without-sacrificing-panel-brightness ; https://www.guru3d.com/story/intel-and-boe-reveal-aipowered-energysaving-display-technology/
