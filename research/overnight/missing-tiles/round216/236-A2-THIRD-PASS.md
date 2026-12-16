# Round 216: A2 third pass (sensor I/O + batching front end feeding GNA)

Rank 12, status E (extends V1 LP Island + always-on inference). Research only, proposed; Francis decides.

## The assumption that could move
A2's status: V1 Eventide has 0 hits for sensor hub/ISH (r161), so A2 is framed as an extension. If real Intel had dropped its sensor hub, A2 would be a new block; if Intel still ships one, A2 is Intel lineage that V1 simply doesn't name.

## New evidence
- Phoronix (22 May 2026): Intel Integrated Sensor Hub (ISH) firmware for HP Panther Lake laptops was upstreamed to linux-firmware.git. ISH is a co-processor that handles input hardware and sensors off the main cores to cut power; the Linux driver is open and long upstream, but each OEM needs its own binary firmware blob (an earlier Phoronix report covered Dell's XPS Panther Lake blob separately).
- So Intel's real 2026 client SoC still ships a sensor hub. A2 is grounded as Intel lineage (G), not a novel block.

## What changes
- Framing (proposed): A2 = the Eventide successor of Intel's ISH, folded into the LP Island and feeding GNA (V1 doesn't name ISH, so this stays an extension, never "V1 forgot it").
- New design rule from the per-OEM blob problem: A2 should run one Intel-signed firmware with a standard HID-sensor interface and per-device sensor tables, so Linux/Windows support doesn't wait on each OEM's blob.

## Verdict
- Confidence kept at 0.9 (already at the cap used for top items). Rank 12 holds; top 10 unchanged.
