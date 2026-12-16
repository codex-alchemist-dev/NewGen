# Round 281: freshness pass, rank 12, A2 (sensor I/O + batching front-end feeding GNA)

Research only. Newest source before this pass: May 2026 (r236). r166/r236 already used Intel's Integrated Sensor Hub (ISH) on Panther Lake as the precedent.

## Search (Dec 16 2026)
- "Intel Integrated Sensor Hub Panther Lake Nova Lake 2026 always-on sensing low power context" (standard).
- Hits: the Intel Core Series 3 datasheet ISH section (section list shows I2C, I3C, UART and GSPI controllers, GPIOs, an ISH micro-controller with its own SRAM, IPC to the host; body not readable in the fetch), Phoronix on ISH firmware upstreamed for Linux on Dell and HP Panther Lake laptops, and Panther Lake launch coverage (CES 2026, Embedded World 2026 deck).
- Nothing newer than the precedent r236 already used, and no Nova Lake ISH detail.

## Effect
- No re-score (confidence 0.9, rank 12).
- Small detail added: the shipping ISH section lists an **I3C** controller, which supports A2's sensor I/O using I3C for hinge, skin and free-fall sensors. Linux firmware support on Dell/HP Panther Lake laptops shows the always-on hub is used on shipping PCs, not only on paper.

Sources: https://edc.intel.com/content/www/us/en/design/platforms/core-processor-series-3-datasheet-volume-1-of-2/integrated-sensor-hub-ish/ ; https://phoronix.com/news/dell-xps-ptl-firmware-intel-ish
