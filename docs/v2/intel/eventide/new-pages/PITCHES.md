# Eventide V2 new-page pitches (REJECTED, round 4)

> **ALL PROPOSALS REJECTED (Francis, Dec 18 2026, second ruling).** Every unapproved proposal in this folder is REJECTED. Decisions Francis picked himself (marked KEPT or DECIDED) still stand. No new rounds. The verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md).

> **REJECTED pitch (Francis, Dec 18 2026).** Francis rejected all current V2 pitches because many figures assumed Atom SKUs use ZAM. V1 fact: Atom 500 and Atom Ultra 500 have no ZAM and no Kache Kore; they use LPDDR6X. Core i500 has no NPU and no ZAM; it uses DDR6. Every figure below stays for history only until the family audit (FAMILY-AUDIT.md) and the tile threads' corrected figures rebuild it.

Each entry is content only, not a page plan. Status tags: **KEPT** = Francis decision or kept V2 item. **PROPOSED** = awaiting Francis. **V1** = already in V1 Eventide, cited, not new.

Figure tags: **computed** = arithmetic shown in the line. **precedent** = a real product or paper, with its source in the list at the bottom of the entry. **to size** = no number yet.

Round 2 to round 4 changes are listed in [README.md](README.md). Round 3 adds cross-links to the merged tile rounds (Display D11–D27, 2D Kanvas round 12, Klangkerne round 6) and a "What has to come true" list for every pitch.

---

## 1. Xe-sync

**What it is.** Xe-sync is Intel's next step past variable refresh rate (VRR). With VRR, the panel waits for each frame. With Xe-sync, the GPU, the display tile and the panel share one timing: each frame is sent at the link's full speed, at any frame rate from 0 Hz to the panel's maximum, with a flicker correction for every frame time. The name is Francis's.

**Why it earns its own page.** V1 gives VRR one line on the Display tile ("Full VRR + Adaptive Sync", "No upper refresh cap.", an independent VRR curve per display). VRR as shipped today has four known limits. Xe-sync answers each one in silicon. Gamers feel this feature directly (smoothness, input delay, motion clarity), and it needs its own certification story.

**The four limits of VRR today (precedent)**
1. **The floor.** Below the panel's minimum rate, frames are shown more than once (AMD Low Framerate Compensation: frames "automatically display multiple times"). On OLED, crossing that boundary causes a visible jump in shade.
2. **Flicker.** OLED gamma is tuned for one refresh rate. When VRR moves away from it, gamma shifts. On a 480 Hz WOLED, near-black RGB 5 rose to about RGB 16 between 480 Hz and 10 Hz. Makers hide this by narrowing the VRR range (480–210 Hz in the "high" anti-flicker mode).
3. **Slow transport.** A 60 fps frame still crosses the cable at the 60 Hz pace. HDMI 2.1 Quick Frame Transport exists to send each frame faster.
4. **Blur.** A held frame smears on the eye. NVIDIA G-SYNC Pulsar (monitors from January 7, 2026) pairs VRR with a rolling backlight pulse of 25% of the frame time and claims over 1,000 Hz effective motion clarity at 250 fps. Pulsar runs from 90 fps up.

**V2 technologies featured**
- KEPT: hardware flip metering on the display tile (Elementalist V2 `api-feature-audit.md` §7). Precedent: Blackwell moved frame pacing from the CPU to the display engine.
- KEPT: hardware XeLL frame scheduling, late-warp engine, beam-raced slice warp and direct input path, all on the display tile (§7b).
- KEPT: frame generation with extrapolation or interpolation, paced on the display tile (§7b).
- PROPOSED (Display tile V2 thread): D1 damage-tracked refresh, D2 panel hold storage, D3 plane cores, D4 per-block rate ladder, D10 scan-line counter (86.8 ns line period at 1200 Hz, ±43 ns read quantisation).
- PROPOSED (Display tile V2, round 2–3):
  - D13 In-Pixel Hold: an IGZO gain cell per subpixel holds a frame for 1,000 s, with 0.94 µW keep-alive on a 16K panel. SRAM in the pixel holds it indefinitely on small panels. This is the panel mechanism behind XS1.
  - D15 Event Scan: damaged blocks stamped with the scan line they belong to, no whole frames. Block arrival to photon is one band, 5.6–6.5 µs at 1200 Hz, plus any wait for the scan (≤ 0.83 ms). This is the transport Quick Scan (XS3) rides on.
  - D21 Six-Core Genlock and D22 Stereo Pair: up to six panels, or both eyes, within one line (≤ 86.8 ns). XS8 uses these.
  - D23 Output Budget Arbiter: each display core has a guaranteed slot (V1 I/O tile: display tunnels "Frame-locked and preemptive.", < 100 µs), with damage-driven demand granted on top. A game plane at full rate never starves a second panel.
  - D25 Priority Band Insert: one damaged band is written out of scan order in one band slot (7.8 µs at 1,000 Hz). Keypress wake-to-photon is about 0.25 ms; without D25 it is about 1.24 ms worst case. 2D Kanvas agreed to D25 in its round 13, for damage groups that fit in one band (a glyph, the caret, a small widget). Groups that span several bands keep the beam-racing rule, so nothing tears.
  - D26 atomic band commit: a band is never half old and half new, so Event Scan never tears at a block edge.
- PROPOSED (2D Kanvas V2, round 13): chip-side keystroke to photon at a 1,000 Hz scan.
  - With speculative echo and Event Scan: about 0.14 ms (118–158 µs) for an echoed key. Echo coverage depends on the font (2D Kanvas round 14): Inter echoes 74% of keys, so its mean is about 0.18 ms; DejaVu Sans and JetBrains Mono average about 0.15 ms. 2DKR draws the typed glyph at the caret as soon as the key arrives, while the app handles the key in parallel. When the app commits its real glyph run, 2DKR reconciles. The echo is right 98–99.8% of the time with the font's pair adjustments (measured against HarfBuzz on 4,000 keystrokes per case). A miss is replaced about 0.15 ms later, inside one 1,000 Hz frame.
  - App path with Event Scan: about 0.29 ms, which matches Display's 0.25 ms.
  - Round 12's 0.76 ms mean (beam racing without Event Scan) is superseded.
  - What is left is mostly the USB poll (62.5 µs) and the input path (35 µs). 2DKR's own share is about 10 µs.
  - Echo is off for IME composition, complex scripts, non-text fields and fields where the app transforms input. Password fields echo only the mask glyph.
  - Name: "speculative echo" is 2D Kanvas's technique name, as in speculative execution. Page-facing name option for Francis: "instant echo".
- PROPOSED (Elementalist): end-to-end hardware latency timestamps.

**New technologies, with figures (all PROPOSED)**

*XS1. Zero-floor VRR.* The VRR range starts at 0 Hz. On a panel with hold storage (Display D2, built as D13 In-Pixel Hold), a slow frame is held, not repeated, so frame doubling and its shade jump disappear. With D13, a held frame can wait up to 1,000 s before its first keep-alive rewrite.
- Range: 0 Hz to the panel's maximum (1200 Hz on iDP, V1).
- Frame repeats below the old floor: 0. Example: a game at 30 fps on a 48–240 Hz LFC panel shows each frame twice at 60 Hz. With XS1 it shows each frame once at 30 Hz. (computed)
- Needs a hold-capable panel. On panels without hold storage, Xe-sync falls back to the panel's own floor.

