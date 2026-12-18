# Display Tile V2 (Unified Display Engine), rounds 1–18

> **REJECTED (Francis, Dec 18, 11:03 UTC): every unapproved V2 proposal in this folder is rejected for now.** Only Francis's own card picks (README §3q) and HEADLINE.md stand. See [V1-AUDIT.md](V1-AUDIT.md) for the verbatim V1 audit and the list of places this work missed or contradicted V1.

> **REJECTED pitch (Francis, Dec 18) for rounds 1–15 and the first report deck.** Francis rejected all V2 pitches because many assumed the wrong family make-up. Round 16 (§3o) audited the figures against the V1 SKU pages; round 17 (§3p) re-bases them on the V1 family pages, which win where the two conflict. The new report deck is linked in SUMMARY.md.

Status: PROPOSED, except the items Francis decided on Dec 18 (§3q). Francis decides. Figures are proposals with the arithmetic in `figures.py` (same folder).
Node: Intel 14A-E (V1 Display page). Page: `Intel/Eventide/Tile/Display/index.html`.
Thread: "Design Display tile V2". Start with `SUMMARY.md`. Round 11 self-audit: every V1 quote in section 1 was re-checked against the V1 pages and matches (a colon between a V1 heading and its text is ours). Figures superseded by later rounds are marked **[superseded]** where they first appear.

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
- Refresh on demand IS in V1, on the Thread Director page (correction; round 1 wrongly said it was not). V1 wording, verbatim:
  - "Refresh On Demand: The display pipeline drops below the industry's 1Hz floor — to zero. The panel simply does not refresh until content changes. A static page costs the display engine nothing at all."
  - Thread Director feature table: "Display Refresh-On-Demand Coordination".
  - "System Quiescence: Coordinates refresh-on-demand (0Hz display) and the tickless OS idle state — the whole machine goes still between events, and wakes before you notice it was gone."
  - Day in the life (X9 599HKX, "Reading on the train", 0.8W): "Screen at 0Hz between page turns."
  - Related V1 givens on the same page: "True Tile Power-Cut: FOveros 2.0 doesn't clock-gate idle tiles — it cuts their power entirely." and "a dark link leaks nothing."
  - So 0 Hz, HWTD coordination and the tile power-cut are V1 givens. V2 (D1, D2, D11–D15, D25, D26) adds the mechanism, the panel-side hold, wake timing and figures. It does not pitch refresh on demand as new.
  - Tension to note: V1 says a static page "costs the display engine nothing at all". D11/D14's Hot standby keeps the tile's timing PLL locked (about 0.5 mW). Proposed reconciliation: Deep = the display tile is fully power-cut by HWTD (V1 True Tile Power-Cut, 0 W on the tile), and Hot is used only for a short window after input. The panel's own standby (D14) is outside the display engine.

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
- **[superseded by round 10: 15 pJ per write, 3 writes per SDR pixel; 4K SDR full frame 373 µJ]** Power (drive, 6 subpixel drives per pixel at 1 pJ/drive, PROPOSED): full-screen 1200 Hz = 1.13 W. Full-screen 60 Hz = 0.057 W. Static = 0 W. 5% damage at 1200 Hz = 0.057 W. 1% damage = 0.011 W.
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

**[superseded by round 10; multiply by about 7.5× for the SDR route basis, 15× at 6 writes]** Power by panel class (PROPOSED assumptions: 1 pJ per subpixel drive, 6 drives per pixel; these are not V1 figures):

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
| Display tile (SoC) | ≤ 1 µs | ≤ 50 µs | Hot: PLL locked, counter clock-gated. Deep: tile fully power-cut by HWTD (V1 True Tile Power-Cut, 0 W); power-up in microseconds (V1), then PLL relock. |
| iDP link | ≤ 40 µs | ≤ 65 µs | Hot: CDR state held, ALPM-class fast wake. Deep: AUX-less-class wake. |
| Panel TCON (D14) | ≤ 10 µs | ≤ 50 µs after link | Hot: TCON PLL locked to a held reference, clocks gated. Deep: TCON PLL relocks to the link clock. |
| First line | 86.8 ns | 86.8 ns | One line at 1200 Hz, 9600 lines. |
| **Idle → first line** | **≈ 40 µs** | **≈ 115 µs** | Hot: the three sides wake in parallel on one wake signal. Deep: link first, then panel relock. |
| Third-party PSR-class panel | ~1 frame | ~1 frame | Fallback only. X2 at sub-ms needs a NewGen panel with D14. |

- So X2 holds at ≤ 0.12 ms worst case on a NewGen panel (Deep), and ≈ 0.04 ms Hot. The old 0.15 ms stays as the published ceiling.
- Coordinator ruling (follows V1): a static screen means Deep, with the display tile fully power-cut by HWTD (0 W). Hot is never a standing state. It is only an HWTD-held window after input (see "Hot window" below). The PLL relock energy is tiny (about 1 mW × 50 µs = 50 nJ), so the choice is about latency, not energy.
- Standby power (PROPOSED estimates, to check in the 14A-E clock sheets and with the panel maker): panel TCON Hot ≈ 1.2 mW, Deep ≈ 40 µW. Display tile timing core Hot ≈ 0.5 mW; Deep = power-cut, 0 W (V1: "A static page costs the display engine nothing at all").

#### Hot window (length, energy, and the cost of not holding it)
- Hot power while the window is held, first version (PROPOSED estimates): display tile timing 0.5 mW + panel TCON 1.2 mW + iDP link held ready at ×4 (about 2 mW per lane with clock-data recovery held, estimate) 8 mW ≈ 9.7 mW. The link is most of it; see Hot ×1 below.
- Window length: 0.5 s after the last input by default. Typing gaps are usually shorter, so a typing burst stays Hot from the first key to the last. HWTD may stretch it to 2 s or cut it to 0.25 s from LPNPU predictions (V1: "proactive wake from LPNPU predictions").
- **[superseded by Hot ×1, 4.3 mW, below]** Energy per window (×4-ready link, the first version): 0.25 s = 2.4 mJ; 0.5 s = 4.9 mJ; 2 s = 19.4 mJ. Held through typing: about 9.7 mW, which is 1.9% of 0.5 W, the low end of HWTD's power curve.
- **Hot ×1 with L0p-style ramp (proposed default).** The link holds one lane ready (about 2 mW, estimate) and keeps the other three lanes warm but idle (about 0.2 mW each, estimate). Real precedent: PCIe 6.0 L0p changes link width without a full retrain. The ramp to ×4 is estimated at ≤ 5 µs. It starts on the wake signal and finishes inside the 10 µs encode step, so it stays off the critical path.
  - Hot power: tile 0.5 mW + panel TCON 1.2 mW + link 2.6 mW ≈ 4.3 mW (was 9.7 mW).
  - Energy per window: 0.25 s = 1.1 mJ; 0.5 s = 2.15 mJ; 2 s = 8.6 mJ. Held through typing: about 0.86% of 0.5 W.
  - Single-band keypress (one 64 × 75 block) on ×1: transfer 7.2 µs, so the display share is still 29.0 µs (encode 10 + transfer 7.2 + insert slot 7.8 + pixel 4). No ramp needed.
  - Four-block keypress: ramps to ×4 inside the encode step, transfer 7.2 µs, display share 29.0 µs. Without the ramp it would be 50.6 µs on ×1.
  - What must come true: the iDP PHY supports lane warm-idle with a ≤ 5 µs ramp. Real PCIe L0p ramp times are not published in what was read, so 5 µs is an estimate.
- Cost of letting it lapse: the next key wakes from Deep, about +70 µs (115 µs wake against the 45 µs of input and render it can hide inside). Keypress then goes from ≈ 74 µs to ≈ 144 µs at the display boundary, still well under 1 ms.
- When the window closes, HWTD power-cuts the tile and the panel drops to Deep (TCON ≈ 40 µW + 0.94 µW hold).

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
Assumptions: 1 pJ per subpixel drive (optimistic; round 8 section L uses 50 pJ baseline / 15 pJ route and flags C15), 6 drives per pixel; compose 0.5 pJ per op over 16 planes (worst case; a 2-plane game is 8× lower); electrical link 4 pJ/bit with VRV2 6:1 (so the 12.1 W full-screen figure is 3.02 Tbps × 4 pJ/bit; see D27 for the sensitivity); iDP-Light 0.5 pJ/bit. Static row: a static screen is Deep (coordinator ruling, follows V1). The display tile is power-cut (0 W), so the whole static display path is the panel's ≈ 41 µW (TCON Deep 40 µW + 0.94 µW hold). The Hot window (default Hot ×1: tile 0.5 + TCON 1.2 + link 2.6 ≈ 4.3 mW) applies only for a short time after input. These rows are refresh-side power only; the panel's light power is in round 8 section L (≈ 0.4–0.7 W for a static 16-inch laptop panel at 200 nits).

| Scenario | Equivalent full-frame rate | Panel drive | Compose | Link, electrical | Link, iDP-Light (raw / VRV2) |
|---|---|---|---|---|---|
| Static desktop (Deep) | 0 Hz | Panel ≈ 40 µW TCON + 0.94 µW hold; display tile power-cut, 0 W | 0 W | 0 W (off) | 0 W / 0 W |
| Typing, cursor (0.5% at 120 Hz) | 0.6 Hz | 0.6 mW | 0.8 mW | 6 mW (×1) | 5 mW / 1 mW |
| 24 Hz video in a 25% window | 6 Hz | 5.7 mW | 7.5 mW | 60 mW (×1) | 45 mW / 8 mW |
| Scrolling page (60% at 240 Hz) | 144 Hz | 0.14 W | 0.18 W | 1.45 W (×16) | 1.09 W / 0.18 W |
| Full-screen game (100% at 1200 Hz) | 1200 Hz | 1.13 W **[superseded: 8.5 W SDR / 17.0 W six-layer at 15 pJ and 16384 wide; 8.0 / 15.9 W at 15360, round 10]** | 1.51 W | 12.1 W (×48) | 9.06 W / 1.51 W |

**[Panel drive column superseded by round 10.]** On the SDR route basis (15 pJ, 3 writes) multiply it by 7.5: typing 4.5 mW, 24 Hz quarter-window video 43 mW, scrolling 1.06 W, full-screen 1200 Hz 8.5 W at 16384 wide (8.0 W at 15360). Light power is separate (round 8 section L).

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

## 3c. Round 3 (all PROPOSED)

Arithmetic in `figures.py`, section "ROUND 3".

Bandwidth check: 16384 × 9600 × 1200 × 96 = 18.12 Tbps (15360 wide: 16.99 Tbps). The review note's 15.3 Tbps does not match either width at 96-bit. With 18.12 Tbps, D17's 28.7 Tbps leaves 1.58× margin (1.69× at 15360), not 1.9×.

### D13 follow-up: In-Pixel Hold leakage, temperature and area at 16K

**Leakage budget (cells × leakage).** Assumptions: a 5 fF storage node per subpixel and a 5 V drive swing, both estimates. So 1 LSB of 10-bit is 4.9 mV, or 2.4 × 10⁻¹⁷ C.

| Hold | Per-cell leakage allowed | Cells (16384 × 9600 × 6) | Whole-panel leakage | Power |
|---|---|---|---|---|
| 60 s | ≤ 407 zA | 944 million | 0.38 nA | 1.9 nW |
| 1,000 s | ≤ 24 zA | 944 million | 23 pA | 0.12 nW |

Leakage power is negligible. The real limit is whether each cell holds its own charge.

**At 60 °C panel temperature.** Real anchor: CAAC-IGZO FETs show off-state current of about 1 yA (10⁻²⁴ A) per µm of width at room temperature (JSAP 2019). Off-current is thermally activated. With an activation energy of 0.5–1.0 eV, going from 25 °C to 60 °C multiplies it by 8× to 60×.

