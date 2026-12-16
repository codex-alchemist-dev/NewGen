# Round 254: ST2 third pass (inline near-storage filter + optional NVMe Computational Programs host support)

Item: ST2, rank 55, value 0.20, conf 0.6. Second pass: round200/213. Split from r141: ST2a host inline filter (kept); ST2b Computational Programs host support (optional, "near-zero silicon").

## Movable assumption
ST2b's "near-zero silicon, driver-level option": it assumes an OS host driver will speak the NVMe Computational Programs command set (ratified Jan 2024) once Phison-class AI SSDs ship.

## Fresh source (G)
Linux kernel docs 7.3, "Linux NVMe feature and quirk policy", fetched. A feature must be (1) "specified in a release version of an official NVMe specification" or ratified TP, (2) "not conflict with the Linux architecture, nor the design of the NVMe host driver", and (3) have "a clear, indisputable value-proposition and a wide consensus across the community". "Vendor specific extensions are generally not supported." The page does not mention Computational Programs.

## What it changes
- Criterion 1 is met (ratified). Criterion 3 (wide consensus) is the gate, and with the device market still concept-stage (Phison, Nov 2026) there is no consensus yet. So ST2b host support in mainline Linux is **not something Eventide can count on at launch**. A.
- ST2b therefore stays an Intel-driver / Windows-side option (Eventide controls its own storage stack via the VMD/RST path), not a mainline-Linux assumption. ST2a (inline filter in the I/O tile) does not depend on any of this.
- Overlap check (read-only origin/v2-docs): no kept computational-storage or near-storage entry (grep at top of this round's run returned none). No overlap.
- Reliability rule: no runtime cost when unused; ST2a sits after ST4 inline decrypt. Compliant.
- No re-rank. Conf stays 0.6.
