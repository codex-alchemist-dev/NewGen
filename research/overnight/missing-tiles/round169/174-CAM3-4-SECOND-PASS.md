# Round 169: CAM3-4 second pass (S-Log3 preset + APV codec)

> **Update (round 222):** Third pass: Xperia 1 VIII (May 2026) help guide still lists only S-Cinetone for mobile; no S-Log/LUT/10-bit. Lineage pitch holds. Rank 19 unchanged (round222/244).

Research only; everything here is proposed. Francis decides. CAM3-4 is rank 19 (value 1.80, confidence 0.9, status N). Rank 18 C10 is merged into tile-tech I2, so it was skipped. The first audit was r113 (round113/118). It reframed APV as "Android interchange + royalty-free", since V1 BionzXR already has ProRes. It also left "Sony phones ship S-Log3" as A (not confirmed). Numbers were re-checked across r8, r17 and r113.

## V1 check (first)
- r113's grep stands:
  - BionzXR codec list: AV2, AV1, H.266, H.265, H.264, VP9, VP8, MPEG-4, VC-1, VRV1/2, **ProRes** ("First Non-Apple ProRes", 8K120) and **ProRes RAW**. There is no APV.
  - The IPU stage 7 entry says "Rec. 2020 color space preparation" with no log curve.
- No S-Log, S-Gamut or S-Cinetone appears on any Intel page. This is not a re-proposal.

## A/S numbers still open
| # | Number | Label after r113 | Status |
|---|---|---|---|
| 3 | APV hardware is cheap next to AV2 (intra-only) | A | Kept; supported below |
| 6 | **Sony phones ship S-Log3** | A, not confirmed | **Weakest: checked this round** |

## Check 1: does Sony's own phone ship S-Log3? No (now confirmed)
- The Sony **Xperia 1 VII help guide** (2025 flagship, full-text PDF searched) lists the preset looks "Creative look : IN (Instant) / Creative look : SH (Soft Highkey) / **S-Cinetone for mobile**".
- It has **no S-Log, S-Log3, S-Gamut or LUT entry** anywhere in the guide.
- **#6 is resolved as G (absent).** Sony's phones ship S-Cinetone only, and S-Log3 stays on α and Cinema Line cameras.
- **What this means for CAM3:** a NewGen device recording **S-Log3/S-Gamut3.Cine** would put Sony's pro log curve on a phone or laptop where Sony itself does not. That is a stronger Sony-lineage story (α/Cinema Line → Eventide IPU) than r113 assumed. It still rests on the V1 BionzXR/α tethering pages, not on Xperia.
- r113's preset pair (S-Log3 + S-Cinetone) stays. S-Cinetone matches Xperia, and S-Log3 is the NewGen step. Both are LUTs in IPU stage 7, with no silicon change.
- Trade-off up front: S-Log3 needs 10-bit and a high bitrate to avoid banding. That ties CAM3 to CAM4 (APV 422) or ProRes on phones, not to H.265 8-bit.

## Check 2: APV status in 2026 (fresh)
- Samsung's newsroom (9 Mar 2026) says APV is **co-developed with Qualcomm** and runs on the Snapdragon 8 Elite Gen 5 for Galaxy. The Galaxy S26 Ultra is the first Galaxy to support it, with:
  - up to **8K30**;
  - **APV HDR or APV Log**;
  - **APV 422 HQ / LQ**;
  - "10 % less storage than other comparable formats";
  - direct recording to external USB storage.
- This confirms the r113 reframe: APV is the Android-ecosystem pro codec and pairs naturally with a log profile, so CAM3 and CAM4 belong together.
- #3 (cheap hardware) is supported in kind: a phone SoC ships it at 8K30. There is still no public gate count, so it stays A.

## Verdict
- Confidence stays 0.9, value 1.80, rank 19.
- #6 is resolved, and the Sony-lineage pitch for CAM3 is stronger: S-Log3 where Sony's own phone has none.
- APV status is updated (S26 Ultra, 8K30, APV Log).
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- Sony Xperia 1 VII help guide (PDF): https://helpguide.sony.net/mobile/xperia-1m7/v1/en/print.pdf (downloaded, pdftotext; "S-Cinetone for mobile" preset; no S-Log/LUT hits).
- Samsung Newsroom UK, APV on Galaxy S26 Ultra (9 Mar 2026): https://news.samsung.com/uk/for-creators-by-creators-samsungs-pro-grade-apv-codec-supported-on-galaxy-s26-ultra (fetched).
- Wikipedia APV, V1 BionzXR/IPU pages (via r113).