| Activation energy | Leakage at 60 °C (1 µm cell) | Margin against the 1,000 s budget | Hold time to 1 LSB |
|---|---|---|---|
| 0.5 eV | 7.7 × 10⁻²⁴ A | 3,160× | 3.2 × 10⁶ s (about 37 days) |
| 0.8 eV | 2.6 × 10⁻²³ A | 930× | 9.3 × 10⁵ s (about 11 days) |
| 1.0 eV | 6.0 × 10⁻²³ A | 410× | 4.1 × 10⁵ s (about 5 days) |

So 1,000 s at 60 °C has at least about 400× margin on channel leakage. The limit will come from other paths: gate leakage, and light-induced leakage. IGZO is light-sensitive, and the XCD-LED stack has a UV-pumped MCY layer (V1). The cells must sit under a metal light shield.

**Area and aperture at 16K on an 18-inch laptop panel** (V1 XCD-LED: about 1,026 PPI, pitch 24.76 µm, so 613 µm² per pixel and about 102 µm² per subpixel, assuming six equal subpixels):

| Gain-cell layout | Area per subpixel | Share of subpixel | Aperture cost |
|---|---|---|---|
| Planar 2T oxide (2 × 12 µm², estimate) | 24 µm² | 23.5% | Too high if it sits in the light path |
| Vertical-channel 2T oxide (2 × 4 µm², estimate) | 8 µm² | 7.8% | About 0% when placed under the black matrix |

A 1.5 µm black-matrix border on a 10.1 µm subpixel hides about 28 µm², which is enough for the vertical-channel cell and its light shield. Real precedent for stacking oxide TFTs over an existing backplane: LTPO panels in phones. What must come true: vertical-channel oxide TFTs at display-fab rules, and the panel maker's pixel layout.

### D25. Priority Band Insert (sub-1 ms keypress)
- With In-Pixel Hold every row keeps its value, so a single damaged band can be written out of order. It is slotted between the bands of the running scan, or written alone from idle, without waiting for the beam to come round. It costs one band slot: 7.8 µs at 1,000 Hz (75 rows × 104 ns).
- The D10 counter keeps reporting the main beam. An inserted band is flagged with its own token, so 2DKR beam racing is unaffected.
- This changes X2 ("top to bottom" from idle) for single-band updates only. It needs the 2D Kanvas thread to agree.

**Keypress wake-to-photon at a 1,000 Hz scan, from Hot standby:**

| Step | Time |
|---|---|
| Input reaches 2DKR (X3; IO tile's figure, not this tile's) | 100 µs |
| 2DKR glyph render and compose of 1–4 blocks (2D Kanvas to confirm) | 100 µs |
| Display tile encode and arbiter grant | 10 µs |
| iDP link wake, Hot (runs in parallel with the two steps above) | 0 µs on the critical path |
| Transfer of 4 blocks (64 × 75, 96-bit) on one 64 Gb/s lane | 28.8 µs (7.2 µs on ×4) |
| Priority Band Insert, one band slot | 7.8 µs |
| Pixel write and shutter (V1 250 kHz panel step) | 4 µs |
| **Total** | **≈ 0.25 ms** |

- Without D25 the band waits for a top-to-bottom scan: up to +1.0 ms at 1,000 Hz, so about 1.24 ms worst case and 0.75 ms on average. Sub-1 ms worst case needs D25.
- From Deep standby: the wake takes 115 µs (link 65 µs, then panel relock 50 µs). It starts when the key reaches the IO tile and finishes inside the 200 µs of input and render, so the total does not change.

#### D25 update: X2b agreed with 2D Kanvas (its PR 554, cross-tile-dependencies.md)
- 2D Kanvas agrees to relax X2's top-to-bottom rule for single-band damage groups. Multi-band groups keep beam racing. Its X2b asks for one band updated out of order within 10–50 µs from D14 Hot standby.
- 2DKR's keypress render is about 10 µs (D25 assumed ≤ 100 µs). Key-down reaches 2DKR in 35 µs (Kanvas X3c, via the IO tile).
- Display-side share, from 2DKR handoff to photon, at a 1,000 Hz scan:

| Case | Encode + grant | Transfer (64 × 75 blocks, 96-bit) | Band insert slot | Pixel write | Display share |
|---|---|---|---|---|---|
| 1 block, ×1 lane | 10 µs | 7.2 µs | 7.8 µs | 4 µs | **29.0 µs** |
| 4 blocks, ×1 lane | 10 µs | 28.8 µs | 7.8 µs | 4 µs | 50.6 µs (just over X2b) |
| 4 blocks, ×4 lanes | 10 µs | 7.2 µs | 7.8 µs | 4 µs | **29.0 µs** |

- So X2b holds with ≤ 29 µs, provided Hot standby keeps the iDP link ready at ×4 (D16) rather than ×1. Proposed: Hot = ×4 lanes ready.
- Keypress total with Kanvas's figures: 35 µs (input) + 10 µs (render) + 29 µs (display) ≈ 74 µs at the display boundary. The link's 40 µs Hot wake starts when the key reaches the IO tile and is hidden inside the 45 µs of input and render.
- From Deep standby the wake (115 µs) is not hidden: about +70 µs. HWTD keeps Hot for a short window after input, so typing stays on the Hot path.
- Related Kanvas item X5: 2DKR reads the panel's subpixel layout from the display tile for glyph coverage, and Puretone mapping stays in Meridian. Proposed: the display tile exposes a subpixel layout descriptor per panel (primary positions, per-primary order, read once at attach) through the same read port as D10.

### D26. Event Scan and the 2DKR band deadline (does D15 conflict with D12?)
- No conflict, provided bands commit atomically. The D12 deadline rule stays exactly as the 2DKR expects: band first-line time minus 1 µs. Under Event Scan a band commits only if all of its blocks for that token are present by the deadline. Otherwise the whole band keeps its old content and retries on the next pass or insert slot (D25). A band is never half old and half new, so there is never a tear at a block edge.
- On a NewGen panel with In-Pixel Hold, "repeat the previous band" costs nothing: the pixels already hold it. The D12 replay buffer is then needed only for outputs to third-party panels. The internal 16K buffer (2.10 MB, 0.44 mm²) can be dropped, which cuts D24's new area from about 2.0 to about 1.6 mm².
- Bookkeeping: a 128-band ready bitmap per output (16 bytes), checked once per band.
- At 0 Hz the D10 counter reads back "parked" (line = PARKED, plus the frame id), so the 2DKR knows the panel is not scanning.

### D27. Link energy, codec assumptions, and a fallback that stays on V1's PCIe
**pJ/bit behind the 12.1 W.** 3.02 Tbps (VRV2 6:1 on 16K@1200 96-bit) × 4 pJ/bit = 12.1 W. 4 pJ/bit is an estimate. Synopsys only says PCIe 6.0 L0p saves "several picojoules per bit". Sensitivity: 2 pJ/bit gives 6.0 W; 6 pJ/bit gives 18.1 W.

**What VRV2 6:1 assumes.** Real anchors: VESA DSC is visually lossless at 3:1 (3.75:1 for HDR), and VESA VDC-M at up to 5:1 (30-bit down to 6 bits per pixel). These display codecs run at a fixed bit rate, so the link load stays fixed on any content. On worst-case content (noise, film grain, full-change frames) the rate holds and quality is what gives. A 6:1 VRV2 is above today's best published visually lossless ratio (5:1). It is a NewGen claim that has to pass the ISO/IEC 29170-2 flicker test on noise and full-change frames. Until then, treat 6:1 as the ceiling, not the floor.

**iDP-Pack: the non-fibre fallback on V1's PCIe transport.**
1. Panel-native packing. XCD-LED's V1 native depth is 10-bit per layer, so the six primaries need 60 bits, not the 96-bit container. Packing to 60 bits is lossless with respect to the panel: 16K@1200 drops from 18.12 to 11.32 Tbps. Flag: this touches the unresolved 96-bit layout (C7).
2. Lossless-first coding. Each band is entropy-coded losslessly whenever that reaches the needed ratio. UI and desktop content usually does; noise never does.
3. Visually lossless fallback per band, only when lossless falls short.

| Transport | Ratio needed at 96-bit | Ratio needed at 60-bit (iDP-Pack) | Codec class needed |
|---|---|---|---|
| PCIe 6.0 ×16×3 (3.07 Tbps) | 5.9:1 | 3.7:1 | VDC-M-class (5:1) is enough at 60-bit |
| PCIe 7.0 ×16×3 (6.14 Tbps) | 2.95:1 | 1.84:1 | DSC-class (3:1), and often truly lossless |

- Link power at full-screen 1200 Hz with iDP-Pack plus VRV2 6:1: 1.89 Tbps × 4 pJ/bit = 7.5 W (against 12.1 W).
- This keeps V1's transport and leaves C4 (PCIe 6.0 vs 7.0) open. D17 (fibre) stays the higher-ceiling option for Francis.

### D23 follow-up: Output Budget Arbiter figures
Example X9 mix, all six outputs in full motion:

| Output | Pixel rate |
|---|---|
| Internal 16K@1200 | 188.7 Gpx/s |
| 2 × external 8K@240 | 8.0 Gpx/s each |
| 3 × external 4K@240 | 2.0 Gpx/s each |
| **Total** | **210.6 Gpx/s** |

- Arbitrated resources: plane-core blend throughput, FOveros 2.0 read bandwidth, and replay buffers. Egress lanes are per port and are not shared (TB6 Bandwidth Boost stays with the IO tile, V1).
- Plane cores sized at 1.0 T blends/s (PROPOSED). That is 4.75 planes on average with all six outputs in full motion, and 0.50 W at 0.5 pJ per blend.
- Fabric read, at 4 planes × 32-bit source: 27.0 Tbps. That is 6.0% of V1's 448 Tbps FOveros 2.0 aggregate, and 2.16 W at V1's 0.08 pJ/bit.
- Grants: one window per band (6.51 µs at 1200 Hz). Grant decision ≤ 100 ns. 6 outputs × 128 bands = 768 slots per frame.
- Each output has a guaranteed floor: its mode's compressed full-motion need. Damage-driven demand is granted on top. Priority order: internal beam-raced planes, then stereo VR pairs, then external outputs.
- Overload behaviour: a lower-priority output misses its band deadline and keeps its old band (D26). It never stalls or tears. V1's I/O guarantee of a display refresh cycle within 100 µs still holds for the floor.

## 3d. Round 4: project-wide rules applied to the display tile (all PROPOSED)

These apply Francis's standing rules for every Eventide tile (30-year life, soft errors, temperature range, zero-cost security) to the display tile. Arithmetic in `figures.py`, section "ROUND 4".

### D28. 30-year life
- Chip budget (Francis): 0.1% cumulative failure over 30 years is about 3.8 FIT, and 14A-E's share is 0.8 FIT. Proposed display tile allocation: 0.10 FIT, 12.5% of the 14A-E share. That is about 0.0026% cumulative over 30 years.
- Route, per Francis's rule (no derating, no spare cores): design margin, idle self-healing, and ageing monitors reporting to HWTD.
- Twins only at choke points. The scan timing PLL is one: if it dies, all six displays go dark. Proposed: a twin timing PLL (2 × about 0.02 mm², estimate), with switchover within one frame (0.83 ms at 1200 Hz).
- The iDP PHY needs no spare. A dead lane is mapped out by the D16 Lane Ladder (the link runs one width step lower), which follows Francis's "no spare cores" rule.

### D29. Soft errors
- Per Francis's soft-error rule: ECC and scrub on memories, upset counters to HWTD, and DICE latches only at HWTD, regulator and PLL control.
- Display tile memories: SECDED (72,64) ECC on replay buffers, damage and band-ready bitmaps, and plane-core line buffers. Cost +12.5% of those bits. Replay buffers go from 0.96 to 1.08 mm² (or 0.52 to 0.58 mm² if the internal 16K buffer is dropped per D26). Buffers rewritten every band need no scrub. Held buffers (static desktop) are scrubbed at the panel keep-alive cadence.
- DICE latches: only on the timing PLL control and the D10 counter's control state (PLL control is on Francis's list).
- Panel side, optional: Band CRC readback. At each keep-alive the panel reports a 32-bit CRC per band (128 bands, 512 bytes per panel). A mismatch rewrites that band. This catches a particle strike on a held pixel within one keep-alive interval (at most 1,000 s) instead of leaving it until the next change. It needs a panel readback path, so it is a panel-maker item.

