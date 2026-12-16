# Round 135: CAM1 assumption audit (in-chassis multi-sensor camera ports)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: CAM1 (round8/17 line 34), rank 43: native MIPI CSI-2 class sensor ports (C-PHY, analog on 14A-E) on IPU 8.2 for 3-4 built-in phone cameras. Worst case four streams at once ~55 Gbps (200 MP burst + 48 MP ZSL + 4K120 + front) = 3 C-PHY trios, ~82 mW Rx at 1.5 pJ/b (A). Atom/Atom Ultra first; V1's USB-C/TB path stays for tethered α cameras.
Labels: G grounded (source checked), A assumption, S speculative. XB4 (r124) covers α0 Hexa RAW; CAM3-4 (r113) APV/S-Cinetone.

## 1. V1 check (done first)
- Grep of Intel/Eventide/** for MIPI, CSI, C-PHY, D-PHY, A-PHY: **no hits.** G.
- IPU 8.2: "201MP Camera Pipeline · Intel 14A-E · Sony Native Integration"; hub "Sony USB-C/Thunderbolt plug-and-play: connect an α-series camera and immediately stream or encode RAW frames with zero software overhead"; BionzXR "Synchronous tethering of 4x α1 cameras". G (verbatim).
- Consequence: V1's camera story is tethered pro cameras; there's no in-chassis sensor port for phones. CAM1 adds it; it doesn't replace the tethered path. Not a re-proposal. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| MIPI C-PHY v2.1: 8.0 Gsps, **18.3 Gbps** per lane (trio); C-PHY v3.0 (2025): 7.0 Gsps, **24.9 Gbps** with 18-wirestate encoding (~+36 %) | G | CNX Software on MIPI C-PHY v3.0 |
| Snapdragon 8 Elite Gen 5: triple 20-bit AI-ISPs; up to 48 MP triple camera with ZSL at 30 fps; 108 MP single with ZSL; up to 320 MP photo; 4K120 capture; plus **dual always-sensing ISPs** in the Sensing Hub | G | Qualcomm product brief |
| Intel laptop SoCs already take MIPI cameras through IPU (IPU6/IPU7) | A (not re-fetched) | Intel |

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| ~55 Gbps worst case = 3 C-PHY v2.1 trios | G (arithmetic) | 55 / 18.3 = 3.0 trios. With C-PHY v3.0: 55 / 24.9 = 2.2, so **3 trios with headroom** |
| Rx ~1.5 pJ/b -> ~82 mW at 55 Gbps | G (arithmetic) on A pJ/b | 55 Gbps x 1.5 pJ/b = 82.5 mW |
| 4 concurrent streams incl. 200 MP burst | A | Above Snapdragon's stated triple 48 MP; 200 MP single-sensor phones exist (A), so the burst case is plausible but at the top of today's range |
| PHY ~1-2 mm2 of 14A-E | A | Analog/PHY on 14A-E matches the node rule (G) |

## 4. Trade-offs (up front)
- **Atom 12 x 10 mm package fit is still open** (since round 8, with G1/U1/T1/F1 ~3-4 mm2 from round 9 and the round-15 stacked-build finding). CAM1 adds ~1-2 mm2 more. A.
- Always-sensing cameras (Snapdragon's dual sensing-hub ISPs) are a separate low-power path; on Eventide that belongs with the LPNPU/A2 sensor front-end, not CAM1. Don't widen CAM1 to cover it without asking. A.
- IPU 8.2 must handle 3-4 concurrent streams; V1 states 201 MP but not concurrency. A.

## 5. Ranking
Kept at **0.79** (rank 43). Rates and power arithmetic confirmed (C-PHY v3.0 adds headroom); package fit remains the cost risk already in cost 2.0. No change to rank_all.py.

> **Update (round 190):** A published C-PHY trio Rx runs at 0.93 pJ/bit at 18.24 Gb/s (IEEE, title). The 1.5 pJ/b assumption is conservative, so the worst case is ~51 mW. The cost driver stays Atom package area. No re-rank. See round190/200-CAM1-SECOND-PASS.md.
