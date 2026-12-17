# Display Tile V2 (Unified Display Engine), round 1

Status: PROPOSED. Nothing here is decided. Francis decides. Figures are proposals with the arithmetic in `figures.py` (same folder).
Node: Intel 14A-E (V1 Display page). Page: `Intel/Eventide/Tile/Display/index.html`.
Thread: "Design Display tile V2" (round 1 to coordinator).

## 1. V1 framing (read in full, with the surrounding V1 pages)

Pages read: Display tile (primary), 2D Kanvas, Thread Director, I/O tile (Klangkerne/IO page), Elementalist (display sync line), Druid, Eventide hub, tile catalog and tile-size scripts, XCD-LED panel spec, and the X9 and standard SKU pages (iDP rows).

Core point of the tile in V1, kept unchanged in V2:

- Tile name and headline: "Unified Display Engine · Intel 14A-E" / "One Controller. Six Displays. No Limits."
- "A unified display architecture that decouples rendering from presentation. Any GPU can output to any display simultaneously—without MUX switching, without latency, without compromise."
- "The No-MUX Architecture": both the LPiGPU and HPiGPU connect to one fabric so "any GPU [can] render to any monitor simultaneously without arbitration, switching overhead, or latency penalties."
- Hub: "DISPLAY 6 OUT"; 14A-E tile list includes "Display partial logic".
- Tile catalog tagline: "One controller. Six displays. No limits."
- Per-display HDR and VRR: "Each of the six possible displays can operate on its own HDR mode and VRR curve."
- Scan-out stage in the 2D Kanvas page: "STAGE 6 DISPLAY OUT: Direct scanout to panel".
- Thread Director (V1 given, not new here): the latency table lists "Frame-end detection, display tile redirect" at 100–500 ns and "Full tile power-gate (FOveros 2.0)". HWTD power-cutting is a V1 given. V2 uses it and does not pitch it as new.
- I/O tile (V1): "Display Tunnels (iDP / DP 2.1). Frame-locked and preemptive. Any display refresh cycle gets guaranteed latency <100 μs."
- Panel precedent (XCD-LED V1): "Sub-µW idle per shutter cluster" and "Native Refresh Rate 250 kHz. No interpolation."
- Refresh-on-demand is not in V1. V1 has VRR (adaptive sync), which is a rate, not a stop.

Tone for pages stays product voice. Do not use "speculative", "S", "target" or "PROPOSED" in page copy (Francis, Dec 15). Labels stay in this doc only.

## 2. V1 conflicts (flag, not resolved)

