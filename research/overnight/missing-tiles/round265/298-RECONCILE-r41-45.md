# Round 265: kept-decision reconciliation, next 5 (R2, DSP3, CAM1, C5, A5)

Research only. Read-only check against origin/v2-docs. All items stay "proposed"; Francis decides.

| Item | Kept decision touched | Remains new | Score |
|---|---|---|---|
| R2 MLO link parking at low load | V1 Killer S1 Full MLO; approved 14A-E roster S1 Wi-Fi 8 (802.11bn) | Whole item. Wi-Fi 8 is the approved radio generation; link parking is a power policy on it (gaming band exempt) | none |
| DSP3 display-pipe scaler/colour engine | Kept display tile + direct-scanout overlay planes (Elementalist §7b); floorplan 2DKR overlay pipes with scaler + HDR (sizing, not a Francis decision) | Colour engine: Puretone-safe gamut mapping for 6-primary panels. The scaler part is already in the floorplan sizing; impact was already 1.0, so no re-score | none |
| CAM1 in-chassis multi-sensor camera ports | Approved 14A-E roster P8 PHY/SerDes (no MIPI camera PHY listed; only SoundWire, r253); V1 IPU 8.2 | Whole item. The camera PHY (C-PHY v3.0, r244) would be a 14A-E PHY addition, so hosting it there needs Francis's OK under the node lock | none |
| C5 = tile-tech Z3 | Merged (r35); kept "logic in ZAM base die" (Elementalist targets.md) | Handled in tile-tech Z3 | n/a |
| A5 DLB inside HWTD for every family | V1 Xeon-only DLB; kept HWTD director cores | Whole item (moves the V1 Xeon DLB idea into the kept HWTD for all families) | none |

## Result
- No re-scores. Top 10 unchanged.
- Node-lock note: CAM1's camera PHY is not on the approved 14A-E roster, so it is a Francis question if it goes on 14A-E.
