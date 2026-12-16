# Round 70: "Start here" set on the docked X7 (1,100 W)

This is research only, and everything here is proposed. The script is `x7_dock.py` and its output is in `.out`. It mirrors round 61's X9 check.

**V1 inputs (SKU page X7-579HKX):**
- Unleashed is 1,100 W, docked.
- 204 physical cores and 216 threads, of which 16 are UHP (Solar Eclipse). V8 HyperBOOST runs on 8 UHP cores in 8-40 ms windows.
- ZAM is 1 TB at 5,500 GB/s.
- L4 is "~32 MB SRAM + 3 GB".

Round 22 gives X7 a docked peak of ~80-87 °C. That is budget arithmetic, because X7 has not been floorplanned; I use 87 °C. X7-579HKX has V8, so it gets the thermal-gate pad, per Francis's rule for V8 units.

## Results vs X9
| Item | X7 at 1,100 W | X9 at 2 kW (round 61) | Differs? |
|---|---|---|---|
| A4 + R4-5 | 63 W loss, 24 A at 48 V, Tj ~89.1 °C (A: X9's 0.034 K/W per W of regulator loss) | 114 W, 44 A, 98.6 °C | Much more margin (~16 K) |
| B1 | 86 G lines/s and 8.6 mW of compares at V1's 5.5 TB/s (24.8 mW at the kept V2 ~15.9 TB/s). No extra ZAM traffic | 656 G lines/s, 66 mW | Same design |
| B1 in Kache / IGZO refresh | ~0.44-4.4 mW per GB at 0.2 s. X7's V2 IGZO room is not set (V1 L4 is 3 GB) | 5-53 mW for 12 GB | **Flag:** X7's IGZO size is open |
| MF1 | 41 core-s a day, 203 scans, ~16 of them on UHP cores | 74 core-s, 370 scans | V8 rule unchanged |
| TH2 abort line | 8.1× nominal, or 7.3× with A4 | 3.2× / 2.4× | **X7 tolerates ~3× worse contact** |
| Half-pad gap (round 66, scaled) | +7.8 K → 94.8 °C (97.0 with A4): safe | 108.9 °C: unsafe | X7 is safe even if a gap is missed |
| DBG1 ZAM spill | 0.145 % of ZAM bandwidth at V1's 5.5 TB/s (0.05 % at V2) | 0.019 % | Higher share, still negligible |

## Proposed
- **Per-SKU abort lines.** If one dock design serves both X7 and X9, the HWTD reads its SKU and applies that SKU's limits: X9 2.4× or 3.2×, X7 7.3× or 8.1×. A shared X9 line would make X7 hold and ask for re-seats on contacts that are harmless for it.
- Keep the 5-pair layout on X7 for diagnostics, so a degrading dock shows up before it is ever docked to an X9.
- Everything else (MF1/V8, the DBG1 ring and spill, B1) carries over unchanged.

## Flags
- **ZAM bandwidth:** V1's X7 page says 5,500 GB/s, while round 22 used the kept V2 ladder (~15.9 TB/s sustained). Both are shown. Which one stands is a V2 matter, not this thread's.
- **X7's V2 IGZO room** is not set.
- **X7's Tj** is round 22's budget figure, not a HotSpot run.

> **Update (round 84):** at the shared 0.01-0.3 pJ/bit basis (round 82), 12 GB at 0.2 s is 5-155 mW, ~0.4-13 mW per GB.