| # | Item | V1 says | Conflicts with |
|---|---|---|---|
| C1 | Width | Display page: `16384 × 9600` ("16K math", SKU table) | X9 SKU and XCD-LED: `15,360 × 9,600`. 2D Kanvas V2 notes the same split. |
| C2 | Bandwidth of the 16K@1200 Hz 96-bit stream | Display page: "~4.7 Terabits per second" | Recomputed: 16384 × 9600 × 1200 × 96 = **18.12 Tbps** (16.99 Tbps at 15360). The 4.7 figure is about 3.9× low. |
| C3 | PCIe 6.0 link rate | Display page: "~256 GB/s per ×16 lane" and "~768 Gbps raw… aggregate" | PCIe 6.0 is 64 GT/s × 16 lanes = 1,024 Gb/s = 128 GB/s per direction (256 GB/s both ways). ×16×3 is 3,072 Gb/s per direction, not 768. The "786 Gbps" in the 16K math line also uses the wrong base. |
| C4 | Interface generation | Display page, XCD-LED page: PCIe 6.0 ×16×3. Klangkerne/IO page: iDP over PCIe 6.0 fabric. | X9 SKU: "over PCIe 7.0 ×16×3". Tile catalog: "eDP 2.0 (over PCIe 7.0)". |
| C5 | Protocol name / lineage | Display page: "iDP 1.0 ... an evolution of the eDP standard" and a row "eDP 1.6". | XCD-LED: "eDP 2.5". Tile catalog: "eDP 1.5" and "Intel×Sony eDP 2.0". SKU rows: "in-house eDP derivative". |
| C6 | Primary count | Display page: "Sony XCDLED ... forming a 5-channel display" and "native RGB with independent cyan and yellow subpixels". | XCD-LED page: "RGBMCY 7-PRIMARY" (header) and "6-PRIMARY RGBMCY COLOR SYSTEM" (section). Puretone canon is 6-primary (RGBMCY). |
| C7 | 96-bit colour total | Display page: "32-bit RGB foundation plus 16-bit Cyan and 16-bit Yellow" (= 64 bits) and "96-bit color (RGB+MCY)". The channel table lists R 32, G 32, B 32, C 16, Y 16, A reserved (= 128 bits without A, 160 with A). | Neither 64, 96 nor 128 is the stated 96. The XCD-LED panel is 20-bit tandem (about 22-bit with FRC). |
| C8 | Refresh units | Display page: "16K@1200Hz" (frame rate). XCD-LED: "Native Refresh Rate 250 kHz" (per-pixel update rate, not frame rate). | Needs one definition for the panel and the tile. |
| C9 | Per-eye VR claim | Display page: "per-eye 8K@1200Hz + full VRR" over the same ×16×3 link. | Recomputed: 2 × 7680 × 4320 × 1200 × 96 = 7.64 Tbps against 3.07 Tbps (PCIe 6.0) or 6.14 Tbps (PCIe 7.0). Does not fit even on PCIe 7.0. |
| C10 | Outputs | Display page: "DP 2.1b UHBR20" and "HDMI 2.2". Tile catalog: "HDMI 2.1 FRL". | HDMI version differs. |
| C11 | Standard tier rates | Display page: 16K@1200 Hz is the native path. Most SKUs: 5,120×2,880 @ 240 Hz. U7-575HX, U9-595HX, X7, X9-598HK: 7,680×4,320 @ 480 Hz. Only X9-599HKX / X9-597HX: 15,360×9,600 @ 1200 Hz. | Tiers are consistent with each other; the page does not say which tiers carry iDP 1.0 at 16K. |
| C12 | 2D Kanvas output limit | 2D Kanvas page: "Max resolution 8K60 per output". | Display page: 16K@1200 Hz per output. (Already in Kanvas V2 notes.) |
| C13 | Tile area | `tile-sizes.js`: display box 4.2 mm × 4.8 mm (about 20.2 mm²). | Floorplan V2 table: Display Engine 32.1 mm² (PROPOSED, not V1). |
| C14 | Node | Display page: 14A-E. Hub: "Display partial logic" on 14A-E. | The hub implies some display logic sits elsewhere. Not named. |

Ask (for coordinator): choose C1 (width), C4 (PCIe 6.0 vs 7.0), C6 (6-primary) and C7 (bit count). Recommend 15,360 × 9,600 as the X9 native figure, and 6-primary RGBMCY (Puretone). Confirm PCIe 7.0 only if the X9 link is meant to be 7.0. No change is made to V1 in this doc.

## 3. Proposals (all PROPOSED, all additions to V1)

Figures use the V1 frame: 16384 × 9600 (or 15360 × 9600 when the X9 width is chosen), 96-bit, 1200 Hz. `figures.py` prints every number here.

### D1. Refresh on Demand (RoD)
- Damage-tracked refresh. The frame is split into 64 × 64 px blocks: 38,400 blocks per frame. A damage bitmap of 38,400 bits = 4.7 KB in tile SRAM.
- A static block is not scanned. A fully static desktop has 0 refreshes per second on the panel.
- Power (drive, 6 subpixel drives per pixel at 1 pJ/drive, PROPOSED): full-screen 1200 Hz = 1.13 W. Full-screen 60 Hz = 0.057 W. Static = 0 W. 5% damage at 1200 Hz = 0.057 W. 1% damage = 0.011 W.
- Latency: damage-to-photon worst case is one frame, 0.83 ms at 1200 Hz. A 64-row band scan = 5.6 µs.
- Area: estimate 0.12 mm² for the tracker and bitmap at 14A-E. Sizing to be checked with CACTI 7 (V2 toolbox). Not measured.
- Dependency: needs D2 for the 0 Hz hold. Without D2 the floor is the panel's own minimum rate.

