# Round 190: CAM1 second pass (in-chassis multi-sensor camera ports)

> **Update (round 244):** Third pass: MIPI C-PHY v3.0 release (May 2025) gives +30-35% per lane and up to 75 Gbps over a short channel, consistent with 3 trios x ~25 Gbps (~36% headroom on the 55 Gbps worst case). No re-rank. See round244/273-CAM1-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 43, value 0.79, conf 0.9. Status N.

## V1 re-check
Re-grepped Intel/Eventide/** (style and script stripped) for MIPI, CSI-2, C-PHY, D-PHY and A-PHY. **Zero hits** (count printed in this round's run). r135 stands: V1's camera story is tethered α cameras over USB-C/TB ("Synchronous tethering of 4x α1 cameras") into the 201 MP IPU 8.2. It has no in-chassis sensor port. G.

## New evidence
- **"An 18.24-Gb/s, 0.93-pJ/bit Receiver With an Input-Level-Sensing CDR Using Clock-Embedded C-PHY Signaling Over Trio Wires"** (IEEE journal; via IEEE Xplore 9684018 / BVB catalogue). A published C-PHY trio receiver at **0.93 pJ/bit and 18.24 Gb/s**, i.e. at the C-PHY v2.1 per-trio rate. G (title figures; full text not read).

## What it changes
- r135's weakest input, **Rx ~1.5 pJ/b (A), is conservative.** At 0.93 pJ/b the ~55 Gbps four-stream worst case costs **~51 mW**, not ~82 mW. G (arithmetic) on a G figure from an older node.
- That is a small number either way, so CAM1's cost driver remains **package area on Atom** (12x10 mm, open since round 8), not power.
- **No re-rank.** The power line was never the limiting factor, and cost 2.0 is set by area/package risk.

## Rule (proposed, unchanged)
- 3 C-PHY trios (v3.0 gives headroom at 24.9 Gbps each) on IPU 8.2, with the analog on 14A-E (node rule). Atom/Atom Ultra come first.
- V1's tethered α path stays.
- Always-sensing camera paths belong to the LPNPU/A2 front-end, not CAM1.

## Still open
- Atom package fit (CAM1 ~1-2 mm2 plus G1/U1/T1/F1).
- IPU 8.2 stream concurrency (V1 states 201 MP but not concurrency).
