# Round 203: D2 second pass (compressed 2DKR layer surfaces)

Rank 58, status E (floorplan 2DKR area model already sizes the decode side). Research only, proposed; Francis decides.

## V1 grep (Intel/Eventide, style/script stripped)
- "2DKR" on 112 pages (2DKanvas GPU page, Elementalist, SKU pages).
- "lossless compression" on 7 pages, all X7/X9 Xeon SKU pages, and every hit is the QAT line ("Hardware-accelerated cryptography and lossless compression, offloaded from the compute tiles"). That is data compression, not surfaces in memory.
- Still 0 V1 hits for framebuffer/FBC/surface compression. r145's reading holds: D2 is an extension, and its decode hardware is already in the kept floorplan 2DKR model (16 layer pipes with decompress 4.5 mm2; FB compression enc/dec 0.6 mm2).

## Fresh source
- The Linux kernel AFBC document is still carried unchanged in the 7.x series (v7.0 through v7.4-rc2, late 2026): producers and consumers share compressed buffers only through DRM format modifiers that agree on component order, YTR, plane count and a fixed format list (kernel.org). Arm still states lossless "up to 50 percent" bandwidth/power savings (arm.com, vendor figure, A).
- So the residual D2 item stays what r145 said: one shared compressed-surface format across every producer that feeds 2DKR (Xe5 GPU, MFX/BionzXR decode, IPU, CPU UI rasteriser), exposed as format modifiers. That is a format/contract decision, not new silicon.

## Verdict
- Unchanged: impact 0.3, reach 2, cost 1.0, confidence 0.8. Rank 58 holds.
- Trade-off up front: a single format means every producer block carries an encoder (small, ~0.1-0.3 mm2 each, A); the saving is bandwidth headroom (multi-monitor, 8K), not battery (r24: 0.03-0.08 Wh/day).