### D2. Panel Hold Storage with keep-alive (the "effectively 0 Hz" floor)
- The panel holds each block's value on a storage node. Keep-alive refresh only when droop reaches 1 LSB (10-bit).
- 60 s hold = 0.0167 Hz keep-alive. Needs leakage ≤ 1.6 × 10⁻⁵ per second.
- 300 s hold = 0.0033 Hz keep-alive. Needs leakage ≤ 3.3 × 10⁻⁶ per second.
- Precedent in V1: XCD-LED "Sub-µW idle per shutter cluster" (held shutters). The storage node is a new panel-side element. Flag as a V1 addition, not a conflict. Needs panel-side confirmation (Sony/ASUS).
- Power at keep-alive: under 1 mW for a full panel (drive energy 0.944 mJ per full frame × 0.0167 Hz = 0.016 mW, before leakage of the storage node).

Round 2: the panel-side mechanism is now named in D13 (In-Pixel Hold, 1,000 s on IGZO gain cells, unlimited on SRAM-in-pixel). Longer holds (coordinator ask, pushed past 60 s): 600 s = 0.00167 Hz (leakage ≤ 1.6 × 10⁻⁶/s); 1200 s = 0.00083 Hz (leakage ≤ 8.1 × 10⁻⁷/s). Each step needs a storage node that is roughly 2–5× tighter on leakage than the step before.

Power by panel class (PROPOSED assumptions: 1 pJ per subpixel drive, 6 drives per pixel; these are not V1 figures):

| Panel class | Static | 1 Hz | 60 Hz | 1200 Hz (full) |
|---|---|---|---|---|
| Phone-class, 1080×2400 | 0 W | 16 µW | 0.93 mW | 0.019 W |
| Laptop-class, 3840×2400 | 0 W | 55 µW | 3.3 mW | 0.068 W |
| 16K-class, 16384×9600 | 0 W | 0.94 mW | 0.057 W | 1.13 W |

Keep-alive at 1 per 1200 s on a phone-class panel is far below 1 µW. The static figure assumes the hold storage holds the frame; the 1 Hz and 60 Hz rows assume the whole panel refreshes at that rate.

### D3. Plane Cores (compose on scan-out)
- Compose-on-scan-out per the 2D Kanvas V2 proposal (PR 474). The display tile takes full-screen layers as planes. Up to 16 planes per output (the 2DKR has 16 layers).
- Composition runs only on damaged blocks. Full-frame, 16 planes at 1200 Hz = 3.0 × 10¹² alpha ops/s. At 5% damage = 1.5 × 10¹¹ ops/s = 0.075 W at 0.5 pJ/op.
- Each plane is a scalable core (Eventide core principle, "scalability through cores"). HWTD schedules each plane core independently.

### D4. Per-block rate ladder (region VRR)
- Each block takes its own rate from 0 Hz to 1200 Hz. Example: a video block at 24 Hz and a game block at 1200 Hz on the same panel.
- A rate change takes effect at the next frame: 0.83 ms at 1200 Hz.
- Extends V1's per-display VRR curve to per-region. V1 is unchanged.

### D5. Damage-only link transport
- Only dirty blocks cross iDP. Uncompressed 16K@1200 Hz 96-bit = 18.12 Tbps. It fits the 3.07 Tbps PCIe 6.0 ×16×3 budget at damage ≤ 16.9%, with no VRV2 compression.
- At full damage, VRV2 needs about 5.9:1 (V1 says "visually-lossless"; ratio is a proposal to test).
- Link power at 6:1 compression, 0.3 pJ/bit (PROPOSED): 0.91 W full frame. At 5% damage: 0.045 W.

### D6. Link park
- Idle iDP lanes drop to a low-power sub-state. Wake ≤ 100 µs (matches the V1 I/O tile display budget).
- The power-gating decision is made by HWTD (V1 given). V2 only adds the link state.

### D7. Retention and cadence telemetry to HWTD
- Per-block hold-time sensors and refresh-cadence counters feed HWTD. Matches Francis's sensor direction (shared HWTD telemetry, Dec 16).
- Sensor area: PROPOSED 0.02 mm² across the panel driver ring. Estimate.

### D8. Secure top layer per output
- Protected content takes one plane (see Kanvas K10). Output protection on that plane only, with ≤ 50 µs added latency. Estimate.

### D9. Display cores
- Each output is a display core. Six outputs = six cores. HWTD assigns outputs to GPU tiles. More outputs = more cores, same as V1 "scalability through cores".

