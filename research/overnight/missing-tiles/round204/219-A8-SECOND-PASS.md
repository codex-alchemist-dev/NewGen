# Round 204: A8 second pass (high-speed Ethernet / RDMA NIC + IEEE 1588)

Rank 59 (last ranked item), status E (extends V1 I/O tile Intel 2.5GbE 802.3bz). Research only, proposed; Francis decides.

## V1 grep (Intel/Eventide, style/script stripped)
- "2.5GbE" and "Ethernet" appear on 2 pages only: Tile/IO and the Eventide hub. 0 hits for RDMA, 1588, PTP, 10/25GbE.
- r148's reading holds: A8 is an extension of the V1 2.5GbE port, not a re-proposal.

## Fresh source
- Intel Ethernet Controller E830 (product brief + Intel newsroom launch): up to 200 GbE (2x100/8x25 configs), RDMA (iWARP and RoCEv2), IEEE 1588 PTP hardware timestamping with Precision Time Measurement, aimed at edge and data-centre servers. Shipping as E830-CQDA2 / XXVDA2 OCP 3.0 adapters (Mouser listing). (G for the feature set; exact power not re-extracted, A.)
- This is the real Intel IP the Xeon 500 version would descend from. r148's laptop power case (10GBASE-T PHY ~2.5 W/port, so it belongs in the dock) is unchanged.

## Verdict
- Unchanged: impact 1.7, reach 1 (Xeon only, laptops via TB6/C3 dock), cost 4.0, confidence 0.7. Rank 59 holds.
- Trade-off up front: putting E830-class MACs on a Xeon I/O tile costs area on 14A-E, and the PHY/SerDes still has to live at the package edge; with C3 present, the dock link can carry the NIC instead.

## Second pass complete
This finishes the second pass over all 59 ranked items (merged M items were covered by their parents). Next: a third pass from rank 1, using fresh 2026 sources only where a verdict could move.
