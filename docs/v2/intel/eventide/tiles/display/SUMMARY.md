# Display Tile V2: start here (summary for Francis)

> **REJECTED pitch (Francis, Dec 18):** the first report deck ([REJECTED pitch: Eventide Display Tile V2 report](https://claude.ai/artifact/Sw7Bjd1Qf3z69q5yERmhz7)) and the per-family claims of rounds 1–15 below. Francis rejected all V2 pitches because many assumed Atom uses ZAM.

**The current report is the audited deck:** [Eventide Display Tile V2 report, audited against V1 family pages](https://claude.ai/artifact/CvLLN1m6DXmcUiT8h43iz4) (24 slides, no filler: every slide carries new technology, figures or a decision). README §3p (round 17) re-bases it on the V1 family pages, which win over the generated SKU pages. In short:
- **Figures go by panel class, not SKU tier.** The family pages set no display limits, so the deck quotes 5K@240, 8K@480 and 16K@1200 panels. The SKU-page tiers of round 16 are withdrawn.
- Keystroke to photon with speculative echo: 0.23 ms (240 Hz panel), 0.16 ms (480 Hz), 0.14 ms (1,200 Hz). 16-inch 4K laptop day 3.51 Wh (0.44 W).
- **C4 is PCIe 6.0** ×16×3 with iDP-Pack, per the Display page (PCIe 7.0 only on the catalog and generated SKU pages). 16K at 0.833 ms needs 3.46:1 on it; iDP-Light carries it raw.
- Family facts: Atom/Atom Ultra LPDDR6X with no Kache Kore, so Compressed Hold re-reads LPDDR6X (15.9 mW at 4K 48 Hz). Core i500 has no NPU and no LP Island, so its Hot window is HWTD's fixed 0.5 s.
- No Display figure used ZAM. The comparison with the hub's idle ledger stays withdrawn until that ledger is rebuilt.

**The first (rejected) report deck:** [link](https://claude.ai/artifact/Sw7Bjd1Qf3z69q5yERmhz7). README §3m (round 14) has the review answers and the proposed defaults behind it; §3n (round 15) brackets the link energy with published transceivers, cuts 16K@120 bit by bit, and ties the 0 Hz panel into the hub battery ledger.

This page summarises `README.md` (rounds 1–16) and `figures.py`. It was last refreshed after the round 11 self-audit: every V1 quote was re-checked against the V1 pages, and superseded figures are marked in the README. Every V2 item is PROPOSED and is an addition to V1. Nothing below changes the tile's point. Wherever a number appears, `figures.py` prints it.

## What V1 says (kept as is)
- **Unified Display Engine on Intel 14A-E.** "One Controller. Six Displays. No Limits." No-MUX, so any GPU tile can drive any display.
- **Panel link.** iDP 1.0 over PCIe ×16×3, 16K@1200 Hz, 96-bit RGB+MCY, VRV2 compression.
- **Refresh on Demand is already V1**, on the Thread Director page: "The display pipeline drops below the industry's 1Hz floor — to zero… A static page costs the display engine nothing at all." V2 supplies the mechanism and the figures. It does not claim the idea.

## The V2 headline, in figures
- **Static screen.** The display tile is power-cut (0 W). The panel holds the image in-pixel for up to 1,000 s, and its refresh side costs about 53 µW (40 µW TCON + 13 µW keep-alive). Light is separate and is the dominant cost (next point).
- **Laptop panel (16-inch XCD-LED), SDR basis (round 10).** With routes P1–P8:
  - Office: 0.36–0.49 W.
  - Full-screen video: 0.43 W (16K).
  - Static: 0.47 W.
  - An 8-hour day: 3.7 Wh at 16K, against 6.5 Wh baseline (14-inch: 3.0 Wh).
  - The hub's phone-battery headline needs under 1.3 W. Every case is under 1 W with the routes.
- **Wake from 0 Hz to first line.** About 40 µs Hot, about 115 µs Deep, published ceiling 0.15 ms. Third-party panels take about one frame.
- **Keystroke to photon at a 1,000 Hz scan.** About 0.14 ms with 2D Kanvas speculative echo, 0.25–0.29 ms through the app. The display tile's own share is 29 µs or less.
- **Quick Scan at 16K.** 0.833 ms per frame with iDP-Pack plus coding on PCIe 6.0, or raw on iDP-Light. External monitors get Quick Scan free at their highest VRR rate, for example 2.08 ms at 480 Hz.

## Technologies (D1–D44, with the external-monitor items E1–E4 and the laptop-panel routes P1–P8)
- **Refresh on demand:**
  - D1 damage blocks; D18 zone-locked blocks.
  - D2/D13 In-Pixel Hold (IGZO, 1,000 s); D14 Hot-Standby TCON.
  - D11 wake table; D15 Event Scan; D26 band-atomic commit.
- **Link:**
  - D16 Lane Ladder; D27 iDP-Pack (the fallback that stays on V1 PCIe).
  - D17 iDP-Light (2 fibres, 28.7 Tbps).
  - D39 DSC on external outputs; E2 Link Fit.
- **Latency:**
  - D10 scan-line counter; D25 Priority Band Insert (agreed with 2D Kanvas).
  - D34 present-at-band; D35 cursor plane.
- **Composition:**
  - D3 plane cores; D23 output arbiter; D40 plane fences with the Quick Scan fence latch.
  - D41 per-plane origin curves and D42 MIP scaler, both asked for by 2D Kanvas.
- **HDR:**
  - D19 Zone Hints to the Meridian panel controller (V1 name).
  - Block Max sideband (2D Kanvas accepted).
  - Predictive peak budget to HWTD; 4,000-nit small window.
- **Calibration and reliability:**
  - D37 LUT stage; D38 uniformity and aging maps (panel NOR, about 0.09 Wh a year).
  - D28–D31 life, soft errors, temperature, security.
- **System:**
  - D7/D20 telemetry; D43 Panel Power Ledger to HWTD; D44 ambient-matched luminance.
  - D33 Cadence Lock; D36 writeback.
  - E3 Compressed Hold (in Kache while an external monitor is attached); E4 Panel Replay first; E5 inline DSC from 2DKR.
  - D45 Panel Scroll Store (asked for by 2D Kanvas). It cuts scroll link traffic 12×, but the whole display path only 1.55× on the SDR basis, because panel drive is unchanged.
  - Panel drive basis, agreed in round 10: damaged pixels × driven subpixels (3 for SDR, 6 for both layers) × 15 pJ. A 4K SDR full frame costs 373 µJ.

## Decisions waiting for Francis
1. **C1 width.** 16384 (Display page) or 15360 (X9 SKU, XCD-LED)? Recommendation: 15360 × 9600.
2. **C2/C3 arithmetic.** V1's "4.7 Tbps" is really 18.12 Tbps. PCIe 6.0 ×16×3 is 3.07 Tbps per direction, not 768 Gbps. These are corrections, so no choice is needed.
3. **C4 link generation.** PCIe 6.0 (Display, XCD-LED) or 7.0 (X9 SKU, catalog)?
4. **C5 protocol name.** iDP 1.0, eDP 2.5 or eDP 2.0?
5. **C6 primaries.** "5-channel" or 6-primary RGBMCY? Recommendation: 6-primary (Puretone).
6. **C7 96-bit layout.** The stated channels don't add up to 96.
7. **C8 refresh units.** 1200 Hz frame rate or 250 kHz per-pixel?
8. **C9 per-eye 8K@1200 VR.** It needs 7.64 Tbps raw: 1.56:1 at 60 bits on PCIe 6.0, or raw on D17 iDP-Light.
9. **C10 HDMI version.** 2.2 or 2.1 FRL?
10. **C15 16K@1200 full-motion panel drive (15360 × 9600, 16:10).** On the round 10 basis at 15360 wide it is 8.0 W for SDR (3 writes) and 15.9 W with both layers (6 writes) at 15 pJ, or 27–53 W at 50 pJ. Round 2's 1 pJ per write was optimistic. Round 12 route (coherence, split columns, charge recycling, block skip, HWTD rate pick): typical about 0.6 W, worst case held at 3.0 W. C17: the 86.8 ns line time at 1200 Hz needs split columns (route E). It is a docked load; the battery headline is unaffected.
11. **C16 250 kHz FRC.** It cannot run continuously (about 330 W). Proposal: FRC off for SDR.
12. **C17 16K@1200 line time.** 86.8 ns per row; full-height IGZO columns cannot settle in it. Needs route E (dual-ended split columns, 174 ns) or E′ (8 in-panel segments, 694 ns).
13. **D17 iDP-Light.** Replaces V1's electrical PCIe panel transport with 2 fibres through the hinge. It is the only way to carry 16K@1200 96-bit uncompressed.
14. **D32 Gamut Fold.** Changes V1's "MCY channels are discarded" on RGB outputs.
15. **Panel Replay as an Xe-sync tier bar.** External monitors without Panel Replay leave a 0.32 Wh/day PHY floor at 4K144 whatever the compositor; with it plus inline DSC (E5) and Compressed Hold in Kache, the SoC side is 0.077 Wh/day. Recommendation: require Panel Replay for a Certified tier (tier names are Francis's).
16. **Smaller items:**
    - C11–C14: which families drive 16K (family pages are silent), the 2D Kanvas 8K60 limit, tile area, and display logic placement.
    - D28: the 0.10 FIT allocation.
    - D31: link encryption stays parked.

## What has to come true (panel maker and cross-tile)
- **Sony/ASUS panel:**
  - IGZO gain cell per subpixel (D13) and Hot-Standby TCON (D14).
  - Analog 10-bit shutters and a recycling shutter cavity (P3/P4).
  - Column write energy of about 15 pJ (P5).
  - About 1 MB of panel NOR (D38).
- **2D Kanvas:** D25, X5 and Block Max are agreed. D41 and D42 are in.
- **GPU tiles and Druid:** Block Max sideband.
- **I/O tile:** X3b input path, for the keypress figures.