### D10. Scan-line counter and pending-swap hook (cross-tile interface, requested by 2D Kanvas PR 518)
- Per-panel scan-line counter, readable by the 2DKR (and any plane/GPU tile) without a driver round-trip. Latched on the panel timing tick, so the read is a snapshot of one line.
- Line period at 1200 Hz, 9600 lines: 86.8 ns. Frame 0.833 ms.
- Achievable read jitter (PROPOSED, computed): quantisation ±0.5 line = ±43 ns if latched on the timing tick. Read via the HWTD path (≤100 ns V1 decision latency) adds ≤100 ns. Total ≤ 0.15 µs, i.e. 0.5% of the 31 µs budget (one-line lead at 1,000 Hz is 1 ms; 31 µs = 357 lines at 1200 Hz).
- Pending-swap hook at tile granularity: a tile-level flag ("swap pending on panel N at line L") that the 2DKR can arm; the display tile takes the swap at the arm line, with one-frame worst-case latency (0.833 ms at 1200 Hz).
- Interface (PROPOSED): read port returns (panel_id, line, frame_id) in one 64-bit word; arm port takes (panel_id, target_line, swap_token). No new power budget beyond the telemetry path (D7).
- Scalable as cores: one counter and hook per display core (D9).

### D11. Scan start from a 0 Hz idle panel (X2, requested by 2D Kanvas PR 520; reworked in round 2)
- A static panel is at 0 Hz (D1, D13). A new scan starts top to bottom on demand.
- Ruling (coordinator): at 0 Hz the timing generator is parked. It is never left ticking slowly. A warm 1 Hz tick would make the first scan wait up to 1 s, which fails X2. "Parked" here means the counter and scan clocks are stopped; whether the PLL stays locked is the Hot/Deep choice below.
- Round 2 correction: the round 1 figure of 0.15 ms was SoC-side only. It said nothing about the panel. Today's panel TCONs take about one frame to leave self-refresh (PSR-class resync): 16.7 ms at 60 Hz, 8.3 ms at 120 Hz. The panel figure is now given separately, with a named panel-side mechanism (D14, Hot-Standby TCON).
- Real precedent for the link part: the eDP ALPM fast-wake timings used by the Linux i915 driver sum to about 42 µs (20 µs TFW exit + 4 µs PHY wake + 8 µs preamble + 10 µs IO buffer). AUX-less ALPM is about 63 µs plus clock-data-recovery lock (12 µs P2→P0, 50 µs PHY establishment).

| Side | Hot standby | Deep standby | Mechanism |
|---|---|---|---|
| Display tile (SoC) | ≤ 1 µs | ≤ 50 µs | Hot: PLL locked, counter clock-gated. Deep: PLL off, relock. |
| iDP link | ≤ 40 µs | ≤ 65 µs | Hot: CDR state held, ALPM-class fast wake. Deep: AUX-less-class wake. |
| Panel TCON (D14) | ≤ 10 µs | ≤ 50 µs after link | Hot: TCON PLL locked to a held reference, clocks gated. Deep: TCON PLL relocks to the link clock. |
| First line | 86.8 ns | 86.8 ns | One line at 1200 Hz, 9600 lines. |
| **Idle → first line** | **≈ 40 µs** | **≈ 115 µs** | Hot: the three sides wake in parallel on one wake signal. Deep: link first, then panel relock. |
| Third-party PSR-class panel | ~1 frame | ~1 frame | Fallback only. X2 at sub-ms needs a NewGen panel with D14. |

- So X2 holds at ≤ 0.12 ms worst case on a NewGen panel (Deep), and ≈ 0.04 ms Hot. The old 0.15 ms stays as the published ceiling.
- HWTD picks Hot or Deep (V1 HWTD power-gating; not new). Proposed policy: Hot while there was input or a 2DKR beam-race in the last 2 s; Deep after that. The PLL relock energy is tiny (about 1 mW × 50 µs = 50 nJ), so the choice is about latency, not energy.
- Standby power (PROPOSED estimates, to check in the 14A-E clock sheets and with the panel maker): panel TCON Hot ≈ 1.2 mW, Deep ≈ 40 µW. Display tile timing core Hot ≈ 0.5 mW, Deep ≈ 10 µW.

