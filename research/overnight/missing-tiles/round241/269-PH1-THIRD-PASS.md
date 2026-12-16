# Round 241: PH1 third pass (phone-tier budget inside V1 Connected Standby)

Item: PH1, rank 40. No separate second-pass doc exists; the last full review is the r132 audit (round132/137). This pass works from that.

## Movable assumption
Modem DRX at **6 mW** (r7/r132, A). It is the largest single line in PH1's ~10.5 mW budget (r132 §3), and r132 §6 already said Eventide can't move it much.

## Fresh source (G)
Jorke, Schippers, Wietfeld (TU Dortmund), "Empirical Comparison of Power Consumption and Data Rates for 5G New Radio and RedCap Devices", IEEE CCNC 2025 (author version), fetched:
- 5G NR module (Quectel RM520N) in DRX: **34.8 mW** average.
- 5G RedCap module (Quectel RG255C): **21.9 mW** in DRX/eDRX (RRC Inactive) and 21.8 mW in eDRX (RRC Idle). The authors call this "still too high for longer battery life".

## What it changes
- Measured 5G sleep power is **3.6-5.8x** the 6 mW assumption. These are M.2/LGA modules with their own PMIC and dev-board overhead, so phone-integrated modems are probably lower (A). Even so, the cellular-attached ~10 mW target is now in doubt.
- Sanity check: whole good phones overnight ~40 mW (r132 §4). A 22-35 mW modem would be most of that, which fits.
- **Re-rank: conf 0.8 -> 0.7** (documented on the rank_all.py line). Value 0.93 -> 0.82; still rank 40. Top 10 unchanged.

## Rule (proposed)
PH1 splits into two published tiers:
- **Wi-Fi / LP-Island standby** (cellular detached or on Wi-Fi calling): ~10.5 mW holds (PASR + NV-flop LP Island state). This keeps the "~2.5 months" headline.
- **Cellular-attached standby**: budget is set by the modem, ~25-40 mW with today's 5G sleep figures. HWTD prefers Wi-Fi paging when a known network is in range, and asks for eDRX where the network allows it.

Reliability rule (Francis, 16 Dec): no twins, no derating; PASR is a standby-only state with no runtime cost. Compliant.

## Still open
A phone-integrated 5G modem sleep figure (the modules here are an upper bound).