### D30. Temperature range
- The tile: per the 14A-E sheet, it must work across −55 °C to 125 °C junction from outside, with HWTD holding self-heating to Tj ≤ 105 °C. Open: PLL relock time (D11's 50 µs Deep figure) and PHY wake at −55 °C and 125 °C are not yet sized; the 14A-E sheet has no hot or cold device data.
- The panel's In-Pixel Hold at 85 °C (a hot laptop panel), same assumptions as D13: channel leakage rises 26× to 680× from 25 °C (activation energy 0.5–1.0 eV). The 1,000 s hold keeps 36× to 940× margin. Above that, HWTD can shorten the keep-alive interval with panel temperature. It is a telemetry input (D7), not a derating of the tile.

### D31. Security (zero-cost items first)
- Zero cost:
  - Trusted top plane. One of the 16 planes (D3) is writable only by the security tile on PSM (Pluton). The OS uses it for trust indicators such as a sign-in or payment prompt. App overlays cannot draw above it, so phishing overlays cannot fake it. No new silicon: it reuses a plane core and the D8 secure layer.
  - The glitch sensors on the tile are the HWTD telemetry sensors already approved for 14A-E (14A-E SECURITY.md), so they add no silicon.
  - Plane data at rest is already covered by V1 TME-MK in memory. The display tile reads it through the memory controller and adds nothing.
- Cost items, parked as proposed (following the 14A-E rule): iDP panel-link encryption. Line-rate AES at up to 3 Tbps on the internal link is a real power and area cost. It is parked unless Francis wants it. Dock and fibre link encryption is already deferred to the IO tile (V1 record).

## 3e. Round 5: more display technology (all PROPOSED)

Arithmetic in `figures.py`, section "ROUND 5".

### D32. Gamut Fold for RGB outputs — DROPPED (Francis, Dec 18): RGB outputs use a native RGB-only mode
- V1: "On conventional RGB displays (sRGB, DCI-P3), MCY channels are discarded." Discarding M, C and Y clips every colour that the six-primary content put outside the RGB triangle, and shifts hues near those primaries.
- V2: for an RGB output, the tile folds the six-primary signal into the target's gamut instead. Steps: a 6 → XYZ matrix (18 MACs per pixel), then a gamut-mapping 3D LUT (33³ entries, tetrahedral interpolation, about 24 MACs) to the panel's RGB. Total about 42 MACs per pixel.
- Figures at 0.2 pJ per MAC (estimate): 8K@240 = 334 GMAC/s, 67 mW; 4K@240 = 84 GMAC/s, 17 mW. LUT 211 KB per RGB output; five RGB outputs = 1.08 MB = 0.23 mm². The internal XCD-LED panel does not need it: Meridian keeps six primaries.
- This changes V1's "discarded" behaviour on RGB displays, so it needs Francis's OK. It does not change the tile's point.

### D33. Cadence Lock for video
- With refresh on demand, a video region refreshes at the content's own timestamps instead of the nearest scan. Error ≤ one band (6.51 µs at 1200 Hz).

| Content | Frame time | Scans per frame at a fixed 1200 Hz | On-demand error |
|---|---|---|---|
| 23.976 fps | 41.708 ms | 50.05 (drifts) | ≤ 0.016% |
| 24 fps | 41.667 ms | 50.00 | ≤ 0.016% |
| 25 fps | 40.000 ms | 48.00 | ≤ 0.016% |
| 29.97 fps | 33.367 ms | 40.04 (drifts) | ≤ 0.020% |
| 50 fps | 20.000 ms | 24.00 | ≤ 0.033% |
| 59.94 fps | 16.683 ms | 20.02 (drifts) | ≤ 0.039% |

- No 3:2 pulldown, and no skipped or repeated frames on the 1000/1001 rates. Real precedent: eDP 1.5 added a protocol for small frame-rate adjustments during video playback to avoid skipped or repeated frames. Power: a 24 Hz video in a 25% window is about 43 mW of panel drive on the round 10 basis (5.7 mW in the original scenario table, at 1 pJ).

### D34. Present-at-band for games (VRR detail)
- V1 already has VRR with "No upper refresh cap". V2 adds the start rule. When a game presents a frame and the panel is idle (In-Pixel Hold, nothing scanning), the scan restarts at the top within one band: 3.26 µs on average, 6.51 µs worst. If a scan is in progress, the present waits for it to finish (≤ 0.83 ms). That avoids showing part of a frame, which would be a tear.
- Expected present-to-scan wait by frame rate (busy share = fps / 1200):

| Game fps | Expected wait | Fixed 1200 Hz scan, average |
|---|---|---|
| 60 | 24 µs | 417 µs |
| 144 | 53 µs | 417 µs |
| 240 | 86 µs | 417 µs |
| 500 | 176 µs | 417 µs |
| 1000 | 348 µs | 417 µs |

- No low-frame-rate compensation is needed: there is no minimum refresh, because pixels hold (D13).

### D35. Cursor plane on band insert
- One hardware cursor plane per output (a plane core, no new area). Up to 256 × 256 at 32-bit (256 KB); 128 × 128 is 64 KB.
- A cursor move is a small damage group: 128 px tall spans ≤ 3 bands, 256 px spans ≤ 5. Single-band moves use D25 Priority Band Insert.
- Display share per cursor update: 29.0 µs (same as D25). That is well inside one report of an 8 kHz gaming mouse (125 µs), so every report can reach the panel.

### D36. Scan-out writeback (capture, recording, streaming)
- With compose-on-scan-out (D3) no full composed frame sits in memory, so screenshots, screen recording, streaming and remote desktop need a writeback port. The tile writes the composed output back to memory at a chosen size and rate, damaged blocks only, ready for MFX encode. Real precedent: Linux DRM writeback connectors.
- Bandwidth: 4K60 30-bit is 14.9 Gbps raw (0.75 Gbps at 5% damage); 8K60 is 59.7 Gbps (3.0 Gbps); 16K@120 is 566 Gbps (28 Gbps). All small next to V1's 448 Tbps FOveros 2.0 aggregate.
- Screenshot latency: one scan, 0.83 ms at 1200 Hz. Area: a writeback DMA engine, about 0.05 mm² (estimate).
- Protected planes (D8, D31 trusted top plane) are masked out of writeback.

### D37. Scan-out LUT stage (calibration, night light, accessibility)
- Per-output 1D LUT, 4,096 entries × 6 channels × 16-bit = 48 KB per output. Six outputs = 288 KB = 0.062 mm².
- Uses: factory and user calibration, night light (warm shift), colour filters and high-contrast for accessibility. All applied at scan-out, so no app or GPU work is needed and a static screen stays at 0 W.

Round 5 area total: about 0.23 (D32) + 0.05 (D36) + 0.06 (D37) ≈ 0.34 mm². D24 total moves from about 1.6 to about 1.9 mm² (with the internal replay buffer dropped per D26).

## 3f. Round 6 (all PROPOSED)

Arithmetic in `figures.py`, section "ROUND 6".

### Keypress, stated as two paths (with 2D Kanvas's figures)
| Path | End-to-end keypress to photon | Display tile share |
|---|---|---|
| 2DKR speculative echo (Kanvas X3c: key-down goes straight to 2DKR, which draws the glyph into the focused field) | ≈ 0.14 ms | ≤ 29 µs (D25 band insert, Hot ×1) |
| Through the app (the app handles the key, then 2DKR composes) | ≈ 0.25–0.29 ms | ≤ 29 µs |

The display share is the same on both paths. The difference is upstream of the tile. From Deep standby, add about 70 µs to either path (D11, Hot window).

### D13 decay curve and the HWTD refresh trigger
- Model: a constant leakage current discharges the storage node, so code drift grows linearly with time: drift (LSB) = I × t / Q_LSB, with Q_LSB = 2.4 × 10⁻¹⁷ C (5 fF, 5 V swing, 10-bit; estimates). Leakage: a nominal cell at 1 yA (CAAC-IGZO, JSAP 2019) and a tail cell at 100× nominal (a process-spread allowance, estimate). Activation energy 0.8 eV.

Code drift in LSB (nominal cell / 100× tail cell):

| Temp | 1 s | 10 s | 100 s | 1,000 s | 10,000 s |
|---|---|---|---|---|---|
| 25 °C | 4×10⁻⁸ / 4×10⁻⁶ | 4×10⁻⁷ / 4×10⁻⁵ | 4×10⁻⁶ / 4×10⁻⁴ | 4×10⁻⁵ / 0.004 | 4×10⁻⁴ / 0.04 |
| 60 °C | 1×10⁻⁶ / 1×10⁻⁴ | 1×10⁻⁵ / 0.001 | 1×10⁻⁴ / 0.011 | 0.001 / 0.11 | 0.011 / 1.1 |
| 85 °C | 8×10⁻⁶ / 8×10⁻⁴ | 8×10⁻⁵ / 0.008 | 8×10⁻⁴ / 0.075 | 0.008 / 0.75 | 0.075 / 7.5 |

- HWTD refresh rule: refresh interval = min(1,000 s, time for the worst predicted cell to drift 0.5 LSB at the current panel temperature). Panel temperature comes from D7/D20 telemetry.

| Panel temp | Ea 0.8 eV | Ea 1.0 eV |
|---|---|---|
| 25 °C | 1,000 s (cap; the tail cell would take 1.2 × 10⁵ s) | 1,000 s (cap) |
| 60 °C | 1,000 s (cap; 4,630 s) | 1,000 s (cap; 2,050 s) |
| 85 °C | 662 s | 180 s |

- Backstop: D29 Band CRC readback. Any band whose CRC changes (a particle strike, or light-induced leakage, which this model does not cover) is rewritten at once, whatever the timer says.

### D38. Uniformity and aging maps
- Block gain map: one gain per primary per zone-locked block (D18). 32,768 blocks × 6 primaries × 16-bit = 384 KB = 0.083 mm² at 18A-class SRAM density. It is applied at compose, so it costs nothing on a static screen. A per-subpixel map would be 0.94 GB, too big for the tile; fine-grain correction stays in the panel (Meridian).
- Aging counters for the 30-year life rule: 8,192 zones × 2 emission layers × 32-bit on-time × drive = 64 KB. HWTD uses them to raise drive on worn zones within V1's headroom (21,000 cd/m² single-layer peak against typical use), so the panel stays uniform without derating.

### D39. External-output compression
- External outputs use VESA DSC at 8 bits per pixel from 30-bit (3.75:1, DSC's published visually lossless HDR figure).

| Output | 30-bit raw | DSC at 8 bpp | Fits DP 2.1 UHBR20 (77.37 Gbps) | Fits HDMI 2.2 (96 Gbps) |
|---|---|---|---|---|
| 8K@240 | 238.9 Gbps | 63.7 Gbps | yes | yes |
| 5K@240 | 106.2 Gbps | 28.3 Gbps | yes | yes |
| 4K@240 | 59.7 Gbps | 15.9 Gbps | yes | yes |

- This also settles D23's 8K@240 example: it fits UHBR20 at 3.75:1. The HDMI version (C10) stays open for Francis; the numbers fit either way.

### D40. Plane fences across GPU tiles (V1 no-MUX detail)
- V1: any GPU tile can drive any display. With compose-on-scan-out, one band may mix planes from several sources (an E1080 game plane, a Druid video plane, a 2DKR UI plane).
- Each plane carries a ready fence from its source. A band commits only when every plane that touches it has signalled ready (same band-atomic rule as D26). Fence slots: 16 planes × 6 outputs = 96. Fence signals ride the HWTD path (V1 < 100 ns), so they fit easily inside a 6.51 µs band window.
- A late source does not stall the others: its band keeps the previous content (D26) and the other planes' bands proceed.

## 3g. Round 7 (all PROPOSED)

All figures come from `figures.py`, in the ROUND 7 section.

### D40 plane fences under Quick Scan (new-pages XS3, PR 578)
- In Quick Scan, the game plane's fence starts the scan. The whole frame then goes out at the fastest pace the link allows, in 128 zone-locked bands (D18).
- **Fence latch.** Every other plane's fence is sampled once, when the scan starts. Examples are a 2DKR UI plane and a Druid video plane. The scan carries the newest ready frame of each plane, so one scan never shows two frames of the same plane, even when the scan is long.
  - A plane that becomes ready mid-scan goes out in the next scan or in the Event Scan pass that follows.
  - A single-band update, such as a keypress, takes a D25 insert instead.
  - Each scan does 128 bands × 16 planes = 2,048 fence checks. That cost is trivial.
- **Insert during a Quick Scan.** A keypress block costs the game frame 6.66 µs: 0.15 µs of link time for the block plus one 6.51 µs panel band. The keypress waits at most one band slot of the current scan (see the table).

Scan lengths for 16K (16384 × 9600) on PCIe 6.0 at 64 Gb/s per lane. A 15360-wide panel is 6.25% shorter in every row.

| Link mode | Lanes (D16) | Bits per frame | Scan length | Band slot (worst keypress wait) | Highest full-frame rate |
|---|---|---|---|---|---|
| 96-bit raw | ×48 | 15.10 Gbit | 4.92 ms | 38.4 µs | 203 fps |
| iDP-Pack 60-bit, lossless (D27) | ×48 | 9.44 Gbit | 3.07 ms | 24.0 µs | 326 fps |
| iDP-Pack + coding 3.7:1 | ×48 | 2.55 Gbit | 0.833 ms (panel limit) | 6.51 µs | 1,200 fps |
| 96-bit raw | ×16 (HWTD holds the ladder down) | 15.10 Gbit | 14.7 ms | 115 µs | 68 fps |
| iDP-Pack, lossless | ×16 | 9.44 Gbit | 9.22 ms | 72.0 µs | 109 fps |
| iDP-Pack + coding 3.7:1 | ×16 | 2.55 Gbit | 2.49 ms | 19.5 µs | 401 fps |

- Above a mode's highest full-frame rate, Quick Scan stops helping, and Event Scan (damage only) carries the motion instead.
- On iDP-Light (D17), every mode scans in 0.833 ms. PCIe 7.0 halves each scan length (conflict C4, open).
- Nothing here changes D40's rule. The fence latch only fixes when each fence is read.

### D38 map storage and update energy per year
- **Where the maps live.** The display tile is power-cut when the screen is static, so its SRAM copy is lost every time it sleeps. Three places hold the maps:
  - Factory gain map: written once into the panel's own NOR flash and never rewritten. It stays with the panel, so a replaced panel brings its own calibration.
  - Aging counters (64 KB): checkpointed into 8 rotating slots in the same panel NOR.
  - Working gain map (384 KB): rebuilt in system memory from the two above, once a day and at boot. A rebuild costs 47 µJ, or 17 mJ a year.
  - Keeping both maps in retention SRAM instead would cost 37 µW. That would double the 41 µW static display path, so it is rejected.
- **Lazy fetch on wake.** The tile fetches gains only for damaged blocks, along with their pixels. That is 12 B per block against 56 KB of pixels (0.021%).
  - One keypress block costs 0.48 nJ.
  - A full-screen first frame costs 15.7 µJ, and the fetch streams in while the frame is scanning.
- **Counters integrate on change.** The hint engine (D19) averages each zone over 100 ms and adds level × time 10 times a second.
  - That costs 1.05 µW while the screen is on, or 11 J a year at 8 hours a day.
  - Updating every zone on every 1,200 Hz frame would cost 1.3 kJ a year.
  - On a static screen the tile does no work at all. At wake it adds idle time × the last level, which is exact because a static screen holds the same level the whole time.
- **Checkpoints.** The counters are written to NOR every hour and at each sleep, about 18 times a day. Each write is 46 mJ at about 0.7 µJ per byte (an estimate from typical SPI NOR datasheets), so 301 J a year.
  - Over 30 years that is 197,100 writes, or 24,637 per slot across 8 slots. NOR endurance is 100k, so the margin is 4×.
  - A lost hour of counts is 1 hour in 30 years.
- **Total.** About 0.3 kJ a year, or about 0.09 Wh a year, mostly the NOR checkpoints.

### HDR small-window peak path (4,000 nits)
The V1 XCD-LED panel is 18 inches and 16:10 (38.8 × 24.2 cm). Each of its 8,192 zones covers 11.5 mm². V1 rates it at 10,000 cd/m² sustained and 21,000 cd/m² peak on one layer, and tandem mode starts above about 10,000. So 4,000 nits is a sustained level on a single layer for this panel, not a burst. The tile's part, step by step:

1. **Block Max sideband (new).** Each source writes one 16-bit maximum level per 64 × 75 block next to its plane and hands it over with the D40 fence. That is 64 KB for a full plane, and only damaged blocks are sent. Because compose happens at scan-out, the tile cannot see a frame's highlights before it scans. The sideband lets it know them first. With several planes, the tile takes the largest value per zone as an upper bound. Sources must agree to this cross-tile item: GPU tiles, Druid and 2DKR.
2. **Zone hints ahead of the beam.** The D19 hint for each zone row reaches Meridian at least one zone row (2 bands, 13.0 µs at 1,200 Hz) before that row scans, so the backlight is already at level when the pixels land. In the worst case this is 315 Mbps of hint traffic, or 1.26 mW.
3. **Predictive peak budget.** From the hints, the tile predicts the panel's light power for the coming frame and hands the figure to HWTD (D20).
   - At 4,000 nits, assuming 30–80 lm/W panel efficacy (an estimate):
     - 1% window (82 zones): 0.15–0.39 W.
     - 2% window: 0.30–0.79 W.
     - 10% window: 1.5–3.9 W.
     - The other 90% of the screen at 200 nits: 0.66–1.8 W.
   - When HWTD's power curve allows less, the tile rolls highlights off through the D37 LUT stage in the same frame. A panel-side limiter can only react one frame late. The roll-off is ramped over at least 0.5 s so it does not pump, except at a hard power limit.
4. **Heat.** 4,000 nits is below the 10,000 sustain rating, so per-zone heat (D20) does not limit it, and the peak can hold indefinitely.
5. **Tile power.** The tile spends nothing extra at peak. The pixels have the same bit count, compose does the same work, and the link carries the same bits. Only the hints and the sideband are added, at about 1 mW worst case. The watts are in the panel.
6. **Pulse-Sync (XS4).** A 25% pulse at a 4,000-nit average needs 16,000 nits instantaneous. That is above 10,000, so Meridian's tandem mode handles it (V1). The tile's budget counts it the same way.

## 3h. Round 8: external panels (third-party DP and HDMI monitors) (all PROPOSED)

Figures are from `figures.py` ROUND 8. Two of them are estimates: PHY at 3 pJ per line bit and memory reads at 5 pJ/bit. The display tile generates the timing on DP and HDMI, so the D10 scan-line counter and D34 present-at-band still work on these outputs. What an external monitor lacks is hold storage, Event Scan and the 0.833 ms scan.

### E1. Quick Scan on external monitors
- On an Adaptive-Sync (DP) or HDMI VRR monitor, each frame's active lines already go out at the timing of the monitor's highest refresh rate, and the blanking interval stretches until the next frame. Quick Scan therefore comes for free. The scan length is 1 ÷ the monitor's highest rate.
- On a fixed-rate HDMI 2.1 monitor with Quick Frame Transport, QFT gives the same effect at the QFT rate.
- On a fixed-rate monitor with neither, Quick Scan is off. The tile still does present-at-band (D34) beam racing, so changed lines go out as soon as the beam reaches them.

| Monitor highest rate | Quick Scan length | Bottom-of-screen time saved at 60 fps | at 120 fps |
|---|---|---|---|
| 144 Hz | 6.94 ms | 9.7 ms | 1.4 ms |
| 240 Hz | 4.17 ms | 12.5 ms | 4.2 ms |
| 360 Hz | 2.78 ms | 13.9 ms | 5.6 ms |
| 480 Hz | 2.08 ms | 14.6 ms | 6.2 ms |
| 540 Hz | 1.85 ms | 14.8 ms | 6.5 ms |
| NewGen iDP panel (V1 1200 Hz) | 0.833 ms | 15.8 ms | 7.5 ms |

- On external monitors, Quick Scan costs no extra energy. A DP or HDMI link runs at its trained rate the whole time, so sending a frame early only reorders bits that would cross the link anyway, and the frame's memory read is the same size.

### E2. Link Fit (HWTD picks the smallest link per mode)
- When the display mode is set, the tile trains the smallest DP/HDMI configuration that carries the mode at the monitor's highest rate, with DSC at 8 bpp (D39).
- It retrains only when the mode changes, never on the fly. A retrain blanks the monitor.

| Mode | 30-bit raw | Smallest DP link | DSC 8 bpp | Smallest DP link with DSC |
|---|---|---|---|---|
| 4K60 | 15.4 Gbps | UHBR10 ×2, PHY ≈ 60 mW | 4.1 Gbps | HBR3 ×1, ≈ 24 mW |
| 4K144 | 36.9 Gbps | UHBR10 ×4, ≈ 120 mW | 9.8 Gbps | UHBR13.5 ×1, ≈ 40 mW |
| 4K240 | 61.5 Gbps | UHBR20 ×4, ≈ 240 mW | 16.4 Gbps | UHBR10 ×2, ≈ 60 mW |
| 5K120 | 54.7 Gbps | UHBR20 ×4, ≈ 240 mW | 14.6 Gbps | UHBR10 ×2, ≈ 60 mW |
| 8K60 | 61.5 Gbps | UHBR20 ×4, ≈ 240 mW | 16.4 Gbps | UHBR10 ×2, ≈ 60 mW |
| 8K240 | 246 Gbps | does not fit | 65.6 Gbps | UHBR20 ×4, ≈ 240 mW |

- DSC cuts link power by 2.5–4× in every mode that fits without it. HWTD's power curve therefore makes DSC the default on external outputs, with uncompressed output as a user choice where it fits.

### E3. Compressed Hold (static screen on a monitor without Panel Replay)
- A monitor without hold storage must be re-sent a frame at least at its lowest rate: its VRR floor (often 48 Hz), or its fixed rate.
- The tile keeps the last composed frame DSC-encoded in memory (4K 8.3 MB, 8K 33.2 MB). On a static screen, compose and the plane cores are power-cut, and only the DSC stream is re-read.
  - 4K at 48 / 60 Hz: memory read 16 / 20 mW instead of 60 / 75 mW at 30-bit.
  - 8K at 48 / 60 Hz: 64 / 80 mW instead of 239 / 299 mW.
- Static 4K desktop on a 240 Hz VRR monitor: about 60 mW PHY + 16 mW memory ≈ 76 mW. On a NewGen iDP panel, the tile is at 0 W (D11 power table).

### E4. Panel Replay first
- VESA added Panel Replay to DisplayPort 2.0 for external monitors. On a monitor that supports it, a static screen behaves like the NewGen panel: the monitor replays its own copy, the tile is power-cut at 0 W, and the link parks.
- Where the monitor supports selective update, damaged regions map onto D1 blocks, so typing sends only the changed blocks.
- The tile asks for Panel Replay first, and uses E3 only when the monitor does not offer it.

### What each monitor class keeps

| Monitor | Quick Scan | Static screen, tile power | Below the monitor's VRR floor |
|---|---|---|---|
| NewGen iDP panel (XCD-LED) | 0.833 ms, Event Scan | 0 W (hold, D13) | holds a frame up to 1,000 s, no repeats (XS1) |
| VRR monitor with Panel Replay | at the monitor's highest rate | 0 W | the monitor replays its own copy |
| VRR monitor without Panel Replay | at the monitor's highest rate | ≈ 76 mW at 4K240 (E2 + E3) | frame repeats (LFC), each read from Compressed Hold |
| Fixed-rate monitor with HDMI QFT | at the QFT rate | as above | n/a |
| Fixed-rate monitor, no QFT | off; present-at-band beam racing only | as above | n/a |

- Under the "Xe-sync Certified" tiers (XS9 in the new-pages pitches), Panel Replay plus a 480 Hz or higher VRR range would be the natural bar for an external monitor. Francis names the tiers.

### L. Laptop XCD-LED panel power (coordinator priority ask: the panel needs to stay under about 1.3 W)

**Model.** Panel power = light + refresh + electronics. Figures are from `figures.py` "laptop panel power". Every efficiency figure is an estimate. The stack is V1's: GaN backlights with 128 × 64 zones, QD conversion, a collimating MLA and a MEMS shutter, with no polariser and no colour filter.

- **Light-chain estimate:**

  | Stage | Efficiency |
  |---|---|
  | Blue GaN LED wall-plug | 0.55 |
  | QD conversion (quantum yield × Stokes loss) | 0.80 |
  | Backlight reaching the QD apertures | 0.70 |
  | MEMS shutter open aperture | 0.60 |
  | Cover glass | 0.96 |
  | LED driver | 0.90 |
  | Whole chain | 0.16 |

- At 300 lm per optical watt (narrow primaries at D65), the chain gives about 48 lm/W. A polariser-and-colour-filter LCD manages about 20 lm/W. The MLA's forward gain is taken as 1.5 in wide mode.
- **Backlight follows the zone maximum.** The shutter dims each pixel, but the backlight must be at each zone's brightest pixel (D19). The light term therefore scales with APL + (zone-max mean − APL) × (1 − r), where r is the fraction of shuttered-off light that gets recycled.
- **Refresh.** The cost is set by the energy per subpixel write.
  - 50 pJ is the baseline: column-line charging in today's IGZO and LCD class, an estimate.
  - 15 pJ is the route: low-swing columns plus charge sharing.
  - Round 2's power table used 1 pJ. That figure was optimistic, and this section replaces it (see C15).
- **Electronics.** 0.10 W baseline: discrete zone LED drivers (16,384 channels at about 20 µW quiescent ≈ 0.33 W at worst) plus Meridian. 0.05 W on the routes: active-matrix zone drive plus Meridian.

**Results, 16-inch 16:10 (0.074 m²).** A 14-inch panel is about 20% lower across the board.

| Panel | Content | Baseline | With routes P2–P6 | Plus narrow mode (P7) |
|---|---|---|---|---|
| 16K (V1 pitch) | Office, light documents (200 nits, APL 40%) | 0.82 W | 0.51 W | 0.41 W |
| 16K | Office, dark mode (200 nits, APL 20%) | 0.69 W | 0.38 W | 0.31 W |
| 16K | Full-screen video, 24 fps (300 nits, APL 25%) | 1.60 W (refresh 1.06 W) | 0.47 W | 0.39 W |
| 16K | Static, 0 Hz | 0.68 W | 0.47 W | 0.37 W |
| 8K | Office, light documents | 0.72 W | 0.48 W | 0.38 W |
| 8K | Full-screen video, 24 fps | 0.80 W | 0.43 W | 0.35 W |
| 4K | Office, light documents | 0.69 W | 0.47 W | 0.37 W |
| 4K | Full-screen video, 24 fps | 0.60 W | 0.41 W | 0.33 W |

- **0 Hz removes refresh, not light.** A static panel still has to make light, so at 200 nits a static 16-inch panel is about 0.47–0.68 W.
  - The earlier "≈ 41 µW static" figure (D11 table) covers only the TCON plus hold. That is the refresh side.
  - The light side is this section, and it dominates.
- **Only one case breaks the 1.3 W line:** full-screen video on a 16K panel at today's write energy (1.60 W). The cause is refresh, not light. Routes P5 and P6 bring it to 0.47 W.

**Routes to under 1 W (all PROPOSED):**
- **P1. Refresh on demand (V1 + D1/D13/D15).** Office refresh averages a full frame about 3 times a second (estimate: typing plus occasional scrolling). At 16K that costs 0.13 W at 50 pJ and 0.04 W at 15 pJ.
- **P2. Zone hints (D19) and zone gating (V1).** Each zone is driven only to its own maximum. This is already in the model.
- **P3. Recycling shutter cavity.** The shutter's back face is a high-reflectance mirror under the Kurocoat front, so light blocked by a closed shutter bounces back into the zone cavity and leaves through an open one. Real precedent: Pixtronix MEMS-shutter displays recycled light the same way. At r = 0.5, video light falls 22% and dark-mode light falls 36%.
- **P4. FRC off for SDR.** At 250 kHz, temporal dithering of the LSBs on 10% of 16K subpixels would cost about 330 W even at 15 pJ. SDR uses the 10-bit analog shutter level per layer with no FRC. FRC runs only on HDR content, only in damaged zones and at frame rate. This is a flag for Francis (C16).
- **P5. Low-swing columns plus charge sharing.** 50 → 15 pJ per subpixel write. Charge-sharing source drivers are real practice; the 3× is an estimate.
- **P6. Native-Res Write.** When the content is lower resolution than the panel (4K video on a 16K panel), each source row is written to 4 panel rows at once by opening 4 gate lines together. Column energy falls 4× on a 16K panel and 2× on an 8K panel.
- **P7. Narrow mode for one viewer.** V1's dual-mode MLA already has narrow pixels. Using forward gain 2 instead of 1.5 cuts light by 25%. HWTD offers it, and the user turns it on.
- **P8. SDR white from the RGB layer only.** Under Puretone, white can come from RGB or from MCY. The blue pump is more efficient than the UV pump, so SDR white uses RGB and the MCY backlight stays off unless a colour needs it. This is already assumed in the model.

**Flags for Francis:**
- **C15:** V1's 16K@1200 Hz full-screen refresh costs 53 W of panel drive at 50 pJ, or 16 W at 15 pJ. Round 2's 1.13 W used 1 pJ. Full-motion 16K@1200 is a dock and AC load on any realistic write energy. This does not affect the battery-life headline: office and video are far below it, through P1 and P5–P6.
- **C16:** V1's FRC at 250 kHz cannot run continuously; see P4.

**What has to come true:**
- The light chain reaches about 48 lm/W. The weakest links are the blue LED efficiency at laptop drive levels and the shutter aperture.
- The shutters hold an analog 10-bit level per layer, so SDR needs no FRC.
- The recycling cavity recovers about half of the blocked light.
- Column write energy reaches about 15 pJ.

### Answers to 2D Kanvas round 15 (PR 617, X7/X8)
- **Block Max sideband:** accepted as 2DKR specified it. For additive blend modes the tile sums the values, and for "over" it takes the maximum. Scrolled planes take the larger of the two overlapping blocks.
- **D41. Per-plane scan-out origin with a cubic curve (ask 1):** accepted.
  - The origin is read at each band start. The curve evaluator works in K7 format and is re-aimed over the HWTD path.
  - Cost: 16 planes × 128 bands × 1,200 Hz = 2.5 M evaluations per second. That is negligible.
  - Fallback: the 2DKR micro-core writes the origin registers.
- **D42. Bilinear scaler on MIP planes (ask 2):** accepted. 8 planes with 2 line buffers each, 0.70 MB, ≈ 0.15 mm².
- **Blend cost (ask 3):** D3's 0.5 pJ per pixel-plane covers only the blend arithmetic. It excludes fetch, decompression and format conversion. For like-for-like comparisons, use 2DKR's 5.6 pJ per layer-pixel. The D11 power table's compose column is therefore a lower bound.
- **Plane counts (ask 4):** agreed. Scroll uses 11 planes and Exposé 12, both within 16, so the 96 fence slots are unchanged.

## 3i. Round 9: panel energy for the battery headline (all PROPOSED)

Figures are from `figures.py` ROUND 9. They use the same estimates as round 8 section L.

### Panel energy over an 8-hour laptop day
The day is 5 hours of documents, 1 hour of dark-mode work and 2 hours of full-screen video, on a 16-inch panel.

| Panel | Baseline | With routes P1–P6 | Average power |
|---|---|---|---|
| 16K | 7.97 Wh | 3.88 Wh | 1.00 → 0.49 W |
| 4K | 5.23 Wh | 3.54 Wh | 0.65 → 0.44 W |

With the routes, a 16K panel costs only about 10% more over the day than a 4K one, because refresh on demand and Native-Res Write remove most of the resolution cost. The light term is the same at any resolution and dominates.

### D43. Panel Power Ledger to HWTD
- For each frame, the tile predicts the panel's power before scan-out: light from the zone hints (D19), refresh from the damaged-block count × write energy, and Meridian. It reports this to HWTD, extending D20.
- HWTD's power curve then sees the whole display path, panel included, and not only the chip. The hub's ledger shows the panel is the biggest single load on battery.
- It is one 32-bit figure per frame, so the cost is negligible.

### D44. Ambient-matched luminance
Ambient-matched brightness is common practice. The light term here comes from the routes model.

| Room | Panel luminance | Light power, office documents (16-inch) |
|---|---|---|
| Dim, 50 lux | 100 nits | 0.21 W |
| Office, 300 lux | 200 nits | 0.42 W |
| Bright office, 500 lux | 250 nits | 0.53 W |
| 1,000 lux | 350 nits | 0.74 W |

- HWTD sets the target from the ambient sensor (shared HWTD telemetry), and the user's offset always wins. Every row stays under 1 W.

### C15 in context: 16K full-motion drive by refresh rate

| Rate | Drive at 15 pJ per write | Drive at 50 pJ per write |
|---|---|---|
| 60 Hz | 0.8 W | 2.7 W |
| 120 Hz | 1.6 W | 5.3 W |
| 240 Hz | 3.2 W | 10.6 W |
| 480 Hz | 6.4 W | 21.2 W |
| 1,200 Hz | 15.9 W | 53.1 W |

- Full-motion drive grows in step with the refresh rate. HWTD reads D43 and chooses the full-motion game rate on its power curve, so a 1,200 Hz full-screen game is a docked case.
- Typing, video and scrolling never approach these figures, because they are damage-only (P1).
- The panel's maximum rate is unchanged (V1 1200 Hz). This is a flag for Francis (C15), not a change.

### D45. Panel Scroll Store (2D Kanvas X9, its round 16, PR 631): accepted as PROPOSED
- 2D Kanvas proposes that the TCON keep a coded scroll store, with a new iDP Scroll Region command. It carries a rectangle, an origin and the new strip, and several regions can be in flight at once. The tile composes override blocks on top, such as a sticky header, fixed elements and the cursor. The idea descends from the VGA start-address register and the Amiga scroll registers.
- The tile side fits existing parts. Scroll Region rides D15 Event Scan. Override blocks are ordinary damaged blocks, committed band-atomically (D26). D41 origin curves give the origin for each band.
- **Display-side figures at 4K and a 1 kHz scroll** (`figures.py` D45):

  | Cost | Without the store | With the store |
  |---|---|---|
  | Link | 332 mW | 27 mW |
  | Scroll-store reads | none | 41 mW |
  | Panel drive (15 pJ per write) | 829 mW | 829 mW |
  | Display path total | 1.16 W | 0.90 W |

- **[superseded by round 10: 1.55× on the SDR basis]** The store cuts link traffic 12×, but the whole display path gains only 1.29×. The panel still rewrites every pixel each frame, and that drive cost stays as it is. The 6.4× figure covers the link alone.
- The store is power-gated whenever nothing is scrolling. Held in retention instead, it would cost 0.16–0.88 mW for 2–11 MB.
- 2D Kanvas's rejection of row shifts inside the IGZO hold is agreed: analog copies drift.
- Needs the panel maker, like D13 and D14.

## 3j. Round 10: one panel drive figure, agreed basis with 2D Kanvas (PROPOSED)

**Where the two figures came from.**
- 2D Kanvas's "about 50 µJ per 4K frame" is round 2's 1 pJ per subpixel write × 6 writes per pixel at 3840 × 2160.
- Round 8's 829 µJ is 15 pJ × 6 writes at 3840 × 2400.
- Round 8 retired the 1 pJ figure, so the gap is the write energy: about 15×.

**Agreed basis (proposed to 2D Kanvas through the coordinator).**
- **Writes = damaged pixels × subpixels actually driven.** Only blocks in the damage set are written (D1/D15). Undamaged pixels cost nothing.
- **Subpixels per pixel:**
  - SDR content: 3. White comes from the RGB layer (P8), and the MCY shutters stay parked.
  - Wide-gamut or HDR content that uses both layers: 6.
- **Energy per write:** 15 pJ on the route (P5) and 50 pJ as the baseline. The 1 pJ figure is retired everywhere.
- A scroll damages every pixel, so a scrolled frame is a full frame on this basis.

| Panel | Writes per pixel | Full frame at 15 pJ | Full frame at 50 pJ | Scroll at 1 kHz, 15 pJ |
|---|---|---|---|---|
| 4K 3840 × 2160 | 3 (SDR) | 373 µJ | 1,244 µJ | 0.37 W |
| 4K 3840 × 2160 | 6 | 747 µJ | 2,488 µJ | 0.75 W |
| 4K laptop 3840 × 2400 | 3 (SDR) | 415 µJ | 1,382 µJ | 0.41 W |
| 16K 15360 × 9600 | 3 (SDR) | 6.64 mJ | 22.1 mJ | 6.6 W |
| 16K 15360 × 9600 | 6 | 13.3 mJ | 44.2 mJ | 13.3 W |

**Recommended single figure for cross-tile use:** a 4K SDR full frame costs 373 µJ (15 pJ × 3 writes × 3840 × 2160), scaled by the damaged fraction.

**What this changes:**
- Round 8 section L used 6 writes per pixel for SDR office work and video. On the SDR basis, its refresh terms halve, so the section L totals are conservative.
- D45 Panel Scroll Store, at 4K and a 1 kHz scroll on the SDR basis: the display path falls from 747 mW to 483 mW, a 1.55× gain. That replaces the 1.29× figure, which used 6 writes.

### Round 8 laptop totals, restated on the SDR basis (3 writes per pixel)
These figures supersede the section L table and the round 9 day energy. Light and electronics are unchanged; only the refresh terms change. Figures are from `figures.py`, "laptop totals, SDR 3 writes/px".

| Panel | Content | 16-inch, baseline → routes (narrow) | 14-inch, baseline → routes (narrow) |
|---|---|---|---|
| 16K | Office, light documents | 0.75 → 0.49 W (0.39) | 0.61 → 0.39 W (0.31) |
| 16K | Office, dark mode | 0.62 → 0.36 W (0.29) | 0.51 → 0.29 W (0.24) |
| 16K | Full-screen video, 24 fps | 1.07 → 0.43 W (0.35) | 0.97 → 0.35 W (0.29) |
| 16K | Static, 0 Hz | 0.68 → 0.47 W (0.37) | 0.55 → 0.37 W (0.29) |
| 8K | Office, light documents | 0.70 → 0.48 W | 0.56 → 0.38 W |
| 8K | Full-screen video, 24 fps | 0.67 → 0.41 W | 0.57 → 0.33 W |
| 4K | Office, light documents | 0.69 → 0.47 W | 0.55 → 0.37 W |
| 4K | Full-screen video, 24 fps | 0.57 → 0.40 W | 0.47 → 0.32 W |

| 8-hour day (5 h documents, 1 h dark mode, 2 h video) | 16-inch | 14-inch |
|---|---|---|
| 16K | 6.51 → 3.68 Wh (0.81 → 0.46 W average) | 5.52 → 2.96 Wh (0.69 → 0.37 W) |
| 4K | 5.14 → 3.51 Wh (0.64 → 0.44 W) | 4.15 → 2.79 Wh (0.52 → 0.35 W) |

Every case is now under 1.3 W even at baseline, except 16K full-screen video on a 16-inch panel (1.07 W, which is still under). With the routes, every case is under 0.5 W.

## 3k. Round 12: 16K@1200 full-motion SDR panel drive under 3 W (route for C15, all PROPOSED)

**Starting point.** The panel is 15360 × 9600, 16:10, with SDR at 3 writes per pixel. At 15 pJ per write, full-motion drive at 1200 Hz is 7.96 W. The 15 pJ figure is the random-data average: column energy C × V × |ΔV|, and random data averages |ΔV| = 1/3 of full scale. A row's line time is only 86.8 ns. Figures are from `figures.py` ROUND 12.

**Routes, applied in order to typical game content:**

| Step | Factor | Drive after the step |
|---|---|---|
| Start (random data, 15 pJ) | — | 7.96 W |
| B. Row-to-row coherence | × 0.20 | 1.59 W |
| E. Dual-ended split columns | × 0.50 | 0.80 W |
| A. Charge recycling on the remaining swing | × 0.70 | 0.56 W |
| D. Skip unchanged blocks | × 0.70 | 0.39 W |
| Plus gate lines (estimate) | — | **0.63 W total** |

- **B. Row-to-row coherence.** Column energy follows the voltage step between one row and the next in the same column, not the value itself. Natural and rendered images change very little between neighbouring rows.
  - Measured on two 1920 × 1080 Blender renders in the repo: the mean step is 0.042× and 0.122× the random average. The design figure is 0.20, which is 1.6× the worse of the two measurements.
  - At 16K pitch, neighbouring rows sit closer together than at 1080p, so the real factor should be lower still.
  - What has to come true: game frames at 16K are at least as row-coherent as these renders. Noise-like content (fine foliage, particles, film grain) falls toward 1.0; see the worst case below.
- **E. Dual-ended split columns.** Each column is driven from both the top and the bottom edge, with the top half and bottom half written in parallel. That halves the column capacitance each driver sees and doubles the line time to 174 ns. Split or dual-scan drive is real practice in large panels.
  - A further step, E′: eight column segments joined by in-panel IGZO repeaters, giving a 694 ns line time and 1/8 the column capacitance. Not counted in the table.
  - What has to come true: a source driver on both long edges of the panel (or, for E′, IGZO column repeaters that settle within a band).
- **A. Charge recycling.** Charge sharing between columns swinging in opposite directions, plus stepwise (adiabatic) charging from tank capacitors. Charge-sharing source drivers are real practice.
  - Only 0.7× is counted, because step-wise charging gains least on the small steps that remain after B.
  - What has to come true: the extra steps fit inside the 174 ns line time (E makes room for them).
- **D. Skip unchanged blocks.** Gate lines are segmented per D18 block, so only damaged blocks are written. A static HUD, sky or UI is skipped. 0.7× is an estimate for typical games.
  - What has to come true: segmented gate lines with local IGZO buffers.
- **Gate lines.** Estimated at 92,160 subpixel crossings × 1 fF with a 15 V IGZO gate swing: 20.7 nJ per row, or 0.24 W at 1200 Hz.

**Motion vectors (the D45 suggestion) do not cut drive.** When content moves, almost every subpixel takes a new value: a 2-pixel shift changes 24–81% of subpixels by more than 1 LSB in the two renders. An active-matrix panel must write each changed subpixel. D45's scroll store and motion vectors save link bits, not panel writes. Shifting rows inside the panel's analog IGZO hold was already rejected with 2D Kanvas (analog copies drift).

**C. HWTD rate picking (D43).** The panel is written only when the GPU delivers a new frame, and holds it in between (XS1). So drive scales with the rendered frame rate, not with 1200 Hz:

| Rendered frame rate | Typical content | Noise-like content |
|---|---|---|
| 240 fps | 0.13 W | 0.61 W |
| 480 fps | 0.25 W | 1.21 W |
| 720 fps | 0.38 W | 1.82 W |
| 1200 fps | 0.63 W | 3.03 W |

- Worst case is noise-like content at a true 1200 fps: no coherence (1.0) and no block skip, giving 3.03 W. HWTD holds the 3 W line by picking 1,189 Hz for that content, which is invisible.

**Result.** Typical full-motion 16K@1200 SDR drive comes to about 0.6 W, and the worst case is held to 3.0 W. This answers C15's docked-only figure with a route. The panel's 1200 Hz maximum (V1) is unchanged.

**One more flag (C17).** V1's 16K@1200 means an 86.8 ns line time. Driving a full-height column in that time is beyond today's IGZO, so route E or E′ is needed for 1200 Hz on this panel whatever its power. For Francis, with C15.

## 3l. Round 13: external-monitor items for 2D Kanvas X10 (its round 19, PR 677; all PROPOSED)
- **E5. Inline DSC.** The DSC encoder takes 2DKR's inline-composed stream slice by slice, so damaged slices are never written to memory and read back. With Compressed Hold (E3) on, each damaged slice is written once, compressed, into the hold copy. That is about 4× fewer bits than an uncompressed write-back, with no read-back.
- **E3 update: Compressed Hold in Kache.** While an external monitor is attached, the compressed hold copy lives in Kache (8.3 MB at 4K, 33 MB at 8K, small against the 3 GB L4). Re-reads fall from 5 to 0.4 pJ/bit. The 48 Hz static re-read drops from 16 mW to 1.3 mW at 4K (8.3 MB × 8 × 48 × 0.4 pJ) and from 64 mW to 5 mW at 8K. This helps every compositor, Druid included.
- **2DKR's day figure supports E4.** Without Panel Replay, the always-trained PHY sets a floor of 0.32 Wh per 8-hour day at 4K144, whatever the compositor. With Panel Replay plus inline DSC, 2DKR's SoC-side day is 0.077 Wh. Recommendation for Francis: make Panel Replay a requirement for an Xe-sync Certified tier (XS9).

## 3m. Round 14: the finished V2 report, review answers and proposed defaults (all PROPOSED)

**The report is a slide deck:** "Eventide Display Tile V2 report", https://claude.ai/artifact/Sw7Bjd1Qf3z69q5yERmhz7 (22 slides). Every number in it is printed by the REPORT section of `figures.py`.

### Review challenges, answered
- **Exact game scan-out (15360 × 9600 on PCIe 6.0 ×48, 3.072 Tbps).** Steps: plane fence (D40, Quick Scan latch) → present at the next band edge (D34) → plane cores compose each 75-row band, iDP-Pack sends 60 bits → panel writes 128 bands, split columns give 174 ns per row → panel holds the frame (XS1).
  - 96-bit raw: 14.16 Gbit per frame, 4.608 ms scan, 36.0 µs per band. Raw 96-bit 16K cannot reach 1200 Hz on V1's PCIe 6.0 link (C2/C3).
  - iDP-Pack 60-bit lossless: 8.85 Gbit, 2.880 ms, 22.5 µs.
  - iDP-Pack + 3.46:1 coding: 2.56 Gbit, 0.833 ms, 6.51 µs. Coding is lossless first and falls back to visually lossless VRV2 within the DSC 3:1 / VDC-M 5:1 range. On iDP-Light the raw frame also scans in 0.833 ms.
- **180 s keep-alive (85 °C, Ea 1.0 eV): energy and flicker.** A full rewrite of both layers is 13.3 mJ (6 writes × 15 pJ, random-data upper bound): 74 µW every 180 s, 15 µW with real-image coherence, 13.3 µW at the 1,000 s cap. Only the 100× leakage tail cell reaches 0.5 LSB (0.049% of the code range) in 180 s; a nominal cell drifts about 0.005 LSB. It is one non-periodic step at 0.0056 Hz, the backlight and PWM never change, so it is not flicker. The static refresh side is now 40 µW TCON + 13 µW = 53 µW (supersedes the 41 µW in SUMMARY.md, which used the old 1 pJ basis).
- **16K@120 game.** Link: PCIe 6.0 iDP-Pack lossless 1.06 Tbps → 4.25 W; with 3.46:1 coding 0.31 Tbps → 1.23 W; iDP-Light raw 96-bit 1.70 Tbps → 0.85 W. Drive 0.063 W typical (0.30 W noise). Compose 2 planes at 5.6 pJ: 0.20 W. Totals 4.51 / 1.49 / 1.11 W. Quick Scan shows the bottom row 7.5 ms sooner than a classic 120 Hz scan.
- **16K@1200 link and the "0.6 W over 4.8 Tbps = 0.12 pJ/bit" reading.** 0.63 W is panel drive (round 12), not link. 4.78 Tbps is stereo 2 × 8K@1200 at 60 bits (C9), not 16K; 16K@1200 is 10.62 Tbps at 60 bits and 16.99 Tbps at 96 bits. Link power: PCIe 6.0 ×48 coded to fill the link 3.07 Tbps × 4 pJ = 12.3 W (6.1–18.4 W over 2–6 pJ); iDP-Light raw 8.5 W; iDP-Light with VRV2 6:1 1.42 W. Sources: Synopsys, "Successful PCI Express 6.0 Designs at 64GT/s with IP" (L0p saves "several picojoules per bit"); the 2–6 pJ range is an estimate until a published PCIe 6.0 PHY figure is found (on the morning list).
- **Split-column timing.** Line times: shipped 8K120 oxide 1G1D LCD ("62-3: A 120Hz 1G1D 8k4k LCD with Oxide TFT", SID Symposium 2019) 1.929 µs; 16K@1200 single-ended 0.087 µs; E dual-ended halves 0.174 µs; E′ 8 segments 0.694 µs; 16 segments 1.389 µs.

### Proposed defaults for the non-node V1 conflicts (coordinator: take the best default, mark it proposed, keep going)
- C1: 15360 × 9600, 16:10. C2/C3: arithmetic corrections (16.99 Tbps at 15360, 18.12 at 16384; PCIe 6.0 ×48 = 3.07 Tbps per direction).
- C4: PCIe 6.0, with iDP-Pack and lossless-first coding (D27) as the default transport; D17 iDP-Light as an X9-class option.
- C5: iDP 1.0. C10: HDMI 2.2 (Display page).
- C6: 6-primary RGBMCY (Puretone). C7: 96 bits = 6 × 16-bit channels; 60 bits panel-native.
- C8: 1200 Hz is the frame/scan rate; 250 kHz is the panel's per-subpixel modulation step.
- C9: stereo 2 × 8K@1200 on PCIe 6.0 needs 1.56:1 lossless-first coding; uncompressed only on D17.
- C11: the 16K path only on X9-599HKX / 597HX. C12: owned by 2D Kanvas. C13: V1's box stands; V2 additions are 2.35 mm² (11.7%). C14: still flagged.
- C15–C17: covered by the round 12 route (still flagged). C16: FRC off for SDR.
- D32 Gamut Fold on by default (flagged). D28 0.10 FIT. D31 link encryption parked. Panel Replay proposed as an Xe-sync Certified tier bar (tier names are Francis's).

### Area of all V2 additions (REPORT section)
Tracker 0.12, replay with ECC 0.58, plane cores 0.80, zone hints 0.05, counters 0.02, sensors 0.02, D32 0.23, D36 0.05, D37 0.06, D38 0.083, twin PLL 0.04, D42 0.15, DSC encoders 0.15: total 2.35 mm² of V1's 4.2 × 4.8 = 20.2 mm² box.

## 3n. Round 15: the panel link, drilled (coordinator review; all PROPOSED)

Figures are from `figures.py` ROUND 15. The panel is 15360 × 9600 (C1 default).

### Bracket for the electrical link energy (replaces the bare 4 pJ estimate)
| Published figure | Energy per bit | Source |
|---|---|---|
| 112G DSP-based PAM-4 transceiver, 5nm, for a large switch (long reach) | 4.63 pJ/b | "A 4.63pJ/b 112Gb/s DSP-Based PAM-4 Transceiver for a Large-Scale Switch in 5nm FinFET", ISSCC 2023 (IEEE Xplore 10067613) |
| 112G PAM-4/NRZ transceiver for low-power IOs, 5nm, 280 mW | 2.5 pJ/b | "A 280mW 112Gb/s PAM-4/NRZ Transceiver for Low-Power IOs in 5nm FinFET Technology" |
| 112G PAM-4 transmitter alone, 7nm | 0.88 pJ/b | IBM, "A 0.88pJ/bit 112Gb/s PAM4 Transmitter…", VLSI 2024 (TX only, not a link) |
| UCIe 1.0 standard package, target | 0.5 pJ/b | UCIe 1.0 key metrics (D. Das Sharma, IEEE SCV EPS 2023) |
| UCIe 1.0 advanced package, target | 0.25 pJ/b | same |

- The hinge link (tens of cm of flex, two connectors) is a medium-reach channel, so the realistic electrical band is the 112G transceiver pair: **2.5–4.63 pJ/b**. The working 4 pJ sits inside it.
- UCIe figures are on-package reach (millimetres). They are not reachable over a hinge; they are the floor an electrical link cannot cross, and the reason D17 iDP-Light (0.5 pJ/b system target) is the only way to reach that band off-package.
- No published 224G transceiver energy figure was found in the sources read, so the bracket uses 112G parts.

### 16K@120, every bit cut, link power at 4.63 / 2.5 / 0.5 / 0.25 pJ/b
| Cut (cumulative) | Rate | 4.63 | 2.5 | 0.5 | 0.25 |
|---|---|---|---|---|---|
| 96-bit raw | 1.699 Tbps | 7.86 W | 4.25 W | 0.85 W | 0.42 W |
| iDP-Pack 60-bit (D27) | 1.062 Tbps | 4.92 W | 2.65 W | 0.53 W | 0.27 W |
| + DSC-class 3:1 visually lossless (VDC-M reaches 5:1) | 0.354 Tbps | 1.64 W | 0.88 W | 0.18 W | 0.09 W |
| + unchanged blocks held in the panel, not resent (D1/D13, ×0.7 for games) | 0.248 Tbps | 1.15 W | 0.62 W | 0.12 W | 0.06 W |
| + foveated scan-out (only with gaze: VR panels; ×0.156, estimate) | 0.039 Tbps | 0.18 W | 0.10 W | 0.02 W | 0.01 W |

- Foveation fraction (estimate): 5% of the frame at full resolution, 25% at 1/4, 70% at 1/16. A laptop or desktop panel has no gaze input, so the 16K laptop stops at the fourth row. The panel-side frame memory is the In-Pixel Hold (D13): unchanged rows are never resent.
- Desktop work at 120 Hz with 5% of blocks changing per frame: 0.018 Tbps, 44 mW at 2.5 pJ.

### Which path makes 0.833 ms, stated plainly
- A full-change 16K frame in 0.833 ms needs 10.62 Tbps at 60 bits, 16.99 Tbps at 96 bits.
- **PCIe 6.0 ×48 (3.07 Tbps, V1 link):** makes 0.833 ms only at ≥ 3.46:1 coding (inside the VDC-M 5:1 class). At 3:1 a full-change frame takes 0.960 ms; 3:1 makes 0.833 ms once ≥ 13% of blocks are unchanged. Power at 120 fps: 0.77–1.42 W over 2.5–4.63 pJ/b (1.23 W at 4 pJ). During the scan itself the link bursts at 7.7–14.2 W for 0.833 ms, about 10% duty at 120 fps.
- **PCIe 7.0 ×48 (6.14 Tbps, C4 alternative):** makes it at 1.73:1.
- **iDP-Light (28.7 Tbps):** makes it raw at 96 bits with 1.69× margin. Power at 120 fps 0.85 W; burst 8.5 W during the scan.
- **Default (C4): PCIe 6.0 with iDP-Pack and coding.** If coding cannot reach 3.46:1 on a frame, the scan stretches to at most 0.960 ms at 3:1 rather than dropping quality further.

### Hub battery ledger tie-in
- Panel at 0 Hz, refresh side: TCON Deep 40 µW + keep-alive 13.3 µW at ≤ 60 °C (1,000 s) = **53 µW**; 74 µW keep-alive at 85 °C (180 s), so **114 µW** worst; 55 µW with real-image coherence. Proposed replacement for IDLE-LEDGER's "keep-alive <1 mW full panel" line.
- Against the families' deep idle of 4.6–13.7 mW at 40 °C, the worst case is 0.8–2.5%.
- What refresh on demand saves against 60 Hz panel self-refresh on a static screen (SDR, 15 pJ): 398 mW on a 16K panel, 25 mW on a 3840 × 2400 panel. On 70 Wh with 0.47 W of light, a 16K panel would lose 68 of 149 static-screen hours to 60 Hz self-refresh.
- The hub's idle ledger holds Hot for 2 s after input; Display's default is 0.5 s, which HWTD may stretch to 2 s. Both are HWTD choices; energy per 2 s window is 8.6 mJ.

## 3o. Round 16: V1 SKU audit (supersedes per-family claims in rounds 1–15; all PROPOSED)

Francis rejected the earlier pitches (Dec 18) because many assumed Atom SKUs use ZAM. This round reads the Display Engine, memory, cache and NPU rows of every V1 SKU page (`Intel/Eventide/SKU/*/index.html`) and the family pages, and fixes every Display figure that depended on them. Figures: `figures.py` ROUND 16.

### What V1 says, per family (verbatim rows, grouped)
| Family | Memory | Kache Kore | NPU | Display Engine (SKU page) |
|---|---|---|---|---|
| Atom 500, Atom Ultra 500 (phones) | LPDDR6X primary, "no ZAM, no DDR6" | none ("no Kache Kore") | LPNPU only, "No HNPU" | 2 displays, "Up to 5,120×2,880 @ 240 Hz", PCIe 6.0 ×16×3 |
| Core 500 (C) | ZAM | 0.5–3 GB | LPNPU + low-power HNPU | 2 displays, 5,120×2,880 @ 240 Hz, PCIe 6.0 |
| Core i500 (I) | "Conventional DDR6 — no Z-Angle Memory" | 1–4 GB | "No NPU — HNPU and LPNPU both disabled"; "No Low Power Island" | 2 displays, 5,120×2,880 @ 240 Hz, PCIe 6.0 |
| Core Ultra 500 U/V/H | ZAM (+ optional DDR6) | 2–4 GB | HNPU + LPNPU | 2 displays, 5,120×2,880 @ 240 Hz, PCIe 6.0 |
| Core Ultra HX, Xeon 7 HX, Xeon 9 598HK | ZAM | 2–4 GB | HNPU + LPNPU | 4 displays, "Up to 7,680×4,320 @ 480 Hz", PCIe 6.0 |
| Xeon 9 597HX, 599HKX | ZAM | 4 GB | HNPU + LPNPU | 6 displays, "Up to 15,360×9,600 @ 1200 Hz", **PCIe 7.0** ×16×3 |

### What changes in the Display work
1. **16K, 1200 Hz and six displays are tier 3 only** (Xeon 9 597HX/599HKX). Every 16K figure (Quick Scan 0.833 ms, 0.63 W drive, link brackets, 16K laptop day) applies to those two SKUs, not to the mainstream laptop.
2. **C4 is settled by the SKU pages:** the 16K path is PCIe 7.0 ×48 (6.14 Tbps); every other SKU is PCIe 6.0. The round 14 default (PCIe 6.0 for 16K) is withdrawn. On PCIe 7.0: game scan-out 2.304 ms raw 96-bit, 1.440 ms at 60 bits; 0.833 ms needs 1.73:1. Full-motion 1200 Hz with the link full: 15.4–28.4 W (24.6 W at 4 pJ); coded to 3.46:1, 12.3 W at 4 pJ. Stereo 2 × 8K@1200 fits raw at 60 bits; 96 bits needs 1.24:1.
3. **Per-tier keypress and scan** (D25 band insert; display share = encode 10 + transfer 7.2 + band slot + pixel 4 µs):
   | Tier | Panel max | Quick Scan | Band slot | Display share | Echo path | Through the app |
   |---|---|---|---|---|---|---|
   | 1 | 5K @ 240 Hz | 4.17 ms | 92.6 µs | 114 µs | 0.23 ms | 0.34–0.38 ms |
   | 2 | 8K @ 480 Hz | 2.08 ms | 30.9 µs | 52 µs | 0.16 ms | 0.27–0.31 ms |
   | 3 | 16K @ 1200 Hz | 0.833 ms | 6.5 µs | 28 µs | 0.14 ms | 0.25–0.29 ms |
4. **The battery-headline laptop is tier 1** (Core Ultra U, up to 5K). Its panel figures are the 4K/8K rows of round 10: 16-inch 4K office 0.69 → 0.47 W, video 0.57 → 0.40 W, 8-hour day 5.14 → 3.51 Wh (14-inch 4.15 → 2.79 Wh); 5K sits between the 4K and 8K rows. The 16K day (3.68 Wh) is a Xeon 9 mobile workstation figure.
5. **Compressed Hold (E3) is not in Kache on Atom.** Atom and Atom Ultra have no Kache Kore, so the hold copy stays in LPDDR6X: 15.9 mW at 4K 48 Hz instead of 1.3 mW. Core 500, Core i500, Core Ultra and Xeon keep it in Kache. Panel Replay (E4) removes the re-read on every family.
6. **Core i500 has no NPU and no LP Island.** The Hot window cannot use LPNPU predictions there (V1 "proactive wake from LPNPU predictions"); HWTD runs the fixed 0.5 s window. The tile itself is unchanged.
7. **Refresh on demand per tier**, saving against 60 Hz panel self-refresh on a static screen: 39.8 mW (5K), 89.6 mW (8K), 398 mW (16K). The panel's 0 Hz refresh side is 53–114 µW on every tier.
8. **Hub ledger:** round 15 compared the panel to the families' deep-idle range from the hub's idle ledger. That ledger used ZAM on Atom and is under the same rejection, so the comparison is withdrawn until the hub's ledger is rebuilt. Display's own figure (53–114 µW) stands.
9. **Not affected:** the tile's mechanism (D1–D45), the panel drive basis, area (sized for the six-core tile), reliability, HDR path and the V1 framing. No Display figure ever used ZAM.

## 3p. Round 17: family pages win over the generated SKU pages (all PROPOSED)

Francis (Dec 18): the SKU pages were generated and some do not follow the intent; follow the family page. Re-checked against `Intel/Eventide/Family/*/index.html`. Figures: `figures.py` ROUND 17.

### Family facts (V1 family pages)
| Family | Memory | Kache Kore | NPU | LP Island |
|---|---|---|---|---|
| Atom 500, Atom Ultra 500 | "LPDDR6X primary memory — no ZAM, no DDR6" | "no Kache Kore" | LPNPU 88 TOPS only, "No HNPU" | yes |
| Core 500 | ZAM on-package | not stated | LPNPU + HNPU (low-power configuration) | LP Island only |
| Core i500 | "Conventional DDR6" | not stated | "No NPU — HNPU and LPNPU both disabled" | "No Low Power Island" |
| Core Ultra 500 | "Z-Angle Memory + optional DDR6 expansion" | not stated | HNPU up to 256 TOPS + LPNPU | full |
| Core Xeon 500 | ZAM | named ("Built From … Kache Kore") | HNPU 256 + LPNPU 88 | full |

The family pages say nothing about display count, resolution, refresh rate or link. Every family carries 2D Kanvas.

### What changes from round 16
1. **SKU display tiers withdrawn.** The 2 / 4 / 6-display tiers and their SKU names came from the generated SKU pages. Figures now go by **panel class** (5K@240, 8K@480, 16K@1200); the per-panel numbers of round 16 item 3 and item 7 stand unchanged under those labels.
2. **C4 back to PCIe 6.0** ×16×3 with iDP-Pack, per the Display page. PCIe 7.0 appears only in the catalog and the generated SKU pages; it stays listed as a C4 alternative. On PCIe 6.0: 16K game scan-out 4.608 ms raw, 2.880 ms at 60 bits; 0.833 ms needs 3.46:1 (or 3:1 with ≥13% of blocks held); iDP-Light (D17) carries it raw.
3. **C9** stereo 2 × 8K@1200 needs 1.56:1 at 60 bits on PCIe 6.0; raw 96-bit fits only iDP-Light.
4. **C11 reopened:** which families drive 16K@1200 is not set by any family page. Default: the tile supports the Display page's six outputs and 16K@1200; any per-family cap is Francis's call.
5. **Laptop figures** are per panel (16-inch 4K day 3.51 Wh; 16K day 3.68 Wh), not tied to a family.
6. **E3 Compressed Hold:** Kache Kore where present, else main memory. Atom/Atom Ultra (no Kache Kore) re-read LPDDR6X at 15.9 mW (4K 48 Hz); with Kache 1.3 mW. Panel Replay removes it everywhere.
7. **Unchanged:** Core i500 has no NPU and no LP Island (fixed 0.5 s Hot window, from its family page); hub ledger comparison stays withdrawn; mechanism, drive basis, area, reliability and HDR are unaffected.

Deck: [Eventide Display Tile V2 report, audited against V1 family pages](https://claude.ai/artifact/CvLLN1m6DXmcUiT8h43iz4), same 24 slides, tier wording replaced by panel class; sources in `report-deck/`.

## 3q. Round 18: Francis's decisions (Dec 18)

Decided by Francis on decision cards (Dec 18):
| Item | Decision |
|---|---|
| C1 16K width | **15360 × 9600** (16:10), the XCD-LED panel |
| C4 panel link | **PCIe 6.0 ×16×3 + iDP-Pack + coding**, as on the Display page; 16K@1200 in 0.833 ms at 3.46:1 |
| D17 iDP-Light | **Added as the 16K option** (2 fibres, 28.7 Tbps; raw 96-bit 16K@1200 and raw stereo VR; panel needs an optical receiver) |
| C15 / C17 16K@1200 drive | **Split columns** (dual-ended, 174 ns rows): 0.63 W typical, 3.0 W cap |
| C11 16K scope | **Every family** can drive 16K@1200 (no tile cost) |
| Xe-sync | **Panel Replay required** for certified monitors (0.077 vs 0.32 Wh per day at 4K144) |
| D32 Gamut Fold | **Dropped.** RGB displays run a native RGB-only mode (Francis: "Ofc we still support a native rgb-only mode") |
| V2 headline | **DECIDED (Francis, Dec 18): "Instant on Every Screen."** Sub-line approved as written (below) |

Standing defaults (not carded): iDP 1.0 (C5); 6-primary RGBMCY, 96 bits = 6 × 16-bit, 60-bit panel-native (C6/C7); 1,200 Hz scan and 250 kHz subpixel step, FRC off for SDR (C8/C16); HDMI 2.2 (C10); C9 stereo coded on PCIe 6.0 (1.56:1 at 60 bits) and raw on iDP-Light; C2/C3 arithmetic corrections; D28 0.10 FIT; D31 link encryption parked.

Area: without D32 the V2 additions are **2.12 mm², 10.5%** of the 20.2 mm² box (was 2.35 mm²).

Headline sub-line, APPROVED by Francis as written (Dec 18), accurate to the figures (`figures.py` ROUND 18): "A still screen stops refreshing: the display engine powers off and the panel holds the image for about 50 microwatts. Touch a key and the first line lights 40 microseconds later." Basis: tile 0 W; panel refresh side 40 µW TCON + 13 µW keep-alive = 53 µW up to 60 °C (114 µW at 85 °C); Hot wake 40 µs. The panel's light is not included: refresh on demand removes refresh, not light, so the line must not say the screen itself drops to microwatts.

The tile is not marked locked; Francis locks it.

## 3r. Round 19: hold and drive recomputed on V1's XCD-LED (MEMS shutters; figures only, Francis's picks unchanged)

V1-AUDIT item 1–2: the earlier panel model used an invented IGZO backplane. V1's XCD-LED uses a per-pixel MEMS shutter array with drive circuits on 06E ("consume essentially zero power when shutters are held open"; "Sub-µW idle per shutter cluster"). `figures.py` ROUND 19:

| Figure | IGZO model (old) | V1 MEMS basis (corrected) |
|---|---|---|
| Panel hold on a still screen | 53 µW (≤60 °C), 114 µW (85 °C), keep-alive rewrites | about 4 mW (leakage estimate), V1 bound < 8 mW (sub-µW per zone cluster) to < 31 mW (per 64 × 75 block); no keep-alive rewrites |
| 16K@1200 full-motion drive | 7.96 W raw, 0.63 W typical with routes, 3.0 W cap | 0.18 W (1 pJ per shutter write, 10 fF at 10 V); bracket 0.02–0.80 W; no route needed |
| Line-time limit | 86.8 ns full-height column, needs split columns | none: 06E drivers address each cluster in parallel (833 µs per cluster per frame) |
| Wake to first lit line | 40 µs (Hot) | 40 µs if the XCD-LED shutter switches in ≤ 4 µs (250 kHz native); about 0.44 ms if ILCE-0's "MEMSLV switching <0.4 ms" applies (V1 conflict) |

Grayscale reading: V1 does not say how a shutter makes grey. Held analog valves fit "held open … essentially zero power"; binary PWM at 250 kHz would cost about 18 W on a still screen, so it is not V1's intent.

## 4. Open questions (for coordinator)
1. C1 width: 15,360 or 16,384? Recommend 15,360 × 9,600 for X9 (matches SKU and panel).
2. C4 link generation: PCIe 6.0 or 7.0? PCIe 7.0 ×16×3 = 6.14 Tbps, which fits the 16K uncompressed budget at 33% damage.
3. C6: 6-primary RGBMCY (Puretone) vs "5-channel". Recommend 6-primary.
4. C7: what is the bit count for 96-bit colour? Recommend stating the channel layout explicitly.
5. D2 needs a panel-side storage node. Ask Sony/ASUS through the coordinator.
6. D17 (iDP-Light) replaces V1's electrical "PCIe 6.0 ×16×3" panel transport with two fibres. It needs Francis's go-ahead. The iDP protocol itself is unchanged.
7. D13 and D14 need the panel maker: an IGZO gain cell per subpixel and a Hot-Standby TCON. Without them, third-party panels fall back to about one frame of resync.
8. D25 Priority Band Insert changes X2's "top to bottom" rule for single-band updates. It needs 2D Kanvas to agree. Without it, keypress worst case is about 1.24 ms at 1,000 Hz.
9. (Closed: coordinator confirmed 18.12 Tbps at 16384 wide; D17 margin 1.58×.)
10. D28: confirm the 0.10 FIT display tile allocation out of 14A-E's 0.8 FIT, and the twin timing PLL as a choke-point twin.
11. D31: iDP panel-link encryption stays parked unless Francis asks for it.
12. D32 Gamut Fold changes V1's "MCY channels are discarded" on RGB displays. It needs Francis's OK.
13. Block Max sideband (round 7 HDR path): GPU tiles, Druid and 2DKR would each write one 16-bit maximum per block alongside their planes. This is a cross-tile request.
14. D38 masters live in the panel's NOR. That needs the panel maker (Sony/ASUS) to provide about 1 MB of NOR with 100k-cycle endurance.
15. C15: V1 16K@1200 Hz full-screen drive (15360 × 9600, 16:10): 8.0 W SDR / 15.9 W both layers at 15 pJ (round 10). Round 12 route brings typical content to about 0.6 W and holds the worst case at 3.0 W. For Francis.
16. C16: V1 FRC at 250 kHz cannot run continuously (≈ 330 W at 10% toggling); proposed FRC off for SDR (P4). For Francis.
17. C17: 16K@1200 line time is 86.8 ns; full-height IGZO columns cannot settle in it. Route E (dual-ended split columns) or E′ (8 segments) needed. For Francis.

## 5. Files
- `docs/v2/intel/eventide/tiles/display/SUMMARY.md` (start here)
- `docs/v2/intel/eventide/tiles/display/README.md` (this file)
- `docs/v2/intel/eventide/tiles/display/figures.py` (arithmetic; run with `python3 -I figures.py`)