### D12. Panel Replay on late band (X4, requested by 2D Kanvas PR 520)
- A band is 64 rows. Scan time per band at 1200 Hz = 5.56 µs.
- Band deadline = band's first-line time minus 1 µs of slack (PROPOSED). If the band has not arrived, the display tile repeats the previous band instead of tearing.
- Buffer for the previous band: 12.6 MB uncompressed at 96-bit (64 × 16384 × 12 bytes), or 2.1 MB at 6:1 VRV2. This is the one new SRAM cost. Sized in D24: 0.44 mm² for a 16K output at 18A-class SRAM density.
- Visible error of one repeat: 5.6 µs of motion, below visibility.
- Target (PROPOSED): late bands ≤0.1% of bands. At 150 bands per 1200 Hz frame that is 0.15 late bands per frame, or about 1 every 7 frames. The 2DKR load and link budget (D5) must hold this; it is the number to test.

Note for X3 (input to 2DKR within 0.1 ms): not claimed here. IO owns the input path; this tile has no figure for it.

## 3b. Round 2 additions (all PROPOSED, all additions to V1)

Arithmetic for every number below is in `figures.py` (section "ROUND 2"). "Real" marks a published figure; everything else is a NewGen proposal.

### Refresh on demand

#### D13. In-Pixel Hold (the hold pushed past 60 s)
- The panel stores each subpixel's drive level inside the pixel, so a static image needs no data rewrite at all. Refresh on demand then means 0 Hz data refresh. Light output (PWM, shutter timing) runs locally in the panel and costs only what the light itself costs.
- Large panels (laptop, 16K-class): an oxide (IGZO) gain cell per subpixel. Real precedent: imec's capacitor-less 2T0C IGZO DRAM cell shows more than 10³ s retention and more than 10¹¹ cycles endurance, and still over 100 s at 14 nm gate length. LG has mass-produced a 1–120 Hz oxide-TFT laptop LCD (2026) on the same low-leakage principle.
  - Hold 1,000 s: keep-alive 0.001 Hz. Leakage budget ≤ 9.8 × 10⁻⁷ per second (1 LSB of 10-bit per hold). Keep-alive power on a 16K panel: 0.94 µW.
- Small panels (phone, wearable): SRAM in the pixel. Real precedent: Sharp memory-in-pixel LCDs, and an SRAM-embedded PWM micro-LED pixel circuit from NYCU. Static memory does not droop, so the hold is unlimited while powered. The only rewrite is an integrity scrub, proposed once per hour (0.00028 Hz).
- What must come true: the panel maker fits one gain cell (2 TFTs) per subpixel, 12 TFTs per pixel at about 1,026 PPI (V1 XCD-LED pitch, about 24.8 µm). This replaces the generic "storage node" in D2.

#### D14. Hot-Standby TCON (the panel-side wake)
- The panel timing controller keeps its PLL locked to a held reference while every scan clock is gated. On the wake signal it ungates in ≤ 10 µs, in parallel with the link wake. Without it, the panel falls back to the PSR-class one-frame resync.
- Deep standby turns the TCON PLL off (≈ 40 µW) and relocks to the link clock in ≤ 50 µs after the link is up.
- Figures are in the D11 table. Hot ≈ 1.2 mW and Deep ≈ 40 µW are estimates.

#### D15. Frame-free updates (Event Scan)
- Updates arrive as damaged blocks stamped with a target line (D10 interface) instead of whole frames. The panel applies each block when the scan reaches it. With D11 and D13 there is no "frame" while nothing changes: the first update after idle starts a top-to-bottom scan, and the panel returns to 0 Hz when the damage queue empties.
- Worst-case latency from block arrival to photon is one band, 5.6–6.5 µs at 1200 Hz (64- or 75-row bands), plus any wait for the scan to reach that line (≤ 0.83 ms).

### NewGen panel link (iDP)

#### D16. Lane Ladder (iDP electrical)
- iDP's 48 lanes (V1 ×16×3) power up in steps of ×1, ×4, ×16 or ×48 to match the damaged bandwidth, without a retrain. Real precedent: PCIe 6.0 L0p (dynamic link width). Synopsys quotes L0p savings of "several picojoules per bit" on ×16, so this doc uses 4 pJ/bit as the working electrical figure (an estimate).
- Static desktop: link parked, 0 lanes. Typing: ×1. Scrolling at 240 Hz: ×16. Full-screen 16K at 1200 Hz with VRV2 6:1: ×48 (3.02 of 3.07 Tbps, on the edge).
- This does not settle conflict C4 (PCIe 6.0 vs 7.0). With PCIe 7.0 every step doubles.

