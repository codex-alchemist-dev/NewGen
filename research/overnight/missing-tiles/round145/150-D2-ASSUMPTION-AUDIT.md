# Round 145: assumption audit of D2 (compressed 2DKR layer surfaces)

> **Update (round 203):** Second pass: V1 "lossless compression" hits are all Xeon QAT; AFBC modifier contract unchanged in Linux 7.x. Residual = one shared compressed-surface format across 2DKR producers. Rank 58 unchanged (round203/217).

Research only. Proposed; Francis decides. Not V2.

## What D2 was (r24)
Lossless ~2x compression of the app UI surfaces that 2DKR reads. 2DKR composes inline (V1), so it has no full-frame write-back; the only saving is on layer reads. r24 measured 0.03 Wh/day on ZAM laptops and 0.06-0.08 Wh/day on the LPDDR6X phone. It kept D2 for bandwidth headroom (multi-monitor, 8K), not for battery.

## V1 and kept-decision check
- V1 has no framebuffer, surface or layer compression: 0 hits for "framebuffer compression", "AFBC", "surface compression" or "compressed layer". The compression V1 does name is elsewhere:
  - Xeon QAT "lossless compression" (X7/X9 SKU pages)
  - Display tile VRV2 "visually-lossless compression" on the link
  - DSC 1.2a
  None of these covers surfaces in memory.
- **The kept floorplan already has the decode side.** The 2DKR area model (eventide-floorplan out/round12/areas.md, 2DKR = 10.8 mm2 on 14A-E) includes "16 overlay layer pipes (fetch, decompress, scaler, HDR): 4.5" and "framebuffer compression enc/dec: 0.6". So the hardware that D2 asked for, compressed reads into 2DKR, is already sized. This is not an extra item.

## Real-world precedent (web-checked)
- Arm AFBC is lossless and "bit for bit". Arm says it cuts system-level bandwidth and power "up to 50 percent", with a typical YUV ratio of 50 % (arm.com; vendor figure, A).
- Linux kernel AFBC docs: producers (GPU, video decoder) and consumers (display) share AFBC buffers through **DRM format modifiers**. Both sides must agree on component order (with the lossless YTR transform for RGB), plane count and a fixed canonical format list (docs.kernel.org). (G)
- The lesson from AFBC is that compression only pays when **every producer writes the same format the consumer reads**. Otherwise surfaces are expanded to linear on the way.

## What changes
- **The hardware half is covered** by the kept floorplan 2DKR sizing, so there is nothing new to add on the 2DKR side.
- **Residual (small, mostly software):** one shared compressed-surface format, and its modifier contract, across every producer that writes surfaces 2DKR composes. The producers are Elementalist and Druid render targets, MFX/BionzXR video decode, IPU camera preview and CPU-drawn UI. Without the contract, some producers write linear surfaces and 2DKR's decode pipes sit idle on them.
- Puretone: the format must be lossless, and the YTR-style colour transform must be exactly invertible for RGB+MCY planes too. Lossless means bit-exact, so there are no hue moves.
- **Re-rank:** impact 0.5 -> 0.3, because the silicon is already in the floorplan. Value 0.13 -> 0.08, rank 59. The reason comment is on the rank_all.py line.

## Trade-offs, stated up front
1. Battery value is tiny (r24: 0.03-0.08 Wh/day). The real value is bandwidth headroom on multi-display and 8K.
2. Every producer block needs a matching encoder. Elementalist V2 has its own kept compression; aligning the formats is a decision for the GPU and display owners.
3. Druid is context only here, and no Druid design is proposed.

## Open question for Francis
None needed. This is a format-alignment note for whoever owns 2DKR and the producers' surface formats.
