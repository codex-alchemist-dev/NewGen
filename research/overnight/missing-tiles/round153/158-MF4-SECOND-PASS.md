# Round 153: second pass on MF4 (signed RMA black box)

> **Update (round 207):** Third pass: Samsung 8 nm MRAM (Feb 2026) and 5 nm MRAM cell (VLSI Jun 2026, AEC-Q100, to 150 °C; volume 2027). eMRAM no longer forces a mature node; Q22 stays Francis's. Rank 3 unchanged (round207/222).

Research only. Proposed; Francis decides. Not V2.

## Earlier work re-read
- r13: the original MF4 item.
- r44: store sizing.
- r97 (round97/102): assumption audit. It grounded area, retention, endurance and write speed on Intel 22FFL eMRAM.
- r132: retained state re-cited to the kept 06E ferroelectric NV flops.
- Q22: which node hosts the NVM.

r97 left two A items:
- #5, the host node. This is Francis's Q22, not physics.
- #7, magnetic immunity near the dock's magnets. **#7 is the weakest number that physics can check, so this round quantifies it.**

## Fresh evidence (web, this round)
arXiv 2409.05584, "Impact of external magnetic fields on STT-MRAM":
- **Standby:** STT-MRAM "can withstand magnetic fields up to a few hundreds of mT", because the storage layer's coercivity is ~0.5-0.6 T.
- **Write:** the most sensitive case. Opposing fields can starve the write, worst at the lowest specified temperature. Current products operate "without error in fields up to a few tens of mT to one hundred mT".
- No per-vendor eMRAM immunity spec is quoted. Older Everspin Toggle MRAM is rated 2.5-15 mT. (G)

## Dock-magnet field (my calculation, A)
On-axis field of one NdFeB disc magnet (Br 1.3 T, 10 mm diameter, 3 mm thick). Magnet size is assumed for a magnetic docking latch.

| Distance from magnet face | Field |
|---|---|
| 1 mm | ~279 mT |
| 5 mm | ~92 mT |
| 10 mm | ~25 mT |
| 20 mm | ~4.6 mT |
| 30 mm | ~1.5 mT |

## Reading
- **Standby retention is safe at any realistic distance.** Even 1 mm (~280 mT) is at the edge of "a few hundred mT". At ≥5 mm the margin is large.
- **Writes are the risk.** MF4 writes during faults and crashes, and those can happen while docked. At 10 mm (a magnet straight under the package, through the chassis and VC) ~25 mT sits inside the "few tens of mT" band. That is marginal.
- **A simple rule removes it:** keep every dock latch magnet ≥20 mm (laterally) from the PSM tile, so the field stays ≤~5 mT. The 58.4 x 71.3 mm B6c package and a ~300 cm² contact pad leave room for that. Alternatives are a mu-metal patch over the PSM, or the field-immune kept 06E ferroelectric NV route on dock SKUs. r97 already leaned that way.
- Endurance (>270x margin at a daily wrap), retention (10 years at 105 °C) and area (0.19 mm²) are unchanged from r97.

## Verdict
- **Confidence kept at 0.9.** #7 moves from an unquantified A to a bounded placement rule (magnets ≥20 mm from the PSM, or the ferroelectric route).
- Value 3.60, rank 3. The top 10 is unchanged. No change to MORNING-BRIEF.md or HANDOFF.md.
- Note for the dock / thermal-gate design (coordinator canon): latch magnets ≥20 mm from the PSM tile's footprint.
