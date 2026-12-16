# Round 132: PH1 assumption audit (phone-tier budget inside V1 Connected Standby)

> **Update (round 241):** Third pass: measured 5G modules sleep at 21.9 mW (RedCap) to 34.8 mW (NR) in DRX (TU Dortmund, IEEE CCNC 2025), against the assumed 6 mW. Re-ranked conf 0.8 -> 0.7 (still rank 40). PH1 splits into a Wi-Fi/LP tier (~10.5 mW holds) and a cellular-attached tier (~25-40 mW). See round241/269-PH1-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: PH1 (round7/16 line 20, renamed in round 8), rank 40: a per-rail milliwatt budget for Atom/Atom Ultra **inside** V1's Connected Standby: ~19 mW today (41 days on 18.5 Wh) -> ~10 mW with partial-array self-refresh (PASR, 4 GB live) and retained LP Island state (76 days). PH1-Z (ZAM) was audited in round 114; this round covers the rest.
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- Darkmont: "Connected Standby — Modern standby with full network connectivity at sub-2W system draw. Instant wake, fresh notifications, zero boot delay." G (verbatim; laptop-level figure).
- SKU/P9-597DXL: "Minimum Assured Power (Supersaver) 0.05W"; battery floor "LP Island only — UHE/LPE cores idle-parked, screen dimmed, media and radio blocks power-gated". So Supersaver is a **display-on** floor, not screen-off standby (round 7 correction stands). G.
- Thread Director keeps LPE alive through standby for wake-on-voice; GNA idle "<1 mW (always-on standby)" (round 8 pre-pass). G.
- Consequence: V1 gives no phone-tier screen-off budget. PH1 is an extension of V1 Connected Standby. Not a re-proposal. G.

## 2. Key number re-checked: DRAM self-refresh
- Round 7 assumed **0.3 mW/GB** (A).
- Micron LPDDR5X datasheet (MT62F512M32D1, 16 Gb package), Table 16 full-array self-refresh at 25 C typical: IDD61 0.17 mA (VDD1), IDD62H 0.42, IDD62L 0.01, IDD6Q 0.03 -> 0.17x1.8 + 0.42x1.05 + 0.01x0.9 + 0.03x0.5 = **0.77 mW per 2 GB = 0.39 mW/GB**. **G** (datasheet typical; supply voltages are nominal LPDDR5X rails, A).
- A Lexar guide claims 5-8 mW/GB in self-refresh and 1.5 mW/GB for PASR-refreshed regions; this is **not** supported by the Micron datasheet and is not used. G (conflict noted).
- LPDDR6X is assumed no worse than LPDDR5X per GB (A).

## 3. Budget re-run with 0.39 mW/GB
| Case | Round 7 | Re-run | Days on 18.5 Wh |
|---|---|---|---|
| Today (28 GB SR + modem DRX 6 + Wi-Fi beacons 2 + LP Island/PSM 2 + hub 0.5) | 18.9 mW | **21.3 mW** | 41 -> **36** |
| PH1 (PASR 4 GB live + retained LP Island state 0.5) | 10.2 mW | **10.5 mW** | 76 -> **73** |
The headline (~10 mW, ~2.5 months) holds. G (arithmetic) on A rails. Modem DRX (6 mW, A) is still the biggest item.

## 4. Real-phone comparison
- Computerworld (Pixel 4 vs 3a, "not scientific"): Pixel 3a lost **3 points overnight**; a Pixel 4 lost 8-16. G.
- 3 % of a ~11.6 Wh pack over ~8 h = **~43 mW** (A on hours and pack size). So today's good phones sit around ~40 mW; PH1's 10.5 mW is ~4x better, mostly from PASR and a gated LP Island. Aggressive but bounded by real parts. A.

## 5. Dependency update
- Round 7 held LP Island state in "C7 MRAM". C7 was re-framed (r108) to ride Francis's **kept 06E ferroelectric NV flops**; PH1's retained-state line now cites that kept tech, not MRAM. G (kept decision). PH2 already dropped its C7 dependency (r115).

## 6. Trade-offs (up front)
- PASR at 4 GB live means apps beyond 4 GB are dropped or compressed before sleep; wake to a heavy app is slower. A.
- Modem DRX 6 mW is a network-set paging cycle; Eventide can't move it much without eDRX/PSM network support. A.

## 7. Ranking
Kept at **0.93** (rank 40). The self-refresh figure is now grounded (0.39 vs 0.3 mW/GB) and the headline holds. No change to rank_all.py.
