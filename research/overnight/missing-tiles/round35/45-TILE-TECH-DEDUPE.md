# Round 35: full dedupe against the tile-tech research

Research only, not V2. Everything is **proposed**; Francis decides.
- **Checked:** every live item in `ranking/rank_all.py` (~57) against every tile-tech proposal: the INDEX table plus about 84 dossier inventions.
- **Labels:**
  - **same**: one proposal; merge, and keep my numbers as support.
  - **competing**: same goal by a different route; Francis picks.
  - **complements**: different jobs that should be read together.
  - **distinct**: no overlap.

## Earlier merges (rounds 31-34), restated
| Mine | Tile-tech | Label |
|---|---|---|
| C2 PQC engine in PSM | P1 Quantum-safe EGP | same (merged r31) |
| C6 NTN half (N1) | W2 Sky Link | same (merged r31); G1 GNSS stays as W2's prerequisite |
| C10 event-sensor port | I2 Event lane | same (merged r34) |
| CAM2 genlock | B3 Multi-camera sync engine | same (merged r34) |

## New this round
| Mine | Tile-tech | Label | Note |
|---|---|---|---|
| **C5** GEMV/decode in the kept ZAM base-die logic | **Z3** ZAM Decode Engines ("GEMV + attention engines in each module's logic base ... adds to the already-kept blend/BVH/ray-cull base-die logic"); also R3-3, N3 | **same** | Merge into Z3. My power-matched ~3.2× 70B decode (r18) and the X7 day result (C1+C5 −27.7 %, r22) are supporting numbers. |
| **TH1** virtual hotspot sensors | **T4** Thermal Twin (RC model on a director core, forecasts hotspots 1-10 ms ahead) | **same** | Merge into T4. My additions: per-tier sensors when stacked, and the 3-6 K guard band ≈ 8-16 W per CPU block (r32). |
| **ST1** storage-DMA front-end (P2P path part) | **IO4** Storage-to-ZAM direct path (NVMe DMA into ZAM/Kache with the kept decompression engines inline) | **same** for the P2P path | ST1 narrows to **ST1b**, the decoder IP for the 97 Druid-only SKUs (~0.1 vs ~1.1 W), which IO4 does not cover. |
| **XB1** Puretone + Skip-Scan feeder | **DS1** Puretone Mapper + **DS2** Foveated transport | **same** | Merge. CRT-VR's "scan silicon" is DS1 + DS2. |
| **C9=W1** Wi-Fi 8 UHR | **W1** Wi-Fi 8-ready S1 | **same** | Merge. Coincidentally the same ID. |
| **A4+PW2** on-package 48 V power delivery + DrGaN | **R4-5** Bus-to-Die IVR from a 12-20 V bus, ≥88 % (tile-tech's #4 on the 2 kW route) | **one chain, or pick one** | See the addendum below. A4 is the input stage and R4-5 the last stage, so they can stack. |
| **XB2** display-stream AV2 encoder for XCD-LED | **R2-DISP-1** VDC-6P six-primary stream codec (~6:1, pure-tone escape) | **competing** | Same job (compress the XCD-LED stream). VDC-6P is Puretone-native; AV2 reuses the V1 encoder. **Francis picks**, together with brief question 11. |
| A5 DLB inside the HWTD | C1 Hardware Task Rings | complements (close) | DLB-class queue semantics on top of per-cluster task rings. |
| CAM5 night-video denoise | I4 Neural ISP stages (stills only; "video keeps the classic pipe") | complements | CAM5 is the video case I4 leaves out. |
| A2 sensor front-end | N7 Analog Feature Front-End (audio) | complements | Digital sensor batching vs analog audio features. |
| C4 CXL 3.2/4.0 | IO3 CXL memory in the dock | complements | Protocol vs product use. |
| B4 UWB + Thread + NFC | W3 Trusted proximity (UWB ranging signed into PSM) | complements | B4 supplies the radio, W3 the use. |
| CAM1 in-chassis camera ports | I1 Native PCIe tether (external α1) | complements | Internal vs external sensors. |
| C7 MRAM retention | L1 Island-local always-on SRAM; Kache K4 Still Kache | complements | Different retention media. |
| D1 refresh governor | A1 Jank Ledger; E3 Frame-deadline DVFS | complements | Done in r34. |
| (r24 D3, not ranked) | 2DKR K4 Damage-only composition | same | D3 was already "mostly covered"; now credited to K4. |
| A9, XB6, PH1-Z | I3, R5-3, R4-4 | complements / complements / same | Done in r31-34. |
| All others (B1, C1, H1, H2, A3+MF1, MF2+MF3, MF4, TH2, TH4, PW*, PH*, ST2-5, R1-R7, DBG1, P1-P4, A1, A7, A8, C3, P4, AUD1-2, B5, B6, CAM1, CAM3-4, DSP1, DSP3, R1, R2, D2, D4, XB4) | — | distinct | B1 vs Kache K1 "Sector Tags" is a name clash only: cache tags, not memory tagging. |

## Effect
- **Merged this round (5):** C5 → Z3, TH1 → T4, ST1's P2P path → IO4, XB1 → DS1/DS2, C9 → W1. Total merged overnight: **9**.
- **For Francis:** package power is "one chain or pick one" (A4 + R4-5, see addendum). XB2 vs VDC-6P on the XCD-LED stream is a straight choice.
- **Still mine and distinct:** about 45 items, led by B1, TH2, A3+MF1, G1 and MF4.

## Addendum: package power as one chain (coordinator note)
A4 and R4-5 are stages of one chain, not necessarily rivals. The chain is 48 V into the package (A4), a GaN 48 → 12 V stage, then tile-tech's on-package IVR (R4-5). Tile-tech's C21c already ran my DrGaN ~92 % stage as an upside case.

Model: `power_chain.py` / `.out`. Heat uses tile-tech's C21-C21c HotSpot fit on locked B6c at 2 kW: base 94.7 °C plus ~0.034 K per W of regulator loss on the package.

| Option | End-to-end eff. | On-package loss | Peak (fit) | Current into package |
|---|---|---|---|---|
| A4 alone: 48 V, single-stage DrGaN on package | 92.0 % | 174 W | 100.6 °C (C21c sim: 100.3) | ~45 A (~90 balls) |
| R4-5 alone: 12-20 V bus, 97 % IVR; 48 → 16 V in dock/board at ~97 % (A) | 94.1 % | 62 W | 96.8 °C | ~129 A (~260 balls) |
| **Chain: 48 V in, GaN 48 → 12 V at the package edge (~97.5 %, A), then R4-5** | **94.6 %** | 115 W | 98.6 °C | **~44 A (~90 balls)** |
| Chain with the first stage on the board | 94.6 % | 62 W | 96.8 °C | ~172 A (~340 balls) |

**Reading:**
- The chain has the best end-to-end efficiency and keeps A4's low input current.
- It pays ~1.8 K of peak for putting the first stage on the package.
- R4-5 alone is the coolest at the package, but it needs ~3× the supply balls and a 48 V converter elsewhere.
- So it is one chain if Francis values the input current and ball count, and R4-5 alone if he values the last few kelvin.
- PW2 (DrGaN) is the first stage in either case.
