# Round 33: where the fabric heat lands at Unleashed (proposed, research only; not V2)

HotSpot on my /tmp/fpc copy of the locked B6c, canon VC-fin dock, basis = R23 (IVR 95%, ZAM 42 TB/s, 101.9 C peak with 10 W fabric). Fabric raised to the C90 ledger's 67 W at Unleashed.

## Result (C91, sims/r33_hotspot/)
| Case | Peak | GPU max | CPU max | Photonic zone max |
|---|---|---|---|---|
| R23 basis (10 W fabric) | 101.9 | 100.1 | 101.9 | 86.2 |
| 67 W all in the photonic edge zone | 103.7 | 100.8 | 102.7 | **103.7** |
| Combs on sending tiles (57 W on GPU/CPU/Kache) + 10 W edge | 103.6 | 101.7 | 103.6 | 87.6 |

- Both stay under V1's 105 C Tj max (+1.7 C over the basis).
- Combs on sending tiles (needed by R31 for -0.5 dB) cost the same peak as the edge zone, and they keep the photonic edge ~16 C cooler.
- Requirement: the QD comb must run near ~100 C junction on its tile. QD lasers are known for high-temperature operation, but WPE falls with heat; R29's 30% is a room-temperature figure. At a derated 20% the laser line rises to ~8.9 fJ/bit (ledger ~11), so a hot-tile comb needs either a tile-edge spot <~90 C or a comb that holds ~30% hot. Proposed route: place each comb at its tile's cool edge, under the photonic coupler.
