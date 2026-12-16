# 337 · Kept-decision sweep, value ranks 1-30 (round 302)

Same method as r301 (/tmp/sweep2.py over the same kept files on origin/v2-docs). Noisy terms (RMA, ISH, ROD, SLM, Klangkerne) were re-run whole-word, and "Sense Mesh", "ageing monitor", "self-heal" and "telemetry" were added because the Dec 16 reliability and Vmin decisions use them. Ranks 21-30 were checked against kept files one by one in r290-r300 and are summarised in 335; they are not repeated here. Proposed only; Francis decides.

| Rank | Item | Key terms | Kept hits | Verdict |
|---|---|---|---|---|
| 1 | B1 | memory tag, ChkTag, MTE | none | not covered |
| 2 | TH2 | thermal ping, thermal-path resistance | Island Sense Mesh + Tj ≤ 105 °C (FRANCIS-DECISIONS l.84, l.139) | as reconciled: sensors kept, online R_th + dock ramp gate new |
| 3 | MF4 | RMA, black box (whole word) | none | not covered |
| 4 | AUD1 | beamform, AEC, ambisonic | tech-roster l.133 T2 = radio uplink beamforming (not microphones) | not covered |
| 5 | TH1=T4 | virtual hotspot, thermal sensor | Island Sense Mesh shared with HWTD (l.84) | as reconciled: sensors kept, virtual model new |
| 6 | ST4+ST5 | inline crypto, crypto-erase, BitLocker | none | not covered (area question for Francis stands) |
| 7 | DBG1 | trace hub, timestamp, Jank | api-feature-audit.md l.76 GPU latency timestamps (already the basis) | as reconciled |
| 8 | XB6 | Klangkerne (whole word), head pose | Klangkerne base die / SoRT stack only (foveros-2 N2, N3) | not covered |
| 9 | A3+MF1 | lifecycle, in-field scan, known-answer | ageing monitors + idle self-healing (l.69, l.102) | as reconciled: agent policy + idle in-field scan/KAT new |
| 10 | PW5+PH5 | fuel gauge, brownout | none | not covered |
| 11 | G1 | GNSS, GPS | none | not covered |
| 12 | A2 | ISH, sensor hub (whole word), hinge, free-fall | none after re-run | not covered |
| 13 | A9 | privacy, camera shutter | none | not covered |
| 14 | D1 | ROD, refresh on demand (whole word), adaptive refresh | none after re-run (V1 page only) | not covered |
| 15 | TH4 | fan | false hit (api audit "fog") | not covered |
| 16 | P1 | anti-replay, memory integrity | none | not covered (area question stands) |
| 17 | AUD2 | speaker protection, smart amp | none | not covered |
| 18 | C10=I2 | event sensor, Prophesee | none | not covered |
| 19 | CAM3-4 | S-Log, APV, genlock | none | not covered |
| 20 | ST3 | hibernate | none | not covered |
| 21-30 | see 335 | | | C9 dropped (r296); PH1-Z re-framed (r298); rest unchanged |

**Result:** no new drops or re-scores in ranks 1-20. Every kept overlap (TH2, TH1, DBG1, A3+MF1) was already handled in the r260-r268 reconciliation. Top 10 unchanged.

**Sweep total (r296-r302):** across all 58 ranked rows, one drop (C9), one re-frame (PH1-Z), one re-score (A8 cost), one partial note (C4). The kept-decision check is now complete against everything on origin/v2-docs as of this round.
