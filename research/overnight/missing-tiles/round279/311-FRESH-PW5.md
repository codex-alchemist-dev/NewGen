# Round 279: freshness pass, top-10 item 10, PW5+PH5 (impedance fuel gauge + brownout current limit)

Research only. Last checked in r232 (third pass, 2026 sources). Reconciled in r258: the kept per-island regulators are the brownout actuator.

## Search (Dec 16 2026)
- "battery fuel gauge peak power prediction laptop brownout 2026 TI Impedance Track new gauge" (standard).
- Not cited before in this research: **TI BQ41Z50 (2-4 cells in series) and BQ41Z90 (3-16 cells), "Dynamic Z-Track" algorithm** (AllAboutCircuits, 4 Aug 2025). It replaces Impedance Track's static RC models with live resistance tracking, keeps state-of-charge "within 1%", and says stale resistance can cause errors up to 60%. TI claims up to 30% longer run time versus traditional methods (no test conditions given). The article does not mention peak-power prediction.
- Nothing newer than r232's 2026 sources.

## Effect
- No re-score (already confidence 0.9, rank 10). The BQ41Z50 is added as a "based on" line: a shipping gauge in the laptop pack range (2-4S) that tracks cell resistance live, which is the input PW5's brownout limit needs. The peak-current limit itself stays PW5's own addition on the kept regulators.

Sources: https://www.allaboutcircuits.com/news/promising-longer-run-times-ti-rolls-out-predictive-battery-management/ ; https://www.ti.com/document-viewer/lit/html/SLUAB20A/GUID-779B8C38-A9A6-4AEE-A1C1-223751A6365A
