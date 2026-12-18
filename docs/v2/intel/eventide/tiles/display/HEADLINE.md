# Display tile V2 headline (DECIDED, Francis, Dec 18 2026)

**Headline:** Instant on Every Screen.

**Sub-line:** A still screen stops refreshing: the display engine powers off and the panel holds the image for about 50 microwatts. Touch a key and the first line lights 40 microseconds later.

Basis (`figures.py` ROUND 18): display tile 0 W on a still screen; panel refresh side 40 µW TCON + 13 µW keep-alive = 53 µW up to 60 °C (114 µW at 85 °C); Hot wake 40 µs to the first lit line (Deep 115 µs). The panel's light is not included: refresh on demand removes refresh, not light.

V1 headline it replaces (Intel/Eventide/Tile/Display/index.html): "One Controller. Six Displays. No Limits."
