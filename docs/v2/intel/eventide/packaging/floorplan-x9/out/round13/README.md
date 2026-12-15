# X9 round 13: B6, the B3 lock restored (Dec 15 2026)

Francis picked package option 1 (ZAM bank at the bottom) and pointed out that B5 had drifted from the locked B3 rule.
B3 has the E1080s at Kache Kore's corners and the CPU tiles touching Kache. B5 kept the 20.34 mm CPU-row spacing (an earlier
ruling) and centred the smaller 2-tier Kache in that slot, so the CPUs and GPUs lost contact with it.

**B6** restores the rule on B5's tiles:
- CPU 0/1 abut Kache's north face, CPU 2/3 its south face.
- Each E1080 (2-tier, 12.4 mm square) touches a Kache corner diagonally, across one 0.25 mm gap, and also abuts its CPU tile.
- Small tiles sit in the side slots between the GPU pairs, against Kache's faces. West: LP Island (touches Kache, LPNPU touches LP
  Island), HNPU, 2DKR and the Thread Director (touches Kache, at CPU 0's corner), plus Druid. East: BionzXR (touches Kache, IPU
  beside it), MFX (touches BionzXR), Klangkerne + GNA.
- Unchanged from B5: Kache as 2 stacked 06E tiers (16.6 mm), top-edge I/O row with the photonic zone, ZAM bank at the bottom, blank-Si fill.

**B6c (compact)** is the same core, but I/O + PSM drop into the slot above CPU 0/1 (still on the top edge, between the GPU
tops), and the two Killer S1 tiles and the display move to the outer left/right package edges. That saves 6.2 mm of height.

| | B6 | B6c |
|---|---|---|
| Package | 58.1 x 77.5 mm (4,502 mm²) | 58.4 x 71.3 mm (4,164 mm²) |
| 176 W game | 82.4 C | 83.5 C |
| 176 W CPU render | 89.2 C (CPU) | 89.1 C (CPU) |
| 2 kW, canon VC-fin dock | **93.4 C** (CPU; E1080 91.6, ZAM 83.3, Kache 87.1) | 94.6 C (CPU; E1080 92.5) |
| Photonic zone max (2 kW) | 72.7 C | 89.3 C |

All under Tj 105 C. Compared with B5 (81.7 / 84.8 / 93.9 C, 58.1 x 67.2 mm), CPUs touching Kache run ~4 C warmer at 176 W
CPU load, and the package is taller: the side columns are GPU + 16.6 mm hub + GPU = 41.9 mm.

**LOCKED (Francis, decision card, Dec 15): B6c is the X9 layout, 58.4 x 71.3 mm.** It is the fp.py default (`LOCKED = "B6c"`;
`--only all` runs every candidate).
