# 330 · Freshness pass, rank 27: C9=W1 (Wi-Fi 8 on the Killer S1)

**Item:** make V1's Killer S1 Wi-Fi 8 (IEEE 802.11bn, UHR) capable. Merged into tile-tech W1 in r35.

**Finding (kept-decision check, first):** this is **already kept**. The approved 14A-E tech roster (origin/v2-docs docs/v2/intel/nodes/14A-E/tech-roster.md l.117, item S1) lists "Wi-Fi 8 (IEEE 802.11bn) ... Hosted on: Killer S1 (RF front end and PHY)", and the 14A-E README (l.470) records "Wi-Fi 8 on the Killer S1 tile. Yes." Francis approved everything in 14A-E on Dec 16 and the node is locked. Earlier passes (r35 merge, r262 reconciliation) missed this.

**Action:** dropped as already decided in V2. In rank_all.py the row is commented out with a reason, and STATUS now reads "D kept in V2". Ranks 28 and below move up one place. Top 10 unchanged; the live count of 53 is unchanged because C9 was already a merged (M) row.

**Freshness (for the record):** client silicon exists, e.g. Qualcomm FastConnect 8800 (MWC, Mar 2026), Broadcom (Oct 2025) and MediaTek Filogic 8000 (CES 2026). The kept roster already dates certification to January 2028 (Wi-Fi NOW) and IEEE approval to May 2028.

**Note for tile-tech (read-only to me):** tile-tech W1 is covered by the same kept roster item. W2-W4 (NTN Sky Link, trusted proximity, deterministic slot) are not covered by it.

Sources: origin/v2-docs docs/v2/intel/nodes/14A-E/tech-roster.md l.117 and README.md l.470-497; https://www.cnx-software.com/2026/03/03/qualcomm-wifi-8-solutions-fastconnect-8800-mobile-client-and-qualcomm-dragonwing-networking-platforms/ ; https://www.tomshardware.com/networking/mediatek-unveils-filogic-8000-wi-fi-8-family-at-ces-2026-new-chipsets-expected-to-arrive-later-this-year
