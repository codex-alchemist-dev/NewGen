# Spot audit of brief numbers vs the SKU model (Dec 16, 08:57Z)

Re-ran `buildModel()` on all 107 codes (model only, generator not run).

| Claim in briefs | Brief | Model now | Result |
|---|---|---|---|
| SKUs total | all | 107 | Matches |
| SKUs with V8 HyperBOOST | Q8 | 46 | Matches |
| V8 SKUs with fewer than 8 UHP cores | Q8 | 25 | Matches |
| V8 SKUs that are locked (no K) | Q8 | 34 | Matches |
| SKUs carrying Elementalist (E-series) | H1, PS-1 | 10 | Matches |

No corrections needed. Script: /tmp/work/spot.js (scratch).
