# Round 261: kept-decision reconciliation, next 5 (ST3, P2, PH2, PH3+TH3, ST1b)

Research only. Read-only check against origin/v2-docs. PH1-Z was done in r260 (now rank 29). All items stay "proposed"; Francis decides.

| Item | Kept decision touched | Remains new | Score |
|---|---|---|---|
| ST3 hibernate battery reserve (TB-memory SKUs) | Kept "every chip idles below 1 W"; kept ZAM 06E-M long retention + active power-down (l.24) | Whole item. The kept items lower the sleep floor but do not reserve energy to write the image out on a dying battery; r173 SR floor still applies until ZAM's V2 topic sets the power-down numbers | none |
| P2 secure biometric mode on LPNPU | Zero-cost security rule (Dec 16, all 4 nodes); V1 PSM Windows Hello root | Whole item. A protected NPU partition needs isolation logic, so it is a Francis question under the kept rule (with P1, ST4+ST5) | none |
| PH2 verified cold/update boot via UFS 5.0 inline hashing | V1 Boot Guard + Secure Boot Chain (EVENTIDE-INVENTORY l.475-496); approved 14A-E roster S2 TPM 2.0 v1.85 PQC | Inline hashing on the storage path. Extension: hash results feed the kept measured-boot chain and can be signed with the approved PQC keys | none |
| PH3+TH3 skin-temperature limits + predictive throttle | Kept Island Sense Mesh (on-die), Tj <= 105 C enforced by HWTD, VC-fin dock canon | Chassis skin sensors and the skin model in HWTD. Die sensing is kept; skin is not. Extension of HWTD policy | none |
| ST1b decoder IP for Druid-only SKUs | Kept Elementalist game-compression engine (game-compression.md: GDeflate/Zstd decompressor) | The kept engine lives on Elementalist tiles. Druid-only SKUs (e.g. Core i500) do not get it, so a reused copy of the same engine IP is still new | none |

## Result
- No re-scores. P2 joins P1, ST4+ST5 on the "needs area, Francis question" list.
- PH2 now names the approved 14A-E TPM 2.0 v1.85 PQC as the signing path (extension wording only).
- Top 10 unchanged.
