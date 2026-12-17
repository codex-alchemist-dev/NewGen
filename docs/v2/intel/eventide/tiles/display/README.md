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

Longer holds (coordinator ask, pushed past 60 s): 600 s = 0.00167 Hz (leakage ≤ 1.6 × 10⁻⁶/s); 1200 s = 0.00083 Hz (leakage ≤ 8.1 × 10⁻⁷/s). Each step needs a storage node that is roughly 2–5× tighter on leakage than the step before.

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

### D11. Scan start from a 0 Hz idle panel (X2, requested by 2D Kanvas PR 520)
- A static panel is at 0 Hz (D1/D2). A new scan starts top to bottom on demand.
- Scan-start latency from idle (PROPOSED, computed): link wake ≤100 µs (D6, V1 I/O latency budget) + timing-generator start ≤50 µs (PLL relock, proposed) + first line 86.8 ns. Worst case 0.15 ms.
- Ruling (coordinator): at 0 Hz the timing generator is parked. It is never left ticking slowly. A warm 1 Hz tick would make the first scan wait up to 1 s, which fails X2.
- Figures are proposals. The 50 µs PLL relock is an estimate to check in the 04A/14A-E clock sheets.

### D12. Panel Replay on late band (X4, requested by 2D Kanvas PR 520)
- A band is 64 rows. Scan time per band at 1200 Hz = 5.56 µs.
- Band deadline = band's first-line time minus 1 µs of slack (PROPOSED). If the band has not arrived, the display tile repeats the previous band instead of tearing.
- Buffer for the previous band: 12.6 MB uncompressed at 96-bit (64 × 16384 × 12 bytes), or 2.1 MB at 6:1 VRV2. This is the one new SRAM cost. Area not sized here (estimate pending CACTI 7).
- Visible error of one repeat: 5.6 µs of motion, below visibility.
- Target (PROPOSED): late bands ≤0.1% of bands. At 150 bands per 1200 Hz frame that is 0.15 late bands per frame, or about 1 every 7 frames. The 2DKR load and link budget (D5) must hold this; it is the number to test.

Note for X3 (input to 2DKR within 0.1 ms): not claimed here. IO owns the input path; this tile has no figure for it.

## 4. Open questions (for coordinator)
1. C1 width: 15,360 or 16,384? Recommend 15,360 × 9,600 for X9 (matches SKU and panel).
2. C4 link generation: PCIe 6.0 or 7.0? PCIe 7.0 ×16×3 = 6.14 Tbps, which fits the 16K uncompressed budget at 33% damage.
3. C6: 6-primary RGBMCY (Puretone) vs "5-channel". Recommend 6-primary.
4. C7: what is the bit count for 96-bit colour? Recommend stating the channel layout explicitly.
5. D2 needs a panel-side storage node. Ask Sony/ASUS through the coordinator.

## 5. Files
- `docs/v2/intel/eventide/tiles/display/README.md` (this file)
- `docs/v2/intel/eventide/tiles/display/figures.py` (arithmetic; run with `python3 -I figures.py`)
