# Round 173: ST3 second pass (guaranteed-hibernate battery reserve, TB-memory SKUs)

> **Update (round 224):** Third pass: Windows 11 Insider (Jul 2026) adds adaptive hibernate (less above 80 %, sooner below 10 %). Layers cleanly over ST3's 0.1-1.3 Wh hardware reserve; time trigger still Eventide-side. Rank 21 unchanged (round224/246).

Research only; everything here is proposed. Francis decides. ST3 is rank 23 (value 1.40, confidence 0.7, status N). It came from r10 and was re-scoped in r18.
- r117 (round117/122) audited it:
  - fixed the sustained-write assumption (SLC cache);
  - capped the image to the SSD's fast-write window (0.1-1.3 Wh);
  - used PH1-Z (r114) to argue that hibernation would be rare.
- Numbers re-checked across r10, r18, r114, r117 and **r166**.

## V1 check (first)
- r117's grep stands. The only V1 hibernate line is the PSM's: CSME stays "active even during suspend, hibernate, or standby". There is no hibernate reserve, no critical-battery action and no hibernate time.
- V1 storage: "NVMe 3.0 ~24 GB/s sequential PCIe 6.0 ×4 · 2". Not a re-proposal.

## r166 changes ST3 (the main point of this pass)
- r117 #7 used PH1-Z's linear figure: 2 TB in self-refresh at 10× = 0.13 W, so 1 Wh lasts ~7.7 h and hibernation is rare.
- r166 found that sleep-temperature self-refresh is **floor-dominated** (Micron LPDDR4X IDD6 is identical for the full array and 1/8 array at 25 °C). With a 10× refresh cut, 2 TB costs:

| Floor | 2 TB SR | 1 Wh lasts |
|---|---|---|
| Gated to 5 % (proposed PH1-Z periphery gating) | 0.19 W | 5.3 h |
| 30 % | 0.48 W | 2.1 h |
| 70 % | 0.94 W | 1.1 h |

- **So r117's "hibernate becomes rare" is reversed.** On 1-2 TB SKUs, an overnight lid-close drains well past a 1 Wh reserve unless the floor is gated. Hibernation becomes the **routine overnight path**, not just the critical-battery action. ST3's capped-image, guaranteed-reserve design is exercised every night, which raises its importance.

## A/S numbers still open
| # | Number | Label after r117 | Status |
|---|---|---|---|
| 4 | Image capped to SLC cache → 0.1-1.3 Wh | A (design) | Kept |
| 5 | **~40 W during hibernate** | A | **Weakest: checked this round** |
| 6 | Free SSD space ≥ image | A | Kept |
| 7 | PH1-Z makes hibernate rare | E (r114) | **Reversed by r166** (above) |

## Weakest number: hibernate write power
- **Samsung 9100 PRO datasheet (Rev. 2.0):** average active **write power 7.2 / 7.9 / 8.2 / 8.8 W** across capacities (FIO, desktop host). Two striped drives (X9 has two ports) draw **~16-18 W** for storage.
- The rest of the path is the ZAM read, the MC, inline encryption (ST4+ST5) and one awake core. On Eventide's efficiency silicon that is plausibly ~5-15 W (A).
- **Result:** ~20-35 W total. r117's 40 W is **conservative**, so the reserve figures (0.1-1.3 Wh) are upper bounds. #5 becomes **G for the storage share, A for the rest**.

## Proposed rule updates
- Trigger: **hibernate after a set standby time or when the reserve is reached, whichever comes first.** At the ungated floor that is about 1-2 h on 2 TB SKUs. With PH1-Z periphery gating it is about 5 h.
- This links ST3 to the r171 Francis question on PH1-Z (periphery gating vs resume latency). If he picks fast resume, ST3 hibernates nightly. PH2's ~9 ms verify (r172) then keeps the resume short anyway.

## Re-rank (documented)
- **Impact 2.0 → 2.5.** r166's self-refresh floor makes overnight hibernation routine on TB SKUs, so the guaranteed reserve protects the everyday experience, not only an edge case.
- Confidence stays 0.7. Value 1.40 → **1.75**. The top 10 is unchanged.

## Sources
- Samsung NVMe SSD 9100 PRO datasheet Rev. 2.0: https://download.semiconductor.samsung.com/resources/data-sheet/Samsung_NVMe_SSD_9100_PRO_Datasheet_Rev.2.0.pdf (downloaded, pdftotext; active write 7.2-8.8 W avg).
- Micron LPDDR4X IDD6 (via r166); Tom's Hardware 9100 Pro sustained write and Windows hiberfile defaults (via r117).
