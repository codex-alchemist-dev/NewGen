# V1 Eventide: consolidated designer questions (hub + tiles)

Overnight research (not V2). This merges the "open questions" sections of all 19 dossiers plus the later passes, de-duplicated and grouped by theme. Each question carries a status:

- **[V1 data answers]**: `skus.json` / `tile-sizes.js` already settle it, though the pages don't say so.
- **[V2 has a ruling]**: the V2 work recorded a Francis decision or coordinator ruling (project memory, `docs/v2/intel/eventide/FRANCIS-DECISIONS.md` on v2-docs). It's listed so it is **not re-asked**. Check the current V2 doc before using.
- **[Open]**: nothing settles it yet. It is Francis's call.

No answers are proposed here.

## A. Source of truth and naming
1. Which source wins when hub, tile pages, `tile-catalog.js` and `skus.json` disagree? **[Open]** (catalog is the main outlier: CROSS-CHECKS §6/§9).
2. One expansion each for DP / SPE / LPE / PSM / bLLC. **[Open]** (GLOSSARY §2)
3. One OS name (Alloy OS / Eventide OS / NewGen OS) and one audio API name (Sonica / Intel × B&O Sound API). **[Open]**
4. ZAM = Z-Angle or Zettascale? **[Open]**. Note that the real Intel + SAIMEMORY program is "Z-Angle Memory".
5. "FOveros 2.0" spelling: **[Canon]** FOveros 2.0 (Francis). Open only: does the name cover hybrid bonds too, or only photonic links? (dossier 17)
6. Year 2028 vs 2026 (GNA timeline, audio footers). **[Open]**
7. Families: "four tiers" vs six; "12 domains" vs 19 tile types; missing suffix T. **[Open]**

## B. Cores, caches, Thread Director
8. X9 cores: 372 or 376? **[V1 data answers]**: 376 (skus.json + tile-sizes).
9. CPU L3 12 or 24 MB per Compute Tile? **[V2 has a ruling]**: 24 MB (floorplan memory, "Francis rules applied").
10. SPE L0: 24 KB per core (Venusmont page) or per cluster (skus.json totals)? **[Open]**
11. Thread Director: tile or fabric? Node? Always-on power? **[V2 has a ruling]**: scalable "director cores" (Atom 1, X9 ~8, one root), TD on 06E per node rule. The always-on power budget is still **[Open]** (POWER-BUDGET).
12. Who owns power sequencing: TD or PSM's PUNIT? **[Open]**
13. Core i500 has no LPNPU or LP Island: what runs the TD co-pilot and AFFINITY there? **[Open]**
14. Top Core i500 has 8 DP cores but a Compute Tile holds 6. Different die? **[Open]** (DERIVED-NUMBERS §3)

## C. Kache Kore and memory
15. Kache physical form. **[V2 has a ruling]**: SRAM hot tier + IGZO 2T0C gain-cell tiers, central, never under GPUs (FRANCIS-DECISIONS).
16. Kache by family. **[V1 data answers]**: Core 500 0.5–3 GB, i500 1–4, Ultra 2–4, Xeon 3–4, Atoms none. Hub doesn't say.
17. Kache latency 8 vs 9 ns; Kache bandwidth (V1 has none). **[Open]** Real anchors: V-Cache 2.5 TB/s per CCD, MI300 Infinity Cache 17 TB/s. The V1-implied range is about 17–60 TB/s, and V1's fabric has ~355 Tbps unassigned ([KACHE-BANDWIDTH](KACHE-BANDWIDTH.md), [FABRIC-LOAD](FABRIC-LOAD.md)).
18. ZAM ceiling. **[V2 has a ruling]**: 2 TB on X9 (256 GB/stack ×8). The max-unified figure (2 / 3 / 4 TB across V1 pages) is still **[Open]**.
19. Memory controller: own tile? **[V2 has a ruling]**: one MC tile with 2 ZAM controllers + 1 DDR controller, on 14A-E.
20. ZAM near-memory compute (hub only)? **[Open]**
21. GPU memory bandwidth 5–6 TB/s vs "5× 5090" tiles. **[V2 has a ruling]** on inputs: ~42 TB/s peak ZAM.

## D. AI engines
22. Precision of each headline TOPS (HNPU INT2, LPNPU ?, E1080 = FP4-sparse by derivation, Druid INT4). **[Open]** (COMPETITOR-CLAIMS takeaway 1)
23. HNPU: own tile or part of Compute Tile; "low config" on Core 500 in TOPS. **[Open]**
24. XeSS 5.0 on HNPU, XMX5 or both. **[Open]** Real precedent (Auto SR on NPU) and options: [XESS-PLACEMENT](XESS-PLACEMENT.md).
25. Count the PSM "TDT NPU"? **[Open]**
26. XMX TOPS that don't scale with clock (GPU tiers). **[Open]**

## E. Ownership overlaps
27. Wake-on-voice: GNA (45 mW), LPNPU, or LPE (~0.5 W)? Two-stage GNA → LPNPU? **[Open]** Real two-stage precedent and options: [WAKE-ON-VOICE](WAKE-ON-VOICE.md).
28. SONAR: Killer RF + LPNPU compute; band Wi-Fi 7 (not 6/6E)? **[Open]** Real precedent and options: [SONAR-REFERENCE](SONAR-REFERENCE.md).
29. Camera RAW ingest: IPU or BionzXR? IPU on phones? **[Open]** Real practice and options: [CAMERA-INGEST](CAMERA-INGEST.md).
30. VRV blocks: BionzXR, every E1080, or both? **[Open]**
31. GNA: separate tile or block on Klangkerne? **[Open]**
32. Druid in Supersaver: power-cut (TD) or "no shutdown, 3 W floor" (hub)? **[Open]**