#### D17. iDP-Light (photonic panel link through the hinge) — flag: changes V1's physical transport
- iDP stays the protocol. The physical layer becomes two optical fibres through the hinge instead of 48 electrical lanes. It reuses FOveros 2.0 building blocks (comb laser, comb-fed coherent receiver, 16-QAM). It is a new use of those blocks off the package, not a change to the locked FOveros 2.0 node.
- Capacity: 16 wavelengths × 112 GBd × 16-QAM (4 bits) × 2 polarisations = 14.3 Tbps per fibre. Two fibres give 28.7 Tbps. That carries 16K@1200 96-bit uncompressed (18.1 Tbps) with 58% headroom and no VRV2. It also fits the stereo 2 × 8K@1200 case (7.64 Tbps, C9) uncompressed.
- Energy target 0.5 pJ/bit for the whole link (PROPOSED; FOveros 2.0 modulator demo is 0.55 fJ/bit, so the laser, receiver and clocking dominate). Full-screen 16K@1200 uncompressed: 9.1 W. With VRV2 6:1: 1.5 W. Scrolling: 1.1 W uncompressed, 0.18 W with VRV2. Static: 0 W.
- Mechanical: 2 fibres instead of about 96 differential conductors through the hinge.
- What must come true: a hinge-rated fibre pair and panel-side photonic receiver from the panel maker, and a 0.5 pJ/bit system figure. This replaces V1's "PCIe 6.0 ×16×3" transport for the panel link, so it needs Francis.

#### Power by scenario, 16K-class panel (16384 × 9600; 15360 is 6.25% lower)
Assumptions: 1 pJ per subpixel drive, 6 drives per pixel; compose 0.5 pJ per op over 16 planes (worst case; a 2-plane game is 8× lower); electrical link 4 pJ/bit with VRV2 6:1; iDP-Light 0.5 pJ/bit.

| Scenario | Equivalent full-frame rate | Panel drive | Compose | Link, electrical | Link, iDP-Light (raw / VRV2) |
|---|---|---|---|---|---|
| Static desktop | 0 Hz | 0 W | 0 W | 0 W (parked) | 0 W / 0 W |
| Typing, cursor (0.5% at 120 Hz) | 0.6 Hz | 0.6 mW | 0.8 mW | 6 mW (×1) | 5 mW / 1 mW |
| 24 Hz video in a 25% window | 6 Hz | 5.7 mW | 7.5 mW | 60 mW (×1) | 45 mW / 8 mW |
| Scrolling page (60% at 240 Hz) | 144 Hz | 0.14 W | 0.18 W | 1.45 W (×16) | 1.09 W / 0.18 W |
| Full-screen game (100% at 1200 Hz) | 1200 Hz | 1.13 W | 1.51 W | 12.1 W (×48) | 9.06 W / 1.51 W |

Full-motion 16K@1200 is a multi-watt link on any transport. That is a dock-class load (V1 AFFINITY scales to the dock). Refresh on demand is what keeps the same panel in single-digit milliwatts on battery.

### HDR

#### D18. Zone-Locked Blocks
- The refresh-on-demand block grid lines up with XCD-LED's V1 128 × 64 dimming zones, two blocks by two blocks per zone. The grid is 256 × 128 = 32,768 blocks (a 4 KB damage bitmap) at either width. The band is 75 rows = 6.51 µs at 1200 Hz.
  - At 15360 wide: zone 120 × 150 px, block 60 × 75.
  - At 16384 wide: zone 128 × 150 px, block 64 × 75.
- This does not settle C1. It only shows that both widths give a clean grid. Offered as an alternative to D1's 64 × 64 grid (38,400 blocks).

