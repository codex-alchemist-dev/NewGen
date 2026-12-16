# Round 49: per-family fit, refreshed for the live items

Research only, not V2. Everything is **proposed**; Francis decides. Script: `family_fit.py` / `.out`. This replaces round 1's `09-PER-FAMILY-FIT.md` matrix for current use; that file stays as the record.
Family facts are V1 SKU-page facts (header table of `09-PER-FAMILY-FIT.md`):
- **Atom and Atom Ultra** have no ZAM, no Kache and no compute tiles.
- **Core 500** has ZAM and Kache, but 0 compute tiles.
- **Core i500** has DDR6/LPDDR6X and Kache, but **no HNPU and no LPNPU** (GNA only), and is Druid only.
- **Core Ultra** has ZAM, Kache, HNPU and LPNPU.
- **Xeon X7/X9** is the only family with QAT/DSA/IAA/DLB/UPI.

● fit, ◐ partial, – no. The 6 merged rows are left out; they point to tile-tech T4, I2, W1, DS1/DS2, Z3 and IO3.

| ID | Atom | Atom Ultra | Core 500 | Core i500 | Core Ultra | Xeon | Why |
|---|---|---|---|---|---|---|---|
| TH2 | ● | ● | ● | ● | ● | ● | DTS + HWTD on every family; dock use on X9/HB SKUs |
| B1 | ● | ● | ● | ● | ● | ● | tags ride ECC on LPDDR6X/DDR6 too; chipkill trade (Q17) only where ZAM |
| MF4 | ● | ● | ● | ● | ● | ● | PSM on every family; needs Q22 NVM |
| AUD1 | ● | ● | ● | ● | ● | ● | Klangkerne + GNA on every family |
| ST4+ST5(+B3) | ● | ● | ● | ● | ● | ● | PSM keys + I/O storage path everywhere (UFS on Atom) |
| XB6 | ● | ● | ● | ● | ● | ● | Killer S1 + Klangkerne everywhere |
| A3+MF1 | ● | ● | ◐ | ● | ● | ● | Core i500 has no HNPU/LPNPU, so NPU known-answer tests drop to GNA only |
| PW5+PH5 | ● | ● | ● | ● | ● | ◐ | batteries everywhere; Xeon brownout matters only undocked |
| G1 | ● | ● | ◐ | ◐ | ◐ | ◐ | phones first; laptops optional (V1 Killer S1 has no GNSS) |
| DBG1 | ● | ● | ● | ● | ● | ● | FOveros 2.0 timestamp on every package |
| A2 | ● | ● | ● | ● | ● | ● | LP Island on every SKU (V1) |
| A9 | ● | ● | ● | ● | ● | ● | IPU on every family |
| TH4 | – | – | ◐ | ● | ● | ● | needs a fan: none in phones; Core 500 tablets mostly fanless |
| P1 | – | – | ● | – | ● | ● | integrity for ZAM; Atom/i500 use conventional DRAM with TME-MK (P1's MAC table still possible, lower value) |
| AUD2(+XB5) | ● | ● | ● | ◐ | ◐ | ◐ | phones/tablets have the small speakers; laptops partial |
| D1 | ● | ● | ● | ● | ● | ● | 2DKR + display engine everywhere |
| CAM3-4 | ● | ● | ● | ◐ | ● | ● | i500 is a value laptop (webcam-class); others carry the IPU creator path |
| PH1-Z | – | – | ● | ◐ | ● | ● | 06E-M ZAM retention: ZAM families; i500 gets TCSR on DDR6 only |
| PH2 | ● | ● | ◐ | ◐ | ◐ | ◐ | UFS 5.0 inline hashing is Atom's storage; laptops use NVMe (same idea, less gain) |
| P2 | ● | ● | ● | – | ● | ● | needs the LPNPU; Core i500 has it disabled |
| ST3 | – | – | – | – | ◐ | ● | only TB-class memory SKUs (X9 2 TB); Core Ultra top ZAM SKUs partial |
| R1 | ● | ● | ● | ◐ | ◐ | ◐ | radio tail energy matters most on phones/tablets |
| B5 | ● | ● | ● | ◐ | ◐ | ◐ | iSIM where 5G is a selling point; V1 lists 5G on every family |
| PH3+TH3 | ● | ● | ● | ◐ | ◐ | ◐ | skin limits bind phones/tablets; laptops partial |
| ST1b | – | – | – | ● | – | – | only the 97 Druid-only SKUs (i500 is Druid only) |
| D4 | ● | ● | ● | ● | ● | ◐ | NPU saliency: i500 has no NPU (GNA-only fallback, partial at best); Xeon partial (creator modes off) |
| C1(+H4) | – | – | ● | ● | ● | ● | needs Kache tiers; Atom/Atom Ultra have no Kache |
| XB4 | – | – | – | – | ◐ | ● | Hexa RAW needs CAM1 or a TB6-class link; creator laptops |
| PW3+PW4 | ● | ● | ● | ◐ | ◐ | ◐ | charge-aware AFFINITY: phones first |
| PW1 | – | – | – | ● | ● | ● | dual-EPR input for 100 W+ laptops |
| B6=AUD3 | ● | ● | ● | ◐ | ◐ | ◐ | haptics: phones/tablets |
| P3 | ● | ◐ | ● | – | ● | ● | HNPU partitions: needs an HNPU (Atom: LPNPU only, partial; i500 none) |
| H1 | – | – | ● | – | ● | ● | ZAM row-grain: ZAM families only |
| R1-R7 | ◐ | ◐ | ◐ | ◐ | ◐ | ● | full bundle on Xeon; poison + scrub everywhere |
| B4=U1+T1+F1 | ● | ● | ● | ◐ | ◐ | ◐ | UWB/Thread/NFC: phones/tablets first |
| PH1 | ● | ● | – | – | – | – | phone-tier standby budget: Atom/Atom Ultra |
| R2 | ● | ● | ● | ● | ● | ● | Killer S1 Full MLO on every family |
| DSP3 | ● | ● | ● | ● | ● | ● | display engine everywhere |
| CAM1 | ● | ● | ● | ◐ | ◐ | ◐ | in-chassis camera ports: phones/tablets; laptops partial |
| A5 | ◐ | ◐ | ◐ | ◐ | ◐ | ● | DLB is Xeon on V1; other families via tile-tech C1 task rings (Q2) |
| A7 | ◐ | ◐ | ◐ | ◐ | ● | ● | XR pose: Core Ultra/Xeon drive headsets; phones partial (A2 IMU yes, full VIO no) |
| CAM5 | ● | ● | ● | ◐ | ● | ● | video denoise: i500 has no LPNPU and no HNPU, so IPU neural fabric only |
| C7 | ● | ● | ● | ● | ● | ● | flop retention on 04A/14A-E tiles everywhere; needs Q22 NVM |
| XB2 | – | – | – | – | ◐ | ● | XCD-LED display-stream encode: creator/workstation |
| H2 | ● | ● | – | ● | – | – | LPDDR6-PIM: only families without ZAM (Atom, Atom Ultra, i500) |
| A4+PW2 | – | – | – | ◐ | ◐ | ● | 48 V into the package: 2 kW dock SKUs; HB laptops partial |
| ST2 | – | – | – | – | ◐ | ● | near-storage filter: workstation first |
| DSP1 | ● | ● | – | – | – | – | one-lane iDP Lite: phone panels |
| P4 | – | – | – | – | ◐ | ● | UCIe partner port: Xeon first (Q4) |
| D2 | ● | ● | ● | ● | ● | ● | 2DKR layers everywhere |
| A1 | – | – | – | – | – | ● | Xeon accelerators home tile (Q3) |
| C3 | – | – | – | – | – | ● | photonic external I/O: Xeon only (Q3) |
| A8 | – | – | – | – | – | ● | 100-400 GbE RDMA: Xeon; others keep V1 2.5GbE |

Full-fit counts (of 53 live items): Atom 34, Atom Ultra 33, Core 500 32, Core i500 22, Core Ultra 28, Xeon 37
Merged (see tile-tech): TH1 -> T4, C10 -> I2, C9 -> W1, XB1 -> DS1/DS2, C5 -> Z3, C4 -> IO3

## What changed since round 1
- **Core i500 loses the NPU-dependent items.** P2 (secure biometrics on the LPNPU) is out. A3+MF1's NPU known-answer tests, D4's saliency map and CAM5 drop to the GNA or IPU paths, so each is partial at best. P3 doesn't apply. Round 1 predates the reading that i500 has both NPUs disabled.
- **The no-ZAM families get their own memory items.** H2 (LPDDR6-PIM) fits only Atom, Atom Ultra and i500, which is where tile-tech Z3 can't reach. H1, PH1-Z and the chipkill side of Q17 fit only the ZAM families.
- **Phones carry the most full fits** (34 of 53 on Atom). Xeon carries 37, because the Xeon-only items (A1, C3, A8, ST3, XB2, A4) land there.
- **Every-family items** (fit everywhere, so worth building once): TH2, B1, MF4, AUD1, ST4+ST5, XB6, DBG1, A2, A9, D1, R2, DSP3, C7, D2. Most of the round 42 morning set is on this list.

## Count fix
The ranking has **53 live items** after the merges (59 rows minus 6 merged rows). The brief said "~44 live", which was wrong. It now says 53. Reconciling with round 41's "10 merges": 10 merges into tile-tech, r31-r41: 7 whole items (C2 → P1 is outside the 59 rows; C10, C5, TH1, XB1, C9 and C4 are the 6 M rows) and 3 partial merges whose remainders stay live (C6's NTN half → W2, leaving G1; CAM2 genlock → B3, leaving CAM3-4; ST1's P2P path → IO4, leaving ST1b). 59 rows − 6 M rows = 53 live.


**Update (round 72):** "tags ride ECC on LPDDR6X" is not verified. LPDDR6 carries 32 overhead bits per 256 data bits, but the host-usable split is not public. The fallback is a 3.1 % carve-out. See `round72/`.

**Update (rounds 69-73):**
- TH2's dock ramp gate applies only to SKUs with the thermal-gate pad (X9, and X7-579HKX with per-SKU abort lines). U9-594H has no pad.
- DBG1 on Atom uses a 256 MB LPDDR6X carve-out, allocated only while armed.
- B1 on Atom: LPDDR6 metadata, or a carve-out with a 16 KB tag cache.

The family dots are unchanged.