## F. Media, display, I/O, wireless, audio
33. MFX: AV1 encode? 8K60 or 8K120? VVC/VP8 on tile page? **[Open]** Real-roadmap check and options: [CODEC-STANDARDS](CODEC-STANDARDS.md).
34. BionzXR AV1 8K240: encode or decode? Sony heritage years (V1 off by 1–3 years). **[Open]** Real-roadmap check and options: [CODEC-STANDARDS](CODEC-STANDARDS.md).
35. Display: 96-bit = RGBMCY × 16 bpc? Standard 16K or 16384×9600? iDP physical layer and name? DSC stated? **[Open]** Real-standards check: [DISPLAY-STANDARDS](DISPLAY-STANDARDS.md).
36. I/O: TB6 or TB5, PCIe 6 or 7, USB4 naming, "Need" name, Ethernet speed. **[Open]** Real-roadmap check and options: [IO-STANDARDS](IO-STANDARDS.md).
37. Killer: Wi-Fi 8 / BT 6.2+ / 5G-Advanced for 2028? MIMO maths; 320 MHz only in 6 GHz. **[Open]** Real-roadmap check and options: [KILLER-STANDARDS](KILLER-STANDARDS.md).
38. Audio: SoRT on GPU BVH or own BLAS; analog output in-package; SoRT clusters per family; 7.2 mm² × 4 vs 18 mm² base. **[Open]** Real precedent and options: [SORT-REFERENCE](SORT-REFERENCE.md).
39. PSM: TPM "2.1" (not a real version), FIPS L2 "for classified" (real FIPS covers unclassified only). **[V2 has a ruling]** on composition: Pluton 2.1 + EGP dual root. Certification wording is still **[Open]**. Real-standards check and options: [PSM-CERTS](PSM-CERTS.md).

## G. Power and AFFINITY
40. Profiles: five or six (Performance+ kept, per Francis); EFFICIENCY or CASUAL; Performance 95 or 175 W. **[Open]** except Performance+ **[kept]**.
41. Dock. **[V2 has a ruling]**: VC-fin pumpless dock (canon 2 kW case); thermal-gate pad on top-end + V8-capable units.
42. 0.8 W Supersaver closure (POWER-BUDGET conditions). **[Open]**
46. Per-family power split. V1 names the arbiter: the hub's TD card says it handles "thermal budget allocation — all in hardware". But V1 gives no numbers for how each budget is split. At X9 176 W full load, V1's own blocks leave 0.08–0.14 W per core ([POWER-ROLLUPS](POWER-ROLLUPS.md)). **[Open]**
47. Is Core 500's ZAM bandwidth a peak/burst figure? At full rate it is 32–37 W against a 5–15 W Performance TDP, and the same applies to the low-TDP Core Ultra parts ([MEMORY-POWER](MEMORY-POWER.md)). **[Open]**
48. Atom memory: LPDDR6X bandwidth and power are not stated. At about 5–6 pJ/bit, 50 GB/s ≈ 2–2.4 W against a 2–3 W envelope ([MEMORY-POWER](MEMORY-POWER.md)). **[Open]**
49. Does Atom get rescaled tile figures? The tile pages' TD 2–3 W, Druid 3 W floor and IPU 8.5 W each meet or exceed Atom's 2–3 W envelope ([ATOM-POWER](ATOM-POWER.md)). Also: is UHE "1.2W – 8W" per core or per island ([LP-ISLAND-POWER](LP-ISLAND-POWER.md))? **[Open]**

## H. Physical
43. Every stated die area disagrees with its render box (2DKR ~4 vs 72 mm²). **[V2 has a ruling]** for X9 via the floorplan's sized parts. V1 files are unchanged.
44. LP Island bonded to Compute (Druid page) or photonic peer (hub). **[Open]**
45. LP Island sizes per family ("Full" = 4+4 on Ultra, 16+16 on Xeon). **[V1 data answers]** the counts; naming is **[Open]**.
50. Atom and Atom Ultra tile areas. At X9-size boxes the tile set is 3–5× a flagship phone SoC (~110–130 mm²). V1 says "rescaled for a phone chassis" but draws no smaller tiles ([PACKAGE-BY-FAMILY](PACKAGE-BY-FAMILY.md)). **[Open]**
51. HNPU area. The V2 floorplan's anchor (22 mm² N3B + 32 MB, ≈6 mm² on 04A) is ~9× below V1's 54.4 mm² box and small for V1's TOPS. This is a floorplan input question, not a V1 fix ([AREA-CROSSCHECK](AREA-CROSSCHECK.md)). **[Open]**

52. Display link labels. Is "≈4.7 Tbps" (a 3-primary TV-16K figure) meant to stay? And can the DP 2.1b row (16K 480 Hz 32-bit over 2 × 80 Gbps, which needs ~15:1) be lowered or credited to VRV? ([DISPLAY-LINK](DISPLAY-LINK.md)) **[Open]**

**Totals: 52 questions, 57 tags.** Five questions carry two tags (#11, #18 and #39 are V2 ruling + Open; #40 is kept + Open; #45 is V1 data + Open).
- **38 are open only.**
- 5 are partly open and partly settled (the five two-tag questions above).
- 6 have a V2 ruling only (#9, 15, 19, 21, 41, 43).
- 2 are answered by V1 data only (#8, #16).
- 1 is canon (#5 spelling).
- Check: 38 + 5 + 6 + 2 + 1 = 52. By tag: Open 43, V2 ruling 9, V1 data 3, canon/kept 2 = 57.
- #46–51 were added in Round 35 and #52 in Round 38, from the reference rounds 24–34.