#### D19. Zone Hints for Meridian
- V1 says the on-panel Meridian controller does "decode, dithering, layer-split, BFI/FRC, and HDR metadata processing". It stays in charge. While composing, the display tile already touches every damaged pixel, so it sends Meridian each damaged zone's peak level per emission layer. Meridian then does not need to re-scan up to 157 Mpx to set its backlights.
- Size: 128 × 64 zones × 2 layers (RGB and MCY backlights, independent in V1) × 16 bits = 32 KB per full refresh. Only damaged zones are sent.
- Illustrative gain (assumption: 2% of zones at the V1 single-layer peak of 21,000 cd/m², the rest at or below 1,000 cd/m²): backlight power about 93% lower than driving every zone at the global peak. V1 already says zone gating is for power, not contrast; this hands Meridian the numbers sooner.

#### D20. HDR power telemetry to HWTD
- Per-zone light level feeds a panel power and thermal model that HWTD reads (Francis's "sensors all over the chip" direction, shared HWTD telemetry). 16,384 values, at most once per refresh.

### Multi-panel

#### D21. Six-Core Genlock
- One timebase in the display tile. Up to six panels (V1 "Six Displays") stay phase-aligned to within one line, ≤ 86.8 ns at 1200 Hz, for spanned desktops, video walls and dual-screen laptops. Each panel keeps its own HDR mode and VRR curve (V1); genlock is optional per panel.

#### D22. Stereo Pair Mode (V1 VR use case)
- Both eyes scan the same line within one line of each other. Each eye refreshes on demand by itself.
- Bandwidth: 2 × 8K@1200 96-bit = 7.64 Tbps uncompressed, 1.27 Tbps with VRV2 6:1. Conflict C9 stays open for Francis. D17 would carry it uncompressed.

#### D23. Output Budget Arbiter
- The six display cores share the tile's fabric bandwidth. Each core gets a guaranteed slot (V1 I/O tile: display tunnels are "frame-locked and preemptive", < 100 µs), and damage-driven demand is granted on top.
- Example X9 mix: one internal 16K panel, plus 2 × 8K@240 external (239 Gbps each at 30-bit; real DP 2.1 UHBR20 is 80 Gbps raw, so about 3.1:1 DSC), plus 3 × 4K@240 (59.7 Gbps each, inside V1's TB6 160 Gbps).

### D24. Tile budget (new items only, PROPOSED estimates)
SRAM sized at the real Intel 18A macro density of 38.1 Mbit/mm² (HD bitcell 0.021 µm²). 14A-E is newer and V1 says its SRAMs are "optimized for density", so this is conservative.

| Item | Area | Note |
|---|---|---|
| Damage tracker + bitmap (D1/D18) | 0.12 mm² | estimate |
| Replay buffers (D12): 1 × 16K (2.10 MB) + 5 × 4K (0.49 MB each) | 0.96 mm² | VRV2 6:1 storage |
| Plane cores, 16 planes per output (D3) | ~0.8 mm² | estimate |
| Zone hint engine (D19) | 0.05 mm² | estimate |
| Counters, swap hooks, genlock (D10, D21) | 0.02 mm² | estimate |
| Telemetry sensors (D7, D20) | 0.02 mm² | estimate |
| **Total new** | **≈ 2.0 mm²** | about 10% of V1's 4.2 × 4.8 mm (≈ 20.2 mm²) box |

iDP-Light optics (D17) sit on the photonic edge, not on the display tile.

## 4. Open questions (for coordinator)
1. C1 width: 15,360 or 16,384? Recommend 15,360 × 9,600 for X9 (matches SKU and panel).
2. C4 link generation: PCIe 6.0 or 7.0? PCIe 7.0 ×16×3 = 6.14 Tbps, which fits the 16K uncompressed budget at 33% damage.
3. C6: 6-primary RGBMCY (Puretone) vs "5-channel". Recommend 6-primary.
4. C7: what is the bit count for 96-bit colour? Recommend stating the channel layout explicitly.
5. D2 needs a panel-side storage node. Ask Sony/ASUS through the coordinator.
6. D17 (iDP-Light) replaces V1's electrical "PCIe 6.0 ×16×3" panel transport with two fibres. It needs Francis's go-ahead. The iDP protocol itself is unchanged.
7. D13 and D14 need the panel maker: an IGZO gain cell per subpixel and a Hot-Standby TCON. Without them, third-party panels fall back to about one frame of resync.

## 5. Files
- `docs/v2/intel/eventide/tiles/display/README.md` (this file)
- `docs/v2/intel/eventide/tiles/display/figures.py` (arithmetic; run with `python3 -I figures.py`)