*XS2. Flat-Gamma VRR.* The display tile knows when the next frame will land (from the GPU's frame timestamps), so it knows how long the current frame will be held. It applies a gamma and luminance correction for that hold time before scan-out, per refresh interval.
- Goal: shade shift held to 1 code value or less across the full range on near-black. (Reference: RGB 5 moved 11 codes, 480 Hz to 10 Hz, on the PG27AQDP.) To measure on XCD-LED and OLED.
- No need to narrow the VRR range for flicker.
- Interval smoothing is optional and capped: Xe-sync may delay a frame by at most one scan line (86.8 ns) to keep intervals even. (computed from D10)

*XS3. Quick Scan.* Every frame is scanned at the panel's maximum rate, whatever the game's frame rate. The frame then holds until the next one.
- Time to send the full frame on a 1200 Hz-capable chain: 0.833 ms. (computed)
- Bottom-of-screen latency saved against classic pacing: 15.8 ms at 60 fps, 7.5 ms at 120 fps, 3.3 ms at 240 fps. (computed: frame period minus 0.833 ms)
- Precedent: HDMI 2.1 QFT ("transports each frame at a higher rate").
- On a NewGen panel the frame travels as D15 Event Scan blocks, and the link powers only the lanes the frame needs (D16 Lane Ladder: ×1, ×4, ×16 or ×48). Full-screen 16K at 1200 Hz uses all 48 lanes, about 12.1 W on the electrical link (Display power table). That is a docked load. Partial-screen motion costs far less.
- Display D40 (round 7, PR 602) takes Quick Scan into the tile. The game plane's fence starts the scan, and every other plane's newest ready frame is latched once at scan start, so one scan never shows two frames of the same plane. A keypress inserted mid-scan costs the game frame 6.66 µs. Above a link mode's highest full-frame rate (for example 326 fps for lossless iDP-Pack on PCIe 6.0 ×48), Event Scan carries the motion instead.
- **Link mode per resolution (round 4, coordinator review).** A full frame in 0.833 ms is a 1200 Hz full-frame rate on the link, whatever the game's frame rate. V1 (Display tile): "Three independent 16-lane PCIe 6.0 modules, 768 Gbps aggregate theoretical peak." The rows below were computed at 64 Gb/s per lane (×16 = 1.02 Tbps, ×48 = 3.07 Tbps), which does not match V1's 768 Gbps; the difference is listed for Francis in V1-AUDIT.md §D. PCIe 7.0 doubles each step (conflict C4, open). iDP-Pack = lossless packing to XCD-LED's native 60 bits (6 primaries × 10-bit), Display D27; it touches the open 96-bit layout (C7). (computed: width × height × bits × 1200)

| Panel | Full frame at 1200 Hz, 96-bit / 60-bit | Link mode for a 0.833 ms Quick Scan | Compression |
|---|---|---|---|
| 4K (3840 × 2160) | 0.96 / 0.60 Tbps | PCIe 6.0 ×16, 96-bit raw | none |
| Laptop 3840 × 2400 | 1.06 / 0.66 Tbps | PCIe 6.0 ×16 with iDP-Pack, or ×48 at 96-bit | none (packing is lossless) |
| 8K (7680 × 4320) | 3.82 / 2.39 Tbps | PCIe 6.0 ×48 with iDP-Pack; PCIe 7.0 ×48 at 96-bit | none |
| Stereo 2 × 8K (D22) | 7.64 / 4.78 Tbps | iDP-Light (D17), 96-bit raw; PCIe 7.0 ×48 with iDP-Pack | none on either; 1.56:1 on PCIe 6.0 |
| 16K (16384 × 9600) | 18.12 / 11.32 Tbps | iDP-Light (D17), 96-bit raw, 58% headroom | none |
| 16K | same | PCIe 7.0 ×48 with iDP-Pack | 1.84:1, lossless-first per band (DSC-class worst case) |
| 16K | same | PCIe 6.0 ×48 with iDP-Pack | 3.7:1, lossless-first, VDC-M-class (5:1 published) fallback per band |

- **Where Quick Scan takes a longer scan.** Scan time = frame bits ÷ link rate, never under 0.833 ms (the panel's 1200 Hz limit). (computed)
  - 16K on PCIe 6.0, lossless only (visually lossless coding off, or a noise-heavy frame that lossless coding cannot shrink and the user has lossless-only set): 3.07 ms with iDP-Pack, 4.92 ms at 96-bit.
  - 16K on PCIe 7.0, lossless only: 1.54 ms with iDP-Pack, 2.46 ms at 96-bit.
  - 8K at 96-bit on PCIe 6.0 without iDP-Pack: 1.04 ms.
  - Battery: HWTD may hold the Lane Ladder (D16) below the full width to save link power. At ×4 (256 Gb/s) a 4K 96-bit frame takes 3.11 ms; at ×1 (64 Gb/s) it takes 12.4 ms, close to classic 60 Hz pacing (16.7 ms).
  - Third-party panels: the scan can be no faster than the panel's own maximum, for example 4.17 ms on a 240 Hz panel.
  - A longer scan still helps while it is shorter than the frame period: a 3.07 ms scan saves 13.6 ms at 60 fps and stops helping above about 326 fps.
- **Link energy for Quick Scan at low frame rates.** The link is busy only for the scan, then parks. Example: 16K at 60 fps, iDP-Pack plus VRV2 6:1 on PCIe 6.0 at 4 pJ/bit (D27): 1.58 Gbit per frame, about 0.38 W. (computed: 1.89 Tbps ÷ 1200 × 4 pJ/bit × 60)

*XS4. Pulse-Sync (strobed VRR).* For emissive panels (XCD-LED, and the CRT-VR lineage, which is impulse-native), each row is lit for a short pulse right before the next scan, at any frame rate. Pulse width follows the predicted frame time, so brightness stays constant as the rate changes.
- Motion blur at 2,000 px/s: 33.3 px on a 60 Hz held frame, 8.3 px on a 240 Hz held frame, 2.1 px with a 25% pulse at 240 fps, 0.4 px with a 25% pulse at 1200 fps. (computed: speed × lit time)
- Brightness cost: a 25% pulse needs 4× peak luminance for the same average. (computed) XCD-LED peak headroom decides the pulse width per panel.
- Range: from the first frame, not from 90 fps (Pulsar's default floor).

*XS5. Frame-ETA overdrive.* Panel response tuning (overdrive) depends on how long the pixel has before the next frame. The display tile sends the panel the predicted hold time with each frame, so overdrive is right at every rate.
- VESA AdaptiveSync Display certification tests grey-to-grey (under 5 ms) and overshoot only at the maximum refresh rate. Xe-sync tests them at every rate (see XS9).

*XS6. Even-cadence frame generation.* Generated frames from XeFG 3.0 and Xe-MFG 2.0 (V1) are placed by hardware flip metering (KEPT) at exact, even slots.
- Example: 60 fps rendered × 4 (Xe-MFG 2.0, V1) = 240 fps, one slot every 4.167 ms. (computed)
- Slot error: one scan line or less, 86.8 ns at 1200 Hz. (computed from D10)

*XS7. Per-plane rates.* The game plane runs its own VRR cadence. Overlays, chat and the desktop composited by 2D Kanvas run at their own rates, down to 0 Hz (Display D3, D4). A HUD timer that ticks once a second does not force the game plane to a fixed rate.

*XS8. Locked outputs.* Up to six displays (V1) and both eyes of a headset share one Xe-sync timing.
- Lock error between outputs: one scan line or less (86.8 ns at 1200 Hz). Precedent: workstation frame lock (NVIDIA Quadro Sync).
- Round 3: the lock itself is now the Display thread's D21 Six-Core Genlock and D22 Stereo Pair, so XS8 is no longer a new item. What Xe-sync adds is the VRR side: locked panels can share one VRR cadence while each keeps its own HDR mode (V1).

*XS9. Xe-sync Certified panels.* A panel certification that goes past VESA AdaptiveSync Display, which requires at least 144 Hz maximum, flicker at −50 dB or better, and grey-to-grey under 5 ms measured at the maximum rate only.
- Proposed Xe-sync bar: flicker −50 dB or better at every rate in the range, grey-to-grey under 5 ms at every rate, shade shift 1 code value or less (XS2), Quick Scan support (XS3), and a measured input-to-photon figure from the hardware timestamps.
- Proposed tiers: hold-capable (XS1) and pulse-capable (XS4) panels as higher tiers. Tier names to Francis.

*XS10. Built-in latency meter.* The hardware timestamps (input, submit, each GPU stage, scan-out) are shown to the player as a live input-to-photon readout. Precedent: NVIDIA Reflex Latency Analyzer, which needs a monitor with a mouse port. Xe-sync needs none.
- The meter can show the same step-by-step breakdown that 2D Kanvas rounds 12–13 use for a keystroke: HID poll 62.5 µs, direct input path 35 µs, glyph and compose about 10 µs, Event Scan block about 30 µs. With speculative echo the app is off the critical path. When echo is off, the app's own time is the one step the chip does not control, so the meter shows it on its own line.

**Sources.** V1: Display tile (VRR, iDP 1200 Hz, six displays); I/O tile (<100 µs refresh latency); hub (XeFG 3.0, Xe-MFG 2.0, XeLL Pro+). V2: Elementalist `api-feature-audit.md` §7 and §7b; Display tile V2 `tiles/display/README.md` (D1–D4, D10). Precedent: [AMD FreeSync tiers (LFC)](https://tomshardware.com/reviews/amd-freesync-monitor-glossary-definition-explained), [TFTCentral, OLED VRR flicker](https://tftcentral.co.uk/articles/exploring-and-testing-oled-vrr-flicker), [HDMI QFT](https://www.hdmi.org/spec2sub/QuickFrameTransport), [NVIDIA G-SYNC Pulsar](https://www.nvidia.com/en-us/geforce/news/g-sync-pulsar-gaming-monitors-available-january-7-2026/), [NVIDIA DLSS 4 (flip metering)](https://www.nvidia.com/en-us/geforce/news/dlss4-multi-frame-generation-ai-innovations/), [TFTCentral, VESA AdaptiveSync certification](https://tftcentral.co.uk/articles/updated-vesa-adaptivesync-certification-scheme-and-logos-our-take-and-analysis).

Round 3 sources: Display `tiles/display/README.md` D13, D15, D16, D21–D23, D25, D26 and the power table; 2D Kanvas `round-12.md` §4. Round 4: 2D Kanvas `round-13.md` §1–2.

**Trade-offs up front.** XS1 needs hold-capable panels (Display D2, panel-side, Sony/ASUS). XS4 trades peak brightness for clarity. XS2 needs per-panel calibration data at the factory.

**What has to come true**
- Panel makers build D13 In-Pixel Hold (one gain cell, 2 TFTs, per subpixel) and the D14 Hot-Standby TCON. Without them, XS1 falls back to the panel's own floor and wake falls back to about one frame.
- Each panel ships factory gamma and luminance data per hold time, so XS2 can hold shade shift to 1 code value or less.
- XCD-LED has the peak headroom for a 25% pulse (4× peak for the same average) before XS4 is offered at full brightness.
- The OS text-input service (TSF on Windows, text-input on Wayland) registers the focused field with 2DKR, so speculative echo can run. Without it, keypress falls back to the app path, about 0.29 ms.
- The panel updates a single band within 10–50 µs of request (Event Scan with D25).
- The I/O tile meets X3b (key events to an LPE core in 30–40 µs, no OS input stack) for the latency figures above.
- Francis rules on C4 (PCIe 6.0 or 7.0), C7 (96-bit layout, which iDP-Pack touches) and D17 (iDP-Light). Full-rate 16K Quick Scan without compression needs D17; on PCIe it needs iDP-Pack plus coding, and VRV2 above 5:1 still has to pass the ISO/IEC 29170-2 flicker test.
- Francis names the certification tiers (XS9).

---

## 2. Refresh on Demand

**What it is.** The display stops when the picture stops. A static page refreshes 0 times per second, and only the part of the screen that changes is redrawn. V1 introduced this on the Thread Director page ("The display pipeline drops below the industry's 1Hz floor — to zero"; "A static page costs the display engine nothing at all"). V1 has no page for it.

**Why it earns its own page.** It is the most visible battery feature on the platform, and Intel has a decade of lineage to build on. The V2 mechanics (Display tile V2 thread) make it real end to end, from 2D Kanvas through the display tile to the panel.

**Lineage (precedent).** Intel ships Panel Self Refresh 2 and Panel Replay, Intel Low Refresh Rate, Seamless DRRS and Intel Smart 2D Display Technology (Core Series 3 datasheet). Apple Watch Series 5 drops from 60 Hz to 1 Hz with LTPO. BOE and Intel showed a 1–120 Hz laptop panel in 2024, with BOE claiming up to 65% lower screen power. Every one of these stops at 1 Hz or at a full-frame refresh. Eventide goes to 0 Hz, per block.

**V2 technologies featured**
- V1: System Quiescence (refresh on demand plus the tickless OS, coordinated by the Thread Director); True Tile Power-Cut.
- PROPOSED (Display tile V2): D1 damage-tracked refresh in 64 × 64 blocks; D2 panel hold storage; D4 per-block rate ladder; D5 damage-only link transport; D6 link park (wake ≤ 100 µs); D12 panel replay on a late band.
- PROPOSED (Display tile V2, round 2–3):
  - D11 scan start from idle, idle to first line: ≈ 40 µs from Hot standby, ≈ 115 µs from Deep, so ≤ 0.12 ms worst case. 0.15 ms stays the published ceiling. Third-party panels take about one frame to leave self-refresh (16.7 ms at 60 Hz). Link precedent: eDP ALPM fast wake, about 42 µs.
  - D13 In-Pixel Hold: 1,000 s hold, 0.94 µW keep-alive on a 16K panel (replaces D2's 60 s). It keeps a ≥ 36× leakage margin even at 85 °C. Small panels use SRAM in the pixel and hold indefinitely.
  - D14 Hot-Standby TCON: the panel wakes in ≤ 10 µs, at about 1.2 mW Hot or 40 µW Deep.
  - D15 Event Scan: the panel returns to 0 Hz as soon as the damage queue is empty. There is no frame while nothing changes.
  - D16 Lane Ladder: the link powers ×1, ×4, ×16 or ×48 lanes to match the damage. Static: 0 lanes. Typing: ×1.
  - D19 Zone Hints: the display tile hands XCD-LED's Meridian controller the peak level of each damaged zone. In an example with 2% of zones at peak, backlight power is about 93% lower than driving every zone at peak.
  - Power by scenario, 16K-class panel (Display power table):
    - Static desktop: a static screen is in Deep standby (coordinator ruling, follows V1). The display tile is power-cut, so the whole display path is the panel's ≈ 41 µW (TCON Deep 40 µW + 0.94 µW hold). The Hot window applies only for a short time after input (0.5 s by default, 0.25–2 s set by HWTD): ≈ 4.3 mW with Display's proposed default, Hot ×1 with an L0p-style ramp (one lane ready, three lanes warm). Display's first version, with the link held at ×4, was ≈ 9.7 mW. (Display round 6–7; replaces the earlier 1.7 mW Hot / 51 µW Deep.)
    - Typing: about 6 mW of link power on one lane.
    - 24 Hz video in a quarter of the screen: about 60 mW of link power.
    - Scrolling: about 1.45 W of link power.
- PROPOSED (2D Kanvas V2): K1 damage and tile elimination feeding Panel Replay; K7 scroll as a layer offset (0.9–2.4 mW); K8 cadence telemetry to HWTD.
- PROPOSED (2D Kanvas V2, round 12): composition for an 8-hour desktop day costs 0.10 Wh at 4K and 1.12 Wh at 16K. With the Q5 always-on 06E part, it falls to 0.07 and 0.97 Wh. A Druid that HWTD cuts and wakes every frame would use 4.5× (4K) to 6.9× (16K) more. These figures replace the earlier 0.68 Wh, which predates the rule that Druid never stays awake.
- PROPOSED (2D Kanvas V2, round 13):
  - Retained power falls from about 5 mW to 0.26 mW at 4K (0.28 mW at 16K). State sits in 06E 0.2 V retention cells, and a small always-on micro-core handles wake.
  - Office work at 4K: 2DKR 0.46 mW, against 6 mW for a Druid cut per frame, so 13×.
  - Page load, first byte to final pixel: 1.06 mJ, against 28.0 mJ for a Druid cut per paint, so 26×.
  - Round 13 does not restate the 8-hour day, so the 0.10 Wh figure above is from round 12. It is now an upper bound, since the retained part it assumed has fallen about 19×.

**New technologies, with figures (all PROPOSED, page-level additions not in the Display or 2D Kanvas lists)**

*R1. Panel-side blink.* The text caret, a blinking cursor and the clock colon blink inside the panel from a stored sprite. Nothing on the chip wakes for them.
- A blinking caret otherwise forces about 2 updates per second on an idle page (Windows default caret blink time 500 ms, per [The Old New Thing](https://devblogs.microsoft.com/oldnewthing/20240916-00/?p=110272); precedent). With R1: 0 chip wakes, 0 link traffic.

*R2. Content-rate video.* A video region refreshes at the video's own rate, and the rest of the screen stays at 0 Hz.
- Example: a 1280 × 720 video window on a 3840 × 2400 laptop panel at 23.976 fps is 10% of the panel. Drive work is 4.0% of a full 60 Hz refresh. (computed: 0.10 × 23.976 / 60)
- Precedent: VESA MediaSync matches the 10 most common video rates, 23.976 to 60 Hz, with no 3:2 pull-down. R2 does the same per region.

*R3. Framebuffer reads avoided.* At 0 Hz the display tile stops reading the frame from memory. A 3840 × 2400 panel at 60 Hz reads 2.2 GB/s at 32-bit colour and 6.6 GB/s at Eventide's 96-bit colour. At 0 Hz: 0 GB/s. (computed) This lets the memory side drop to its lowest power state with the screen on.

*R4. Quiescence count.* The page counts wakes, not only watts. A classic 60 Hz desktop wakes the display pipeline 60 times a second. On a static page, Eventide wakes it 0 times. The next input reaches the first line in about 40 µs from Hot standby, or about 115 µs from Deep (Display D11). A keypress reaches the photon in about 0.14 ms with 2DKR speculative echo, or about 0.29 ms through the app (2D Kanvas round 13, with D25 Priority Band Insert).

*R5. Refresh on Demand Certified panels.* Panel requirements, proposed:
- hold 1,000 s within 1 LSB (D13), or indefinitely on SRAM-in-pixel panels
- block-addressable update (D1, D15)
- panel-side blink (R1)
- Hot-Standby TCON wake in ≤ 10 µs (D14), so the first line arrives within 0.15 ms (D11)

Tier names to Francis.

**Honest scope.** Refresh on demand saves drive, link, display-engine and memory power, and keeps the system asleep. It does not cut emission: light still costs power on an OLED or micro-LED panel and a backlight still costs power on an LCD. The page must not imply that a lit screen costs nothing.

**Sources.** V1: Thread Director (Refresh On Demand, System Quiescence, Supersaver "Screen at 0Hz between page turns"). V2: Display tile V2 `tiles/display/README.md` (D1–D12); 2D Kanvas V2 `SUMMARY.md` (K1, K7, K8). Precedent: [Intel Core Series 3 display power technologies](https://edc.intel.com/content/www/us/en/design/platforms/core-processor-series-3-datasheet-volume-1-of-2/display-power-savings-technologies/), [iFixit, Apple Watch LTPO](https://www.ifixit.com/News/apple-watch-ltpo-always-on-display), [BOE and Intel Winning Display](https://forums.tomshardware.com/threads/boe-and-intels-winning-display-reduces-power-consumption-by-65-using-ai-driven-1-to-120-hz-dynamic-refresh.3855003), [TFTCentral on VESA MediaSync](https://tftcentral.co.uk/articles/updated-vesa-adaptivesync-certification-scheme-and-logos-our-take-and-analysis).

Round 3 sources: Display `tiles/display/README.md` D11, D13–D16, D19, D25 and the power table; 2D Kanvas `round-12.md` §2 and `SUMMARY.md`.

**What has to come true**
- The panel maker builds D13 (an IGZO gain cell per subpixel at about 1,026 PPI) and D14 (Hot-Standby TCON). Without them, a third-party panel still reaches 0 Hz through PSR-class self-refresh, but each wake takes about one frame.
- R1 needs a sprite store and a blink timer in the panel TCON. Their size is not yet known.
- The OS and apps report damage regions, not full-window redraws. K1 needs this for the per-block figures.
- HWTD's Hot/Deep policy holds: Hot for 2 s after input, then Deep. The display tile's standby figures still have to be checked against the 14A-E clock sheets.
- The page states emission power honestly (see Honest scope).

**Note for the coordinator.** The Display tile V2 doc says "Refresh-on-demand is not in V1". V1 does have it, on the Thread Director page (quoted above). Flagged, not edited.

---

## 3. Intel gaming features: V2 additions

**What it is.** A page on what Eventide V2 adds for games. V1 already names XeSS 5.0, XeFG 3.0, Xe-MFG 2.0 and XeLL Pro+ (hub). They appear here only as the base the V2 additions build on. Xe-sync (pitch 1) is the display half of this story.

**V2 technologies featured, with figures (KEPT unless marked)**
- **Gaussian splat engine.** Gaussian mode added to the raster processing elements: each element gains 2 adders, 1 multiplier and 1 exponent unit, and reuses 9 adders and 9 multipliers from the triangle path. Precedent (GauRast, 2025, against a Jetson Orin NX at 10 W): splat raster about 23× faster with about 24× better energy efficiency, about 6× end to end; +21% rasterizer area, about 0.2% of the SoC. Games can mix captured splat scenes and meshes at full rate.
- **Hardware shading cache in the 512 MB GPU L3.** Shaded surface patches are reused across frames until lighting, material or view changes: about 1.5 to 3× shading throughput where shading is coherent over time. The 512 MB stacked L3 per tile is the kept V2 cache, replacing V1's 24 MB tile L3. Kache Kore's 4 GB (V1 L4) sits behind it.
  - Where it is decided: Elementalist `targets.md`, section "Feed-gap fixes (all kept by Francis, Dec 15 2026)", line "512 MB stacked SRAM L3 per GPU tile". The Elementalist `README.md` records "every coordinator ruling and proposal in these Elementalist notes is approved and counts as Kept" (Francis, Dec 16 02:31 PH) and "Lock elementalist." (Francis, Dec 17 02:27 PH). `tile-area.md` carries it in the canon E1080 stack B6c as the 06E L3 die (512 MB).
  - Scope: the 512 MB is decided for the E1080-class die (GX1: E1080, E1070, E1060). The L3 sizes of the smaller dies in `die-plan.md` (GX2 128 MB, GX3 64 MB, GX4 32 MB, GX5 24 MB) sit in a column headed "L3 (proposal)", so the page treats them as proposed.
- **Stochastic texture filtering** in hardware: 1 texel instead of 8 for trilinear (NVIDIA 2024 reported 2.9×). Enables on-sample neural textures, about 85% less texture memory.
- **Lossless compression on every memory path**, about 1.3× effective bandwidth (RDNA 4 reported about 25% less fabric traffic).
- **Hardware streaming loop and GDeflate/Zstd decompressor:** sampler feedback to decompressor to tiled pages, with no shader or CPU round trip.
- **Hardware order-independent transparency** in the bin buffer; full-rate 16× anisotropic filtering.
- **Late warp, beam-raced slice warp, direct input path, hardware XeLL** (display tile). Precedent for late warp: Reflex 2 Frame Warp, 56 ms to 14 ms in THE FINALS.
- PROPOSED: instant clock ramp and scan-order sliced rendering.
- Cross-links (PROPOSED, other threads):
  - Display D22 Stereo Pair: both eyes of a VR headset scan within one line of each other, and each eye refreshes on its own schedule. The bandwidth is 7.64 Tbps uncompressed (2 × 8K at 1200 Hz, 96-bit), or 1.27 Tbps with VRV2 6:1. Conflict C9 is still open for Francis.
  - Klangkerne rounds 6 and 8 are the audio half of low-latency play. A head turn reaches the ear in about 0.36 ms on a wired headset with the per-sample Stream profile (0.53 ms with look-ahead, round 8), down from round 6's 1.3 ms. The sound field is rotated to the head pose predicted for the moment the sound reaches the ear, which leaves an error of about 0.005°. The minimum audible angle is about 1°. A Wi-Fi headset takes about 4–6 ms, with about 0.1° of error.

**Key claims for the page, laptop gaming on Druid with Quick Scan (round 5, PROPOSED).** Model estimates from the Druid V2 thread (`druid/round-5-figures.md`, PR 576), for a D390 V2 laptop at 22 W, Cyberpunk 2077 Ultra 1080p, median band. Druid's own numbers are its thread's; this list only puts them next to Xe-sync. All are model estimates calibrated on today's Arc B390, not measurements.
- **Frame rate.** Native 108 fps. XeSS 5.0 Quality 163 fps. Xe-MFG 2.0 from that base: 269 fps at ×2, 344 at ×3, 399 at ×4.
- **Even frames.** Display-tile flip metering (KEPT) puts each generated frame in its slot within one scan line, 86.8 ns (Xe-sync XS6). At ×4 the slot is every 2.51 ms. Software pacing today jitters by an assumed 0.5–2 ms.
- **Fit to the panel.** ×2 on a 240 Hz panel (4.167 ms slots), ×4 on a 480 Hz panel.
- **Input to photon** (HID poll 62.5 µs, direct input path 35 µs, game CPU 4 ms assumed, Druid frame, Quick Scan to mid-screen 0.42 ms, panel 0.1 ms; XeLL keeps no frame queued):
  - Native: 13.8 ms.
  - XeSS Quality: 10.7 ms.
  - XeSS Quality + Xe-MFG 2.0 (Druid round 5 §J, PR 588). Extrapolation holds no base frame. Interpolation holds one. The player chooses, and the page shows both:

    | Mode | Output | Extrapolation | Interpolation |
    |---|---|---|---|
    | ×2 | 269 fps | 12.0 ms | 19.5 ms |
    | ×3 | 344 fps | 13.3 ms | 22.1 ms |
    | ×4 | 399 fps | 14.6 ms | 24.7 ms |

    Druid round 8 (§M, D19 band-raced rendering, PROPOSED) brings ×4 extrapolation down to 12.4 ms. With XeLL starting the CPU frame just in time, it reaches 8.5 ms. The 14.6 ms above is the conservative figure. In a latency-optimal esports mode (no frame generation, no XeSS, D19 on), CPU-bound titles reach about 2.75–3.6 ms input to photon.

  - Camera turn through the late-warp engine (display tile, KEPT): about 0.7 ms.
  - Reference: a B390 laptop today, native 47.7 fps with one queued frame on a 60 Hz LCD: about 60 ms.
- **What Quick Scan adds.** Every frame crosses the link in 0.833 ms at any frame rate, so the bottom of the screen is never a full frame period behind the top. At the native 108 fps, the scan takes 0.83 ms where classic pacing would take 9.26 ms, so the bottom row arrives 8.4 ms sooner. (computed) A laptop panel runs Quick Scan on PCIe 6.0 ×16 with iDP-Pack (XS3 link table).
- **What the figures support (not a headline).** A thin laptop at 22 W plays Cyberpunk 2077 Ultra at 1080p at 163 fps with upscaling, with about 11 ms input to photon. Today's B390 laptop takes about 60 ms.
- **Low end (Druid round 13, PROPOSED).** Below about 9 W, Druid runs all cores at the 0.20 V floor for part of each frame and then cuts the whole stack (D16). That gives a straight line of about 7.6 fps per watt from 0.5 W to about 9 W, against 4.9 fps/W at 22 W.
  - Cyberpunk 2077 Ultra 1080p (median band): about 23 fps at 3 W and 38 fps at 5 W (about 39–62 fps with XeSS Quality). One frame renders in 14.8 ms at 3 W.
  - Against V1 at the same power: about 1.7–1.8× at 1–5 W, 2.2× at 8 W, 2.55× at 22 W.
  - The smallest Atom (A3, 3 W SoC base) runs real AAA games, not only casual 3D. Casual 3D titles fit under about 2.4 W even at 120 fps.
- **Frame generation claim the figures support.** 399 fps at ×4 with 12.4 ms input to photon by extrapolation with band-raced rendering, or 14.6 ms conservative. That is about a quarter of today's B390 laptop at native 47.7 fps (about 60 ms).

**Trade-off.** Splat and shading-cache support costs about +0.5 to 0.7% of the Elementalist tile, still under the High-NA field (kept, Dec 15). The shading cache and splat primitive need engine and API support (driver V2 notes).

**What has to come true**
- Engines adopt a splat primitive and shading-cache hints through the NewGen driver and API (driver thread).
- Shading must stay coherent over time for the 1.5–3× gain. Scenes with fast-changing lighting gain less.
- Stochastic filtering and neural textures need content authored for them. Older games keep full trilinear and anisotropic filtering at full rate.
- Klangkerne's figures need headsets with an 8 kHz gyro stream on an isochronous link (shipping MEMS parts reach about 6.4 kHz).
- Francis rules on C9 (stereo 8K at 1200 Hz) before the page quotes VR bandwidth.
- Druid's round 5 figures hold up when measured. They are model estimates calibrated on B390 benchmarks, and the 1440p column rests on an assumed pixels^−0.8 scaling.
- The game's own CPU time (4 ms assumed) stays small. It is the largest single step in the input-to-photon chain after the GPU frame.

**Sources.** V1 hub (XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+); V1 Elementalist (cache hierarchy: L2 12 MB/tile, L3 24 MB/tile, Kache Kore 4 GB L4). V2 Elementalist: `gaming-extras.md`, `targets.md`, `tile-area.md`, `die-plan.md`, `api-feature-audit.md`, `README.md`; Display D22; Klangkerne `round-6.md`; Druid `round-5-figures.md` (PRs 576, 588 §J, §M), `round-13-low-end.md`. Precedent: [GauRast (arXiv 2503.16681)](https://arxiv.org/html/2503.16681v2).

---

## 4. Efficiency: phone battery life in a laptop

**What it is.** The story page for Eventide's efficiency. Design goal (Francis): even the strongest laptops get phone battery life when browsing, watching video or in meetings. The standard laptop envelope is a dynamic 0.5 to 15 W curve, heavily weighted toward 0.5 W. Power and clocks adapt to the environment through AFFINITY and HWTD. Every chip idles below 1 W.

**Why it earns its own page.** V1 tells this story in pieces: Darkmont's 1 to 5 W system draw, Lunar's 1.2 to 8 W range, Supersaver at 0.5 to 5 W, and "A Day In The Life" at 0.8 W reading on a train. No V1 page puts the chain together, and V2 adds the energy work that closes it.

**Design goal and current figure (both stated, per coordinator)**
- Goal (Francis): at 5 W total platform power, all office work at last-generation P-core speed.
- Current figure: the Lunar ledger reaches 2.8 to 4.3× perf/W over the V1 parity point. The low end is still short of the goal; levers F, G, H, I and K are not yet sized.

**Runtimes by use, itemised (Eventide families rounds 4e–4f, PRs 637 and 656, PROPOSED).** Every system line is itemised. The figures use the Display tile's panel figures (4K video panel 0.40 W, Display round 10, PR 650) and Media round 5's codec cuts (PR 639), with reference-frame reads counted.
- 16-inch laptop, 70 Wh: browse about 109 h, 4K video about 105 h, video call about 63 h.
- 14-inch laptop, 99 Wh: browse about 183 h, 4K video about 172 h, video call about 98 h.
- Chip power for browse / video / call: 73 / 162 / 199 mW. Round 4e had 73 / 209 / 315 mW.
- Against a flagship phone's ~38 h of video: 1.7–4.8×.
- Video call update (families round 4g, PR 681): Media round 8 (PR 673) cuts the call path (camera link receiver, ISP, segmentation, encode) to 19.8 mW. A sourced camera sensor, the OmniVision OV02C at 82.2 mW active per its product brief, replaces the 300 mW assumption. Chip power for a call is 146 mW. Call runtime: about 86 h on 16 in / 70 Wh, about 121 h on 16 in / 99 Wh, about 139 h on 14 in / 99 Wh. No V1 change. The camera figure is for the sensor's 1080p60 top mode, so it is an upper bound for a 1080p30 call. Against the phone's ~38 h, the range is now 2.3–4.8×.
- Francis option, MFX M2: a V1 change that takes the AV1 8K120 peak from 1.0 W to about 0.48 W. Video chip power falls to 114 mW, and video runtime rises to about 114 h (16 in / 70 Wh) and about 189 h (14 in / 99 Wh). This is his call.
- **Current figures, round 4h (families thread, PR 704, PROPOSED).** These supersede the lines above. The active base now sits on the round 3h deep idle, Killer wake energy is about 60 µJ (Killer round 4), and Klangkerne Trickle is about 1.25 mW (round 11). No V1 change.
  - 16-inch laptop, 70 Wh: browse about 112 h, 4K video about 109 h (Kache ring), video call about 88 h.
  - 14-inch laptop, 99 Wh: browse about 190 h, 4K video about 178 h, video call about 142 h.
  - Chip power for browse / video / call: 57 / 143 / 131 mW. The whole laptop draws 0.52–0.80 W, and the panel takes 54–75% of it.
  - Against the phone's ~38 h of video: 2.3–5.0× (computed).
  - MFX M2 cuts 4K60 decode from 93 to 45 mW. Its hours have not been re-run on the round 4h base.
- **Current figures, rounds 4i–4j (families thread, PR 714, PROPOSED).** These supersede round 4h. Each panel line now names its row in the Display tile's own table (round 10, PR 650): office at 200 nits (0.47 W on 16 in, 0.37 W on 14 in) for browse and calls, full-screen video at 300 nits (0.40 / 0.32 W) for video, with each use's own refresh rate swapped in. Round 4j adopts ZAM M1 (Francis); chip power is unchanged at 57 / 143 / 131 mW.
  - 16-inch laptop, 70 Wh: browse about 111 h, 4K video about 106 h, video call about 87 h.
  - 14-inch laptop, 99 Wh: browse about 191 h, 4K video about 174 h, video call about 143 h.
  - Against the phone's ~38 h of video: 2.3–5.0× (computed).
  - Brightness decides it: browsing on 16 in / 70 Wh is about 178 h at 100 nits, 112 h at 200 nits and 71 h at 350 nits (Display D44).
  - Media figures (call path, MFX decode) are pending the new per-tile media reports; Francis rejected the combined media report.

**Battery hours on a 70 Wh laptop battery (computed: capacity ÷ platform power)**
- 0.8 W (V1 Supersaver, reading): 87.5 h.
- 1 W: 70 h.
- 5 W (office-work goal): 14 h.

**V2 technologies featured**
- 06E node: 2.96× perf/W against 14A (V1 said +54%), −35% power against 04A, node factor 1.92× over V1. KEPT.
- Umbra/Penumbra execution in Lunar: −25 to −35% energy per instruction at equal performance. KEPT.
- Both-Edge Clocking on the resonant mesh: −8 to −12% core dynamic power. DECIDED.
- 06E Vmin Ladder (0.20 / 0.25 / 0.30 V), Inversa assist cells at 0.2 V. KEPT.
- Kache Kore IGZO gain-cell tiers on 06E. KEPT.
- Refresh on Demand (pitch 2) and 2D Kanvas: desktop composition over an 8-hour day is 0.10 Wh at 4K, an average of about 12.5 mW (computed), and 0.07 Wh with the Q5 split (2D Kanvas V2 round 12, PROPOSED). Round 13 cuts 2DKR's retained power to 0.26 mW, so office work at 4K costs 0.46 mW and a full page load 1.06 mJ. HWTD shuts Druid off whenever there is no 3D work.
- Static display path on a 16K-class panel: about 41 µW, with the display tile power-cut and the link off (Display power table, PROPOSED).

**New technologies, with figures (PROPOSED)**
- *E1. Whole-platform energy ledger.* One ledger per activity (reading, browsing, video, calls), with every block's share: cores, display, memory, fabric, radios. The page shows the chain, not one core's number.
- *E2. Memory as the lever.* Overnight day-energy studies found memory is the largest lever on every SKU and the display the biggest battery item. The earliest ZAM idle estimate was 6.4 W, and the decided flat self-refresh is about 1.3 W on X9. The ZAM V2 thread (rounds 2–4, PROPOSED) brings idle down per family with three items. Refresh retention bins (Z6) cut refresh about 14×. Refreshing only the pages in use (Z7) cuts it further. A small periphery floor per stack is what remains. All 2 TB stays addressable, and no stack is gated.

| SKU | ZAM stacks | Idle, base floor (5 mW/stack) | Idle, stretch floor (0.81 mW/stack) |
|---|---|---|---|
| C3 / C9 | 2 | 10.6 mW | 2.2 mW |
| U7 | 4 | 21.3 mW | 4.5 mW |
| X9 (2 TB) | 8 | 45.0 mW | 11.5 mW |

- *E3. Event-driven root director.* The Thread Director V2 thread (round 4, PROPOSED) puts the HWTD root at about 0.1–0.3 mW idle, or about 0.04 mW when it runs from the 32 kHz always-on clock between events and accepts a microsecond wake. This replaces the round 1 research estimate of 50–100 mW. V1 HWTD latency is unchanged: a leaf decision stays under 100 ns.
- *E4. Static-screen ledger (new, round 4).* This shows what the chip draws while a page sits still on screen, for example while reading. Every figure comes from a merged V2 round and is PROPOSED. The bottom line is the families thread's single deep-idle figure (round 3j, with ZAM M1, the IGZO access cell Francis chose), which replaces the earlier block sum.

| Block | Figure | Source |
|---|---|---|
| Display path, tile power-cut, link off | ≈ 41 µW (panel TCON Deep + hold) | Display power table (D13, D14) |
| 2D Kanvas retained state | 0.26 mW | 2D Kanvas round 13 |
| ZAM, whole pool | 2.2–45 mW by SKU and floor (table above) | ZAM rounds 2–4 |
| HWTD root director | 0.04–0.3 mW | Thread Director round 4 |
| **Whole chip, deep idle, ZAM M1** | **4.6–13.0 mW at 40 °C, 4.7–13.8 mW at 85 °C (Atom 500 / Core i500 to X9); U7 8.5 / 8.9 mW** | families idle round 3j (PR 714), radios and security included |

  - What this says: with the picture still, the chip side draws milliwatts, against V1's 0.8 W Supersaver reading figure. Nearly all of the remaining platform power is panel light, radios and the sensors. Panel watts per SKU are the open input that decides the hours.
  - For activity, Francis's goal for the LPE cores is 0.15 W for browsing, video and meetings (LPE ledger, PR 399: fits, about 1.5–2 GHz estimated).

**Honest gaps.** Panel watts per SKU are the missing V1 input. The 5 W goal is not met at the low end. ZAM power-down states are needed for the figures above.

**What has to come true**
- The ZAM periphery floor per stack gets a real figure. It now sets the idle total on every family (ZAM round 3 open question 3), and the range is 5 mW base down to 0.81 mW stretch.
- Francis confirms that page-exact refresh (Z7) fits "stacks never gated" (ZAM open question 4).
- Panel emission watts per SKU are set, because the lit screen is the biggest battery item and refresh on demand does not cut it.
- Lunar levers F, G, H, I and K are sized, to close the low end of the 5 W office-work goal.
- The region-of-interest encode and the 0.25 V call path hold (Media round 8 conditions C1–C4), for the call runtimes.
- The Q5 always-on 06E part of 2D Kanvas is decided. Round 13's 0.26 mW retained figure needs its smallest form, the always-on micro-core on the 06E rail.
- The root director's idle figure holds once the clock source is chosen (E3). The 32 kHz option trades a microsecond of wake for about 0.04 mW.

**Sources.** V1: Thread Director (AFFINITY contexts, "A Day In The Life"), Darkmont, Lunar Eclipse. V2: Lunar `ppw-ledger.md`, 06E node notes, FRANCIS-DECISIONS.md, 2D Kanvas `SUMMARY.md`, `round-12.md` and `round-13.md`, Display power table, ZAM `ZAM-V2-ROUND2.md` to `ZAM-V2-ROUND4.md`, Thread Director `v2-notes.md` §3d, families `ACTIVE-LEDGER.md` §2a (PRs 637, 656). Research (not V2): `research-overnight/` day-energy and tile-tech studies.

---

## 5. Accelerator tile: QAT, DSA, IAA, DLB

**What it is.** A tile page for accelerators that V1 already has. QAT, DSA, IAA and DLB are named on the V1 Xeon 500 SKU pages, but no V1 tile page holds them. These are V1 technologies, not new ones. The pitch gives them a tile and a story.

**Why it earns its own page.** DSA is decided for every SKU (Francis, PR 396, Dec 17), so the accelerators now matter on laptops and phones, not only on Xeon. ENQCMD already ships on every UHP and DP core (V1), and the tile gives it a device to talk to.

**What each engine does (precedent, Intel Xeon 4th gen)**
- **DSA (Data Streaming Accelerator):** copy, dualcast, CRC, DIF, fill, compare, delta create/apply, cache flush. About 30 GB/s per device, fabric-limited; 4 devices reach about 90 GB/s. Asynchronous offload beats a CPU copy from about 256 B; synchronous from about 4 KB.
- **QAT (QuickAssist):** compression and crypto. Intel claims up to 95% fewer cores and up to 2× throughput for level-1 compression.
- **IAA (In-Memory Analytics Accelerator):** decompression, filter and scan. Intel claims up to 3× RocksDB performance.
- **DLB (Dynamic Load Balancer):** hardware queue scheduling, with up to 8 priority levels (Intel). Published figures are relative only. An ISCA 2024 study found that DLB clearly outperforms software load balancers, but the host cores still spend many cycles preparing and enqueuing descriptors. Its AccDirect fix cut system-wide host CPU power by 10% at the same performance. It also gave 14–50% more throughput than a commodity hardware load balancer, with comparable p99 latency. Intel publishes no absolute enqueue rate, so Eventide's figure is still to size.

**V2 technologies featured**
- DSA on every SKU. KEPT (PR 396).
- Shares GDeflate, Zstd and LZ4 with the Elementalist V2 decompressor. KEPT.
- PROPOSED: DLB placed inside the Thread Director, so queue scheduling and core scheduling share one brain. This addresses the cost the ISCA 2024 study found: cores enqueue to a HWTD director over the same path HWTD already uses for its <100 ns placement decisions, with no separate descriptor round trip. This pitch estimates the gain at the study's 10% host-CPU power saving or better. Not yet sized.

**New technologies, with figures (PROPOSED)**
- *A1. Engines as cores.* Following "scalability through cores", each accelerator is built from engines that scale per SKU (the Xeon DSA has 4 engines and 8 work queues per device). HWTD powers engines on and off one at a time. Engine counts per family: to size.
- *A2. Copy offload on battery.* On laptops and phones, DSA takes bulk copies and fills, so the UHE and LPE cores can sleep during them. Above about 256 B per asynchronous copy, the offload wins (precedent figure above).
- Tile size: 6 to 12 mm² per full complex (research estimate), with a cut-down complex for client families. To size.

**What has to come true**
- The DSA-on-every-SKU decision (PR 396) carries a client-sized complex, with engine counts per family set.
- The OS and drivers submit work through ENQCMD (V1, on UHP and DP cores) without a kernel round trip, so small copies still pay off.
- Placing DLB inside the Thread Director is ruled on, since it touches V1 HWTD.
- QAT and IAA on client SKUs are a separate call. Only DSA is decided for every SKU.

**Sources.** V1 Xeon 500 SKU pages; V1 Thread Director. V2: Venusmont 4 V2 notes (P6), FUTURE-V2-PAGES.md (DSA on every SKU). Precedent: [DSA analysis on Sapphire Rapids (arXiv 2305.02480)](https://arxiv.org/html/2305.02480v5), [Intel 4th gen Xeon storage engines brief](https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2022-12/storage-engines-4th-gen-xeon-brief.pdf), [DLB performance analyses (ISCA 2024)](https://garbolou.github.io/publication/2024-dlb-isca), [Intel DLB proof points](https://www.intel.com/content/www/us/en/developer/articles/technical/proof-points-of-dynamic-load-balancer-dlb.html).

---

## 6. Platform sensor hub

**What it is.** An always-on sensor hub in the LP Island for the hinge, accelerometer, gyro, ambient light, lid and skin-temperature sensors. It has its own small processor and SRAM, so the LPE cores and LPNPU can sleep while sensing continues.

**Why it earns its own page.** V1 already has a sensor path: "The Hardware Thread Director classifies incoming work and routes background tasks, system telemetry, notification polling, audio playback, and ambient sensor processing to the LPE island." (Darkmont), and "The GNA handles continuous, microwatt-class signal classification — telemetry, audio events, sensor streams — so prediction never sleeps even when the LPNPU does." (Thread Director). The pitch adds Intel ISH lineage on top of that path. The Intel Integrated Sensor Hub (ISH) has been part of Intel SoCs since Cherry Trail: "a dedicated low power co-processor" that offloads sensor polling so the main processor can stay in low-power states longer. V1 also has the LPNPU (SONAR presence, wake-on-voice).

**V2 technologies featured**
- Island Sense Mesh (on-die sensors, shared with HWTD telemetry). KEPT.
- Ageing monitors and idle self-healing (30-year rule). KEPT.
- PROPOSED: GNA batching for sensor data.

**New technologies, with figures (PROPOSED)**
- *S1. Batched sensing.* Sensors fill a FIFO in the hub, and the cores wake only when a batch is ready. A 100 Hz IMU read by a core means 100 wakes a second. Batched to one second, it means 1 wake a second, 100× fewer. (computed)
- *S2. Ambient light to the display tile.* The light sensor feeds the display tile directly, for brightness and colour temperature, with no core wake. Precedent: G-SYNC Pulsar monitors ship an ambient light sensor for the same job.
- *S3. Skin temperature to HWTD.* Chassis skin sensors feed HWTD's thermal model, so fan and clock policy follow what the user's hands feel.
- Size: 0.5 to 1.5 mm² on 06E (research estimate).
- Power, precedent: MediaTek's TINY sensor hub adds under 1 mW for always-on sensing (about 0.26 mA at 3.8 V), and its 2015 version halved its 2014 motion-detection power of about 1 mW. Eventide's hub runs on the 06E LP Island at the Vmin Ladder rails (0.20–0.30 V, KEPT). Proposed hub budget: ≤ 0.5 mW always-on, which matches the newer TINY hub. That is about 0.1% of the 0.5 W bottom of the laptop envelope, and small next to the static-screen chip side of 2.5–46 mW (pitch 4, E4). Not yet sized for 06E.
- Cross-link (Klangkerne round 6, PROPOSED): head-tracking pose is not batched. A headset's 8 kHz gyro stream goes on an isochronous path straight to Klangkerne, where fixed-function fusion takes about 0.05 ms. The hub batches only slow sensors, so S1 never adds delay to head tracking. Pose for speakers comes from the IPU camera at 60–120 fps.

**What has to come true**
- The hub fits in the LP Island power domain and is the last block to sleep, alongside the LPNPU.
- OS sensor stacks accept batched reports (the ISH model on Windows and Linux).
- Hub power is sized. It must stay well under the 0.5 W floor of the laptop envelope, or it undoes the wakes it saves.
- The split between the hub, the LPNPU (presence, wake-on-voice) and the GNA is agreed, so no sensor is read twice.

**Sources.** V1 LPNPU, GNA 5.0 and PSM pages. V2: FRANCIS-DECISIONS.md (Island Sense Mesh). Precedent: [Linux kernel, Intel ISH](https://docs.kernel.org/6.9/hid/intel-ish-hid.html), [MediaTek, TINY System Sensor Hub](https://www.mediatek.com/hubfs/MediaTek%20Assets/Pdfs/White_Papers/TINY-System-Sensor-Hub.pdf). Research: missing-tiles items A2, PH3 and TH3.

---

## 7. Hardware memory tagging

**What it is.** Data-memory safety in hardware. Each allocation carries a small tag, and every load and store is checked against it, which catches buffer overflows and use-after-free bugs. V1 has CET for control-flow integrity and TME-MK for memory encryption, and nothing for data-memory safety.

**Why it earns its own page.** It covers all five core classes on every SKU. It also puts Eventide in line with the x86 standard: Intel and AMD announced ChkTag on October 13, 2025, through the x86 Ecosystem Advisory Group. ChkTag is still being specified, and its tag and granule sizes are not published.

**Precedent figures**
- Arm MTE: a 4-bit tag per 16-byte granule, so tags take 4/128 = 3.125% of memory.
- Measured cost in synchronous (strict) mode, SPEC CPU geomean: Apple M5 1.02× (CPU2017), AmpereOne 1.03× (CPU2017), Pixel 8 performance core 1.56× (CPU2006). Good designs make strict mode almost free; early ones did not.
- Apple Memory Integrity Enforcement (A19 and M5 onward): always-on, synchronous only, covering the kernel.

**V2 technologies featured**
- ECC and scrub on memories. KEPT. Tags share the ECC budget (round 1 ruling).
- PROPOSED: a tag check at the memory controller for every engine, so DMA, GPU and NPU accesses are checked too.

**New technologies, with figures (PROPOSED, both storage options shown)**
- *Default, ECC-shared tags:* tags ride in ECC spare bits, so there is no separate carve-out. Research estimate: about 10% of capacity once ECC strength is held.
- *Alternative, separate carve-out:* 3.125% of memory, 62.5 GB at 2,000 GB (64 GiB at 2 TiB). (computed)
- Performance: Eventide aims for Apple-M5-class strict-mode cost (about 2%) by checking tags in parallel with the L0 and L1 data path. To size.

**Trade-off up front.** This is a cost item: memory capacity in both options, and a small performance cost in strict mode. Francis parked memory tagging on Dec 17 (core cards). This pitch stays parked with it and is here only so the figures are ready if he reopens it.

**What has to come true**
- Francis reopens it. It is parked.
- ChkTag publishes its tag and granule sizes, so Eventide follows the x86 standard and does not invent its own.
- The ECC-shared option keeps full ECC strength; the 10% figure is only a research estimate.
- Tag checks run alongside the L0 and L1 data path so that strict mode costs about 2%, as on Apple M5.

**Sources.** V1: CET, TME-MK (SKU pages), ZAM controller (ECC). Precedent: [Intel, ChkTag](https://www.intel.com/content/www/us/en/newsroom/news/client-computing/chktag-x86-memory-safety.html), [ARM MTE Performance in Practice (arXiv 2601.11786)](https://arxiv.org/html/2601.11786v1), [Apple Platform Security, MIE](https://support.apple.com/guide/security/sec8b776536b). Research: B1, Q17.

---

## 8. LLM context engine (Kache Kore peripheral)

**What it is.** A peripheral on the Kache Kore tile that keeps an LLM's key-value (KV) cache in the IGZO gain-cell tiers, so long conversations stop spilling to ZAM. V1 describes Kache Kore as "4GB bLLC / L4 cache on Intel 04A. Central cache for all tiles. Acts as cache-latency DRAM for the APU — eliminates DRAM round-trips for hot working sets." (hub). V1 does not describe what it does for long contexts.

**Why it earns its own page.** Context length is now the main memory cost of local AI. A page on it shows Kache Kore doing a job no other cache does.

**Figures (computed, Llama-3.1-8B shape: 32 layers, 8 KV heads, head size 128)**
- KV cache per token: 128 KiB at FP16.
- At 128k tokens: 16 GiB at FP16, 8 GiB at FP8, 4 GiB at FP4 (4.5 GiB with block scales).
- The 4.5 GiB FP4 KV cache of an 8B model at 128k is about the size of Kache Kore (V1 hub: 4 GB; V1 SKU pages: 0.5–4 GB by SKU, with no Kache Kore on Atom 500 and Atom Ultra 500).
- Decode reads the whole KV cache for every token: at 1,500 tok/s that is about 7.2 TB/s of KV reads, plus about 6.8 TB/s of FP4 weight reads (8B parameters). (computed)

**V2 technologies featured**
- Kache Kore tiers: SRAM hot tier on 04A, IGZO gain-cell capacity tiers on 06E. KEPT.
- Kache stays central. KEPT.
- XMX5 paged FP4 KV path. KEPT.

**New technologies, with figures (PROPOSED)**
- Where the long-context figure comes from: 2.05×, from 732 to 1,500 tok/s for an 8B model at 128k context, against the kept XMX5 paged FP4 path (GPU side, X9). This is the overnight research run C1 (missing-tiles round 18, `c1_rerun.py`, commit 41a47de on a research branch). It is research, not a merged V2 thread figure. The coordinator accepted it as a pitch figure in round 1. The same run found that moving all of the KV cache into Kache is a loss on X9 at 10 TB/s (0.47×), so placement has to be bandwidth-balanced.
- Merged V2 figures (HNPU V2 rounds 5–7, PRs 590, 598, 611, PROPOSED), Llama 3.1 8B on the HNPU:
  - Decode, lead figure (HNPU round 11, PR 676): about 1,000–1,150 tok/s at W4A8 from the HNPU alone at V1 power. The draft tree is matched to the weight read, using the tree size HWTD already picks. It needs no new hardware. The one condition is that the acceptance length at a 30-token tree is at least 4.4 (the fit gives 4.5–5.0). With LPNPU drafting: about 1,100–1,250 tok/s. The Kache KV spill holds the 1,000+ line out to 32k context.
  - Stretch at W4A8 with 2:4 sparsity (no INT2): about 1,400–1,700 tok/s. Its precedent is Sparse-Llama-3.1-8B-2of4. The moonshot stays INT2 with 2:4 at about 2,000 tok/s.
  - Decode, conservative floor: about 665–745 tok/s at W4A8. That is speculative decoding at an acceptance length of 5.3–5.9, with an assumed 5–15% loss for W4A8.
  - Decode, stretch: about 2,000 tok/s at W2A8 with 2:4 sparsity, EAGLE heads matched to the shipped model and an HWTD-adaptive draft tree. HNPU calls this its least certain figure.
  - Time to first token, 4,096-token prompt: about 0.57 s at W4A8, down to about 0.24 s at W2A8 with 2:4.
  - 70B on X9: decode runs through ZAM's Z4 In-Stack Decode, with the HNPU doing prefill. At W4A8 with TME-MK memory encryption on (V1 runs it on every family): about 2,100 tok/s rated, about 3,540 tok/s stretch (HNPU round 8, PR 633). These replace the earlier 2,500 / 4,890, which now read as figures with encryption off. The ZAM thread's round 11 (merged) proposes an In-Stack Decode stretch of about 11,400 tok/s for 70B INT4 with TME-MK on: 0.09 pJ/bit in the stack, limited by power at 290 W. It is the stretch of the stretch. It needs AES at about 0.5 GHz on 06E at 0.30 V, a 100 mV eye through 9–12 layers, and about 1.3% of the base die for extra XTS engines. The HNPU alone is compute-bound on 70B, at about 390–445 tok/s with a 4 TB/s port.
  - Always-on assistant (LPNPU round 8, PR 633, PROPOSED): a 1B model on the LPNPU averages about 0.45 mW over a busy hour (about 1.1 mW for 3B), with the first word in under 100 ms (about 130 ms for 3B). This would be a fifth LPNPU role. V1 gives the LPNPU three, and the HNPU draft model is the proposed fourth. The role is pending Francis. V1's identity line stays: "Eventide's intelligence layer that never sleeps."
- Trade-off: keeping all of the KV cache in Kache only wins if Kache bandwidth reaches about 24 TB/s. V1 gives no Kache bandwidth, so that number is open.
- Area: the LLM engine additions on the HNPU are about 0.35–0.6 mm² on 04A, 5–8% of a 7.1 mm² tile (HNPU round 7). They are 2:4 sparsity decode, ZAM and Kache read ports, and draft-tree control. The W4A8/W2A8 MACs replace the INT4/INT2 datapath in place. This replaces the round 1 research estimate of 1–3 mm².

**What has to come true**
- Kache Kore reaches about 24 TB/s to the GPU and NPU tiles. V1 gives no Kache bandwidth, so this is the deciding number. Below it, the kept XMX5 paged path through ZAM stays the better route.
- FP4 KV quantisation with block scales holds model quality at 128k context.
- HWTD decides per model which KV pages live in Kache and which in ZAM, so one long chat does not push the GPU's working set out.

**Sources.** V1 Kache Kore (hub), Elementalist XMX5. V2: FRANCIS-DECISIONS.md (Kache tiers). Research: C1, round 18 (41a47de).

---

## 9. Vision and XR processing tile

**What it is.** A tile for head tracking, hand tracking, dense optical flow and pose. It feeds the newest head pose straight to the display tile's late-warp engine, so a headset or XR window reprojects with a fresh pose on every band of the scan.

**Why it earns its own page.** V1's IPU handles camera ISP and the display tile drives VR panels (VRV1/VRV2, stereo BVH caching), but no V1 tile produces pose. Apple built a separate chip for this job.

**Precedent.** Apple R1 (Vision Pro): 12 ms photon-to-photon latency and 256 GB/s of memory bandwidth, for 2 main cameras, 6 world-facing tracking cameras, 4 eye-tracking cameras, LiDAR, TrueDepth and 4 IMUs.

**V2 technologies featured**
- Late-warp engine, beam-raced slice warp and direct input path on the display tile. KEPT.
- PROPOSED (Display V2): D12 band timing, 64 rows per band, 5.56 µs per band at 1200 Hz. D18 offers 75-row bands (6.51 µs) aligned to XCD-LED's dimming zones. D22 Stereo Pair scans both eyes within one line of each other.
- PROPOSED (Klangkerne rounds 6 and 8): head turn to ear in about 0.36 ms on a wired headset with the Stream profile (0.53 ms with look-ahead; round 6's 1.3 ms is superseded), about 4–6 ms over Wi-Fi. The sound field is rotated to the pose predicted for the moment the sound reaches the ear, with an error of about 0.005° wired and about 0.1° over Wi-Fi.

**New technologies, with figures (PROPOSED)**
- *P1. Pose to the warp, per band.* With beam-raced warp, the pose used for any band is at most one band old when it is scanned: 5.56 µs at 1200 Hz with 64-row bands, 6.51 µs with 75-row bands. (computed from D12, D18)
- *P2. Optical-flow engine.* Dense optical flow in fixed function, shared with frame generation and video. Precedent: NVIDIA's Optical Flow Accelerator. To size.
- *P3. One predicted pose for picture and sound.* The tile publishes one pose stream with a predictor. The display tile asks for the pose at each band's scan time. Klangkerne asks for the pose at each sample's ear time. Picture and sound then turn together, from the same estimate. Klangkerne round 6 has already shown that prediction to ear time works. P3 extends the same prediction to the picture and runs it on this tile.
- *P4. Camera pose for speakers.* For speaker listening, Klangkerne takes head pose from the IPU camera, which is 8–17 ms old at 60–120 fps. With prediction, the error stays near or under 1° up to about 15 ms (Klangkerne round 6). This tile does that prediction once for every consumer.
- Area: 4 to 8 mm² on 06E, next to the IPU and LPNPU (research estimate). To size.
- Synergy: the CRT-VR page (Sony lineage) uses the same pose path. Eye-tracking hardware stays off this page (it gets its own future page).

**What has to come true**
- Headsets send IMU data at 8 kHz on an isochronous link, and camera frames reach the tile without going through the OS.
- The Klangkerne thread agrees to take its pose from this tile instead of running its own predictor. Otherwise both run the same predictor, and the duplication is small (about 0.02 mW at 8 kHz).
- The predictor shortens its horizon on abrupt stops, as Klangkerne round 6 specifies, so the picture does not overshoot.
- Francis rules on C9 (stereo 8K at 1200 Hz) for headset bandwidth.
- The split between this tile, the IPU (camera ISP, V1) and the LPNPU is agreed.

**Sources.** V1 IPU, Display tile (VR). V2: Elementalist `api-feature-audit.md` §7b; Display tile V2 D12, D18, D22; Klangkerne `round-6.md`. Precedent: [Apple Vision Pro specifications](https://www.apple.com/apple-vision-pro/specs). Research: A7.

---

## 10. Post-quantum security engine

**What it is.** A hardware engine in the PSM tile for post-quantum signatures (ML-DSA-87) and key exchange (ML-KEM-1024). It runs the decided post-quantum standards at hardware speed.

**Why it earns its own page.** V1's PSM hosts "TPM 2.1" ("Microsoft Pluton 2.1 EGP (In-House) Dual Root of Trust TPM 2.1"). ML-KEM for the Endorsement Key, ML-DSA for Attestation Keys and CNSA 2.0 are hosted on PSM (14A-E tech roster S2 and S3, Francis card, Dec 16). V1's PSM keeps AES-256 master keys, which already stand against quantum attack. The gap is signatures and key exchange: secure boot, firmware signing and attestation.

**Figures (precedent, FIPS 203 and 204)**
- ML-DSA-87 signature: 4,627 bytes. Public key: 2,592 bytes.
- ML-KEM-1024 encapsulation key and ciphertext: 1,568 bytes each.
- Against ECDSA P-256 (64-byte signature, 65-byte key): signatures 72× larger, public keys 40× larger. (computed) The EGP key store and boot chain must budget for this.

**CNSA 2.0 dates (NSA FAQ, primary text read this round)**
- Algorithms: AES-256, ML-KEM-1024, ML-DSA-87, SHA-384 or SHA-512, and LMS or XMSS for firmware and software signing.
- January 1, 2027: new acquisitions must be CNSA 2.0 compliant. December 31, 2030: equipment that cannot support it is phased out. December 31, 2031: CNSA 2.0 algorithms mandated.
- Firmware and software signing is the most urgent category.

**New technologies, with figures (PROPOSED)**
- *Q1. PQC engine.* Precedent: Adams Bridge, the open ML-DSA-87 and ML-KEM-1024 accelerator in Caliptra 2.x. With masking against side channels it is about 1.40 million gate equivalents, or about 0.046 mm² at 5 nm. This replaces the round 1 estimate of 0.3 to 0.8 mm². Area on 14A-E: to size, expected well under 0.5 mm².
- *Q2. Hash-based boot signatures.* LMS verification in the boot ROM path for firmware signing (CNSA 2.0 recommends LMS SHA-256/192).
- *Q3. Masking and zeroize* on every secret operation, following the Adams Bridge countermeasures.

**Trade-off up front.** The engine is a small area cost. The standards are decided, so the hardware that runs them may fall under the existing decision. Whether it counts as a cost item under the zero-cost security rule is Francis's call.

**What has to come true**
- Francis rules on whether the engine falls under the decided standards (S2, S3) or counts as a cost item.
- The EGP key store and boot chain budget for 72× larger signatures and 40× larger public keys.
- Masked hardware holds up in side-channel testing, as Adams Bridge's countermeasures were designed to.
- The boot ROM carries LMS verification before the January 1, 2027 CNSA 2.0 acquisition date. That date applies to the "Government deployable" claim (V1 PSM).

**Sources.** V1 PSM tile (AES-256 key vault, Pluton 2.1, EGP, "Government deployable"). V2: 14A-E `tech-roster.md` S2 and S3. Precedent: [NSA CNSA 2.0 FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF), [PQC key and signature sizes (FIPS 203/204 tables)](https://guptadeepak.com/post-quantum-key-and-signature-sizes/), [Caliptra Adams Bridge spec](https://chipsalliance.github.io/caliptra-web/docs/2.1/hardware/adams_bridge_spec.html).

---

## Not pitched here

- Integrated power delivery (research A4): the per-island on-package regulators are KEPT. A wider on-package power network would extend that decision and belongs to the power workstream.
- Gaming items V1 already names (XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+).
- Druid, 2D Kanvas, Klangkerne, SoRT and Display tile pages: their own V2 threads.
