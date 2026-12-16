# Round 143: assumption audit of DSP1 (one-lane iDP Lite)

Research only. Proposed; Francis decides. Not V2.

## What DSP1 was (r8)
A one-lane "iDP Lite" profile for phone panels. It was meant to save ~35 mW while scrolling (55 vs 20 mW at 13.6 Gbps, A pJ/b) and to save the pins and area of iDP's PCIe 6.0 x16x3 PHYs on the 12x10 mm Atom package. r8 had already demoted it to low priority, because V1's refresh-on-demand and the "True Tile Power-Cut" cover idle.

## V1 check (grep of Intel/Eventide/**, style and script stripped)
- Every SKU page, Atom included (checked A3-533U), lists **eDP 1.6** next to iDP 1.0 (434 eDP hits). The A3-533U Display Engine shows "2 simultaneous native iDP (Intel Display Protocol) 1.0, up to 5,120x2,880 @ 240 Hz", plus "eDP eDP 1.6", DP 2.1b UHBR20, HDMI 2.2 and DSC 1.2a.
- **This audit corrects DSP1's premise.** r8 compared against iDP's x16x3 PHY, but V1 already gives every Atom SKU an eDP link for an internal panel. eDP, like DisplayPort, runs at 1, 2 or 4 lanes (G, DP/eDP lane model). A phone panel needs 13.6 Gbps raw (2868x1320, 120 Hz, 30 bpp), or ~4.5 Gbps after 3x DSC. That fits on one eDP lane at HBR3 (8.1 Gbps).
- **So the "1-lane iDP Lite" profile is already covered by V1's eDP 1.6 plus DSC 1.2a.** There is nothing to add on the iDP side.
- Still absent from V1, with zero hits (r8 re-grep, confirmed): **MIPI / DSI**.

## Real-world status (web-checked)
- eDP: VESA published **eDP 1.5** on 27 Oct 2021. It adds enhanced Panel Replay (Adaptive-Sync-compatible), PSR, and link-off during vblank (VESA). No eDP 1.6 is public yet. V1's "eDP 1.6" is a future version in a 2028 product. That is consistent with V1's date, so it is not overruled.
- MIPI DSI-2 **v2.2 (Jul 2024)** runs over C-PHY and D-PHY. It carries more than 6 Gpixel/s uncompressed, supports DSC and VDC-M (3-6x, visually lossless), and has video-to-command mode, adaptive-refresh panels and, from v2.2, explicit VRR (mipi.org). (G)
- Phone OLED panels from the main suppliers use MIPI DSI. This is industry practice, labelled A here because no single source was fetched for it.

## What changes
DSP1 is re-scoped, not re-scored. Value stays 0.23, rank 54 (was 53 before r144 moved P4 up).
- **Dropped:** the "iDP Lite" profile, since V1's eDP 1.6 covers a 1-lane internal link.
- **Remaining gap (small):** a MIPI DSI-2 v2.2 transmit port on the Atom display tile, so Atom phones can use the industry's DSI panels. It shares the C-PHY used by CAM1 (r135, CSI-2 camera trios). One C-PHY v2.1 trio (18.3 Gbps) carries the 13.6 Gbps phone panel even uncompressed, or ~4.5 Gbps with DSC.
- Puretone: DSI-2 carries RGB, and 6-primary panels would need iDP's RGB+MCY path. The DSI-2 port is for third-party RGB panels only, so there is no conflict and no hue moves.

## Trade-offs, stated up front
1. If NewGen phones only use NewGen panels with eDP or iDP receivers, the DSI port adds nothing. This is Francis's call on the panel ecosystem.
2. Cost is small: a DSI-2 controller plus one more C-PHY trio (TX) on 14A-E (display tile node in V1), ~0.3-0.5 mm2 (A). The 12x10 mm package needs 3 more balls per trio.
3. Low priority stands, because idle is already covered by V1 refresh-on-demand.

## Open question for Francis
Q: Do Atom phones need a MIPI DSI-2 port for third-party panels, or are they eDP/iDP-only (NewGen panels)?

> **Update (round 199):** VESA (Oct 2025) places eDP in notebooks, tablets and auto, not phones, so the DSI gap for Atom phones is better grounded. VESA's real next version after eDP 1.5 is eDP 2.0 (Sep 2024). V1 uses eDP 1.6 (panel) and eDP 2.0 (TB6 tunnel), and the naming alignment is Francis's call. No re-rank. See round199/212-DSP1-SECOND-PASS.md.
