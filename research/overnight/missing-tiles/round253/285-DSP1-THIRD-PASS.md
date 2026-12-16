# Round 253: DSP1 third pass (phone panel link: MIPI DSI-2 TX on Atom)

Item: DSP1, rank 54, value 0.23, conf 0.7. Second pass: round199/212.

## Movable assumption
r199's rule: one DSI-2 TX **sharing CAM1's C-PHY block**. That assumes the C-PHY IP serves display as well as camera at the CAM1 version (v3.0, 18-Wirestate, r244).

## Fresh source (G)
MIPI Alliance C-PHY specification page, fetched:
- "Supports MIPI CSI-2® and MIPI DSI-2™ in low-power, high-speed applications for interconnect lengths up to 4 meters".
- Latest version: **"MIPI C-PHY v3.1 (December 2025)"**.
- The v3.0 description is camera-specific: "For camera applications, C-PHY v3.0 enables the use of lower symbol rates or lane counts". No DSI-2 + 18-Wirestate statement.

## What it changes
- Sharing one C-PHY block between CSI-2 and DSI-2 is spec-supported (G). The sharing rule holds.
- The display trio should run in **standard C-PHY mode** (v2.x rates, ~13.6 Gbps panel fits one trio per r199), not the camera-only 18-Wirestate mode, until MIPI states DSI-2 support for it. A (the page is silent, not negative).
- Current spec is v3.1 (Dec 2025); the CAM1/DSP1 shared block should target v3.1 IP. G.
- Overlap check (read-only origin/v2-docs): the 14A-E tech roster (P8) lists MIPI SoundWire I3S only (Klangkerne/GNA); no C-PHY, CSI-2 or DSI-2 block is kept. No overlap. The 14A-E PHY roster is where a shared C-PHY would sit (node rule: analog/PHY on 14A-E).
- Reliability rule: no runtime cost; shared PHY saves area. Compliant.
- No re-rank. Francis Q (DSI-2 for third-party panels) and the eDP version note stay open.
