"""Consolidated ranking of every live proposal (all proposed; my judgment = A).
value = impact(0-5) * reach(families of 6)/6 * confidence(0.3-1) / cost(0.5 firmware .. 5 big new tile)
Merged duplicates are listed under one row."""
rows=[
("A4+PW2","On-package 48 V power delivery (input stage of a chain with tile-tech R4-5 IVR) with Intel DrGaN stages","r1,r11",5.0,2.5,4.0,0.8),  # r142: Intel 300 mm GaN chiplet w/ integrated Si logic, 78 V blocking (IEDM Dec 2025) + Vicor 48 V FPA (Jul 2026) ground the stage
("B1","Memory tagging in ECC bits, checked at the MC for every engine (ChkTag-compatible)","r1,r31,r62-77,r92,r94",5.0,6,1.0,0.9),  # r78: 0.9->0.85 (LPDDR6/DDR6 metadata, Xeon TDX fit); r93: ->0.875 (LPDDR6 16 metadata bits public); r95: ->0.9 (TDX owner-bit route grounded: Intel doc 869103 + US 12,066,888); only DDR6 open, i500-only
("C1(+H4)","KV eviction + bandwidth-balanced KV placement in Kache gain-cell tiers on top of the kept XMX5 paged FP4 KV engine (2.05x vs kept, r18)","r1,r3,r18",3.4,4.5,1.5,0.7),
("H1","ZAM row-grain activation","r3",4.0,3,1.5,0.8),
# ("C2","PQC engine in the PSM","r1",4.4,6,1.0,0.9),  # merged r31 into tile-tech P1 Quantum-safe EGP
("A3+MF1","Silicon lifecycle agents + HWTD-scheduled in-field scan / NPU known-answer tests","r1,r13",3.9,6,1.5,0.9),
("MF2+MF3","Photonic stack test access (IEEE 1838 analogue) + KGD stage","r13",4.5,6,2.0,0.8),
("G1","Dual-frequency GNSS (batched via A2; prerequisite for tile-tech W2 NTN)","r1,r9,r31",3.0,5,1.0,0.9),  # r31: N1 half merged into tile-tech W2
("B4=U1+T1+F1","UWB 802.15.4ab (extends SONAR) + Thread + NFC","r1,r9",2.5,5,2.0,0.9),
("CAM1","In-chassis multi-sensor camera ports","r8",3.5,3,2.0,0.9),
("A2","Sensor I/O + batching front-end feeding GNA (incl. skin, hinge, free-fall inputs)","r1,r7,r12",3.0,5,1.0,0.9),
("PH1","Phone-tier budget inside V1 Connected Standby","r7",3.5,2,1.0,0.7),  # r241: 0.8->0.7 (Jorke/Schippers/Wietfeld, IEEE CCNC 2025, TU Dortmund: measured 5G modules in DRX 34.8 mW NR (Quectel RM520N) and 21.9 mW RedCap (RG255C) vs PH1 assumed modem DRX 6 mW; modules != phone-integrated modems, but the cellular-attached ~10 mW target is now in doubt; Wi-Fi-only/LP tier unaffected)
("PW5+PH5","Impedance fuel gauge + brownout current limit","r7,r11",3.0,5,1.0,0.9),
("TH2","Online thermal-path resistance + HWTD thermal ping (TIM/VC/dock, undocked too); dock ramp gate, 5 sensor pairs","r12,r31,r61-70",3.5,6,0.7,0.85),  # r78: impact 3.0->3.5 (parents MF4 + A4 ramp gate, catches a 108.9 C half-pad fault); cost 0.5->0.7 (10 RTDs + dock-link field)
("ST1b","(P2P path = tile-tech IO4) decoder IP for 97 Druid-only SKUs","r10",3.0,5,1.5,0.8),
("ST4+ST5(+B3)","Inline storage crypto keyed from PSM + one-command crypto-erase","r1,r10",3.0,6,1.0,0.9),
("R1-R7","RAS bundle (poison, patrol scrub, chipkill ZAM, lockstep HWTD root, FOveros retry/sparing, Kache ECC)","r6",2.0,3,1.5,0.9),  # r264: impact 3.5->2.0 (kept by Francis Dec 16: ECC + scrub on IGZO/ZAM/SRAM with upset counters to HWTD covers patrol scrub + Kache ECC; HWTD spare director cores + DICE latches cover the lockstep root role (R5 withdrawal = Francis question); approved FOveros lane spare map covers sparing. Remaining new: poison containment + chipkill-class ZAM ECC)
("DBG1","Cross-tile trace hub with global FOveros timestamp; Jank Ledger trigger, selective capture","r13,r69,r105",3.0,6,1.0,0.9),  # r78: impact 2.5->3.0 (Jank Ledger trigger gives ~7 frames of pre-trigger trace); r105: needs a rate-sized 64-192 MB ring or ZAM spill at real PT rates, impact kept
("P1","PSM memory integrity + anti-replay","r5",2.5,6,1.0,0.85),  # r110: 0.8->0.85 (Apple SEP Memory Protection Engine = same design, replay from A11)
("TH4","Ambient-masked fan control via GNA","r12",2.5,3,0.5,0.85),  # r109: 0.8->0.85 (prior art: HP US11720154B2 et al.; tonal margin cuts 40 dBA gain to +16-29 %)
("PW1","Dual-EPR input aggregation","r11",2.5,3,1.0,0.8),  # r126: no shipping laptop aggregates two USB-C inputs (Framework 16 community: one charger at a time)
("PW3+PW4","Charge-aware AFFINITY + bypass charging","r11",2.5,3,1.0,0.9),
("PH3+TH3","Skin-temperature limits and predictive skin throttle","r7,r12",2.5,4,1.0,0.8),
("AUD1","Named capture path (beamform -> GNA -> ambisonic) + multichannel AEC via a Klangkerne reference tap (r57)","r8",2.0,6,0.5,0.9),
("MF4","Signed RMA black box in MRAM over CSME out-of-band","r13",2.0,6,0.5,0.9),
("TH1=tile-tech T4","Virtual hotspot sensors (+ per-tier sensors if stacked)","r12",2.0,6,0.5,0.7),
("PH2","Instant verified cold/update boot via UFS 5.0 inline hashing","r7,r10",2.0,6,1.0,0.8),
("C4=tile-tech IO3","CXL 3.2 / 4.0 dock memory (two-machine pooling remains, r41)","r1,r5",2.5,2,1.5,0.9),
("A7","Vision & XR pose unit (kHz IMU/VIO); warp itself already kept","r1",3.0,4,2.0,0.7),
("ST3","Guaranteed-hibernate battery reserve for TB-memory SKUs (r18 re-scope; image capped to SSD fast-write window, 0.1-1.3 Wh; full 2 TB ~10.8 Wh, r117)","r10,r18",2.5,3,0.5,0.7),  # r173: impact 2.0->2.5 (r166 SR floor: 2 TB sleep at 10x refresh is 0.19-0.94 W, not 0.13 W, so 1 Wh lasts ~1-5 h and overnight hibernate is routine on TB SKUs)
# dropped r296 (kept: approved 14A-E tech-roster S1 = Wi-Fi 8 on the Killer S1): ("C9=W1 (=tile-tech W1)","Wi-Fi 8 UHR (shipping silicon: Qualcomm FastConnect 8800, Broadcom; r18)","r1,r9,r18",2.1,6,1.5,0.9),
("A9","Camera privacy engine","r1",1.2,6,0.5,0.9),
("C5=tile-tech Z3","GEMV/decode op in the kept ZAM base-die logic, power-matched (~3.2x 70B decode, r18)","r1,r18",3.5,3,1.5,0.6),
("C7","MRAM state retention for non-06E tiles","r1",2.7,5,2.5,0.6),
("P3","HNPU partitions as HWTD-schedulable cores","r5",2.0,4,1.0,0.8),
("CAM5","Per-pixel night-video denoise (extends V1 IPU Per-Scene Denoising; LPNPU 11-28 %, r41)","r8",2.5,3,1.5,0.75),  # r193: 0.7->0.75 (CVPR 2026 raw-to-raw UHD <1 lx denoise at 30 fps, <33 ms, <250 mA on mobile grounds the 4K30 case)
("A5","DLB inside the HWTD for every family","r1",1.5,3.5,1.0,0.8),
("CAM3-4","S-Log3 preset, APV codec (genlock merged into tile-tech B3)","r8",1.5,4,0.5,0.9),
("AUD2(+XB5)","Speaker-protection DSP (wH105 page credits Klangkerne with it)","r8,r14",1.5,4,0.5,0.95),
("B5","Integrated SIM in the PSM","r1,r9",1.0,4.5,0.5,0.85),  # r174: 0.9->0.85 (silicon proven, but ~0.8 M iSIM devices in 2024, mostly IoT; no named consumer phone; GSMA experts expect eSIM to stay the majority)
("B6=AUD3","Audio-haptic waveform engine","r1,r8",0.8,4.5,0.5,0.9),
("P2","Secure biometric mode on LPNPU","r5",1.5,4,0.5,0.85),  # r116: 0.8->0.85 (Apple Secure Neural Engine = protected NPU portion, shipping)
("ST2","Inline near-storage filter in the I/O-tile NVMe path (+ NVMe Computational Programs host support, optional; r141)","r10",1.5,2,1.5,0.6),  # r141: device-side CS market stalled (SmartSSD shelved, ScaleFlux dropped CS, SNIA CS API flat); host filter kept
("C10=tile-tech I2","Event-sensor port + event binner feeding the LPNPU (Sony/Prophesee; 36 uW ULP, r18 re-scope)","r1,r18",2.0,4,0.5,0.7),
("DSP3","Display-pipe scaler/colour engine","r8",1.0,6,1.0,0.8),
("A1","Home tile for Xeon accelerators (QAT/DSA/IAA complex on 06E; DLB already homed in TD tile r136)","r1,r6,r146",4.0,1,3.0,0.8),  # r146: cost 4.0 -> 3.0: DLB moved out (r136), 06E density shrinks the complex; Granite Rapids precedent = accelerators on the I/O die
("DSP1","Phone panel link: 1-lane eDP 1.6 is already in V1; remaining gap = MIPI DSI-2 v2.2 TX on Atom, sharing CAM1 C-PHY (r143)","r8,r143",1.0,2,1.0,0.7),  # r143: re-scoped, not re-scored; V1 eDP 1.6 on every SKU covers a 1-lane internal link
("R1","Tail-aware radio traffic batching via HWTD/LP Island (standby ~-3 mW of 18.9)","r26",1.5,4,0.5,0.6),  # r118: 0.7->0.6 (OS Doze already batches; R1 = radio-awake hint, saving is incremental)
("R2","MLO link parking at low load (extends V1 Full MLO; Killer gaming band exempt)","r26",1.0,3,0.5,0.8),
("D1","Content-adaptive refresh governor (2DKR velocity hint -> HWTD, beyond V1 ROD)","r24",2.0,4,0.5,0.8),  # r220: 0.75->0.8 (Intel IIDT 2.0 + BOE Winning Display run different refresh rates on different panel regions, e.g. video smooth beside notes low: a per-region/per-layer policy precedent from Intel itself; source-side hint path still S). r112: 0.7->0.75 (Windows DRR + Android setFrameRate ship the governor and its judder handling; hardware signal stays S)
("D4","Luminance-only perceptual budgeting on NPU (opt-in, Puretone-safe)","r24",2.0,4,0.5,0.5),
("D2","Compressed 2DKR layer surfaces: decode already in floorplan 2DKR layer pipes; residual = one shared compressed-surface format across producers (r145)","r24,r145",0.2,2,1.0,0.8),  # r317: impact 0.3->0.2 (kept Elementalist "lossless compression on every memory path", targets.md l.18, also listed in memory NOTES l.22: if the display tile and 2DKR read through that path, a shared surface format matters less; only non-GPU producers remain); r145: floorplan round12 2DKR already sizes 16 layer pipes with decompress + FB compression enc/dec 0.6 mm2; impact 0.5 -> 0.3
("H2","LPDDR6-PIM command support in the MC (JEDEC standard nearing completion; Atom 8B 17-20 -> 34-82 tok/s, r140)","r3,r18",2.0,2,1.0,0.7),  # r140: JEDEC says LPDDR6-PIM standard "nearing completion" (Apr 2026); V1 Atom LPDDR6X-8600..10200
("P4","UCIe partner-chiplet port on the photonic base (reuses approved 14A-E UCIe 1.1 48G, r18)","r5,r18",2.0,1.5,1.5,0.7),  # r144: UCIe 3.0 (Aug 2025) adds 48/64 GT/s + chiplet manageability (FW update, open-drain event pins); Intel Foundry Chiplet Alliance targets interoperable + secure chiplets
("A8","High-speed Ethernet / RDMA NIC + IEEE 1588 HW timestamps (extends V1 Intel 2.5GbE; Xeon only, laptops via TB6/C3 dock, r148)","r1,r148",1.0,1,2.0,0.7),  # r312: impact 1.7->1.0 (r301 sweep missed tech-roster S4: 10GbE on the I/O tile is KEPT; with the P8 56G/224G PHYs only RDMA transport + 1588 timestamps remain); r301: cost 4.0->2.0 (approved 14A-E roster P8 already puts 64G PHY w/ 56G Ethernet + 224G SerDes for Ultra Ethernet on the I/O tile; remaining = MAC/RDMA transport + 1588 timestamp unit); r148: reach 2 -> 1: 10GBASE-T PHY ~2.5 W/port (E610-XT2 5.1 W dual) belongs in the dock; TB6 160 Gbps / C3 fibre dock link already carry dock NICs
# withdrawn r18: ("C8","CGRA / eFPGA fabric tile","r1,r6",2.3,1.5,5.0,0.5),
("C3","Photonic external I/O chiplet (Lightmatter L200/L200X class, 8-17x V1 UPI, r18; L20-class 6.4 Tbps dock link, r147)","r1,r6,r18,r147",3.6,2.0,5.0,0.7),  # r147: reach 1.5 -> 2.0: Passage L20 (6.4 Tbps, NPO, sampling late 2026) + vClick detachable fibre array fit a dock link on top laptops, not only Xeon
# withdrawn r18: ("X6","6G-ready front-end headroom","r9",1.0,4,2.0,0.3),
("XB1=tile-tech DS1+DS2","Puretone + Skip-Scan feeder in the Display Engine (CRT-VR scan silicon)","r14",3.0,5,1.5,0.7),
("XB2","Display-stream AV2 encoder for XCD-LED (link question open)","r14",2.5,4,2.0,0.5),  # r195: 0.6->0.5 (only the 870-1,200 Hz range needs AV2; that is 128-177 Gpx/s, 64-89x the first AV2 HW IP (Chips&Media 8K60/4K240 decode, May 2026); no AV2 encoder IP yet)
("XB4","Hexa RAW 6-channel path in IPU 8.2 (alpha0)","r14",2.0,5,1.0,0.7),
("XB6","Killer S1 <-> Klangkerne Wi-Fi 7 direct audio + head pose","r14",1.5,6,0.5,0.85),  # r107: 0.8->0.85 (Qualcomm XPAN ships 96/24 lossless Wi-Fi headset audio; sub-2 ms stays S)
("PH1-Z","Sleep refresh: 06E-M ZAM >=10x JEDEC retention + temp-compensated SR, contents kept (512 GB 322 -> 32 mW; PASR only as alt, r20)","r7,r20",2.0,3,0.5,0.6),  # r298: no re-score; TCSR half = extension of kept Heat-Aware Refresh Ladder (IGZO) to ZAM; r260: impact 3.0->2.0 (Francis kept 06E-M long-retention >=10x JEDEC + active power-down, FRANCIS-DECISIONS.md l.24; remaining new = temp-compensated SR + gating the 06E periphery floor that r166 showed dominates SR) ; r114: 0.6->0.7 (10x = low-temp refresh scaling x RAIDR-class binning; VRT needs ECC scrub); r166: 0.7->0.6 (Micron LPDDR4X IDD6 25C same full vs 1/8 array: SR floor-dominated, 10x refresh cut gives 1.4-5.3x unless 06E periphery floor is also gated)
# withdrawn r18: ("XB7","Ruby-lifetime chassis thermometer","r14",0.8,3,1.0,0.4),
]
# v2-docs cross-check (Dec 16, read-only): N = new, E = extends a kept V2 decision, D = already decided (dropped from ranking)
STATUS={"A4+PW2":"E foveros-2/PROPOSED-TECHNOLOGIES.md #5 Deep-stack power spine","C1(+H4)":"E elementalist/xmx5.md kept paged KV cache + weight-stream engine",
"A3+MF1":"E nodes/06E/TECH-PROPOSALS.md #2 Edge Verify, #3 Island Sense Mesh (approved)","MF2+MF3":"D foveros-2/PROPOSED-TECHNOLOGIES.md #3 Known-good stack gate, #4 Optical loopback test (decided)",
"ST1b":"E elementalist/game-compression.md (kept engine)","R1-R7":"E foveros-2/PROPOSED-TECHNOLOGIES.md #7 Lane spare map covers R5 sparing","P1":"E elementalist/final-sweep.md kept GPU confidential computing",
"TH1":"E nodes/06E/TECH-PROPOSALS.md #3 Island Sense Mesh","A7":"E elementalist/api-feature-audit.md kept late-warp + beam-raced slice warp","C7":"E nodes/06E/TECH-PROPOSALS.md #1 Vault Ferro (NV flops)",
"P3":"E elementalist/final-sweep.md kept MIG-style partitioning","XB1":"E elementalist/api-feature-audit.md kept beam-raced slice warp on the display tile",
"R2":"E V1 Killer S1 Full MLO","D1":"E V1 Refresh On Demand + TD Display ROD Coordination","D2":"E floorplan 2DKR parts-based sizing (FB compression)","ST4+ST5(+B3)":"E V1 PSM BitLocker Key Isolation (keys in Pluton)","DBG1":"E tile-tech 20 F3 Comb Clock global timestamp domain (PROPOSED, r156) + kept latency timestamps","A2":"E V1 LP Island on every SKU + always-on inference NPU (v1-hub-tiles INNOVATION-INVENTORY)","A1":"E V1 SKU-page Xeon accelerators + MC tile on 14A-E (v1-hub-tiles inventory)","C3":"E V1 FiberOptic-VEROS photonic interconnect (v1-hub-tiles inventory)","B5":"E V1 5G Sub-6/mmWave on the Killer S1 tile (v1-hub-tiles inventory)","PH2":"E V1 PSM Intel Boot Guard verified + measured boot","P2":"E V1 PSM Windows Hello hardware root bound to Pluton","C9=W1 (=tile-tech W1)":"D kept in V2: approved 14A-E tech-roster S1, Wi-Fi 8 (802.11bn) on the Killer S1 (r296; was merged into tile-tech W1 r35)","XB1=tile-tech DS1+DS2":"M merged into tile-tech DS1/DS2 (r35)","C5=tile-tech Z3":"M merged into tile-tech Z3 (r35)","TH1=tile-tech T4":"M merged into tile-tech T4 (r35)","C10=tile-tech I2":"M merged into tile-tech I2 (r34)","PH1":"E V1 Connected Standby (phone-tier budget inside it)","A5":"E V1 Xeon SKU-page DLB","DSP3":"N (partly covered: floorplan round12/areas.md 2DKR overlay pipes with scaler + HDR)","PH1-Z":"E research-overnight/tile-tech C18/C29/C65 (06E-M retention requirement; 06E-M ZAM cells kept in elementalist/targets.md)","C5":"E elementalist/targets.md kept feed-gap fix: Logic in the ZAM base die","C4=tile-tech IO3":"M merged into tile-tech IO3 (r41)","CAM5":"E V1 IPU Per-Scene Denoising (multi-band NR)","A8":"E V1 I/O tile Intel 2.5GbE 802.3bz","P4":"E nodes/14A-E/tech-roster.md approved UCIe 1.1 48G (Klangkerne/PSM to photonic base)"}
rows=[r for r in rows if not STATUS.get(r[0],"N").startswith("D")]

out=[]
for r in rows:
    i,n,src,imp,reach,cost,conf=r
    v=imp*reach/6*conf/cost
    out.append((v,i,n,src,imp,reach,cost,conf))
out.sort(reverse=True)
print("| # | ID | Proposal | Rounds | Impact | Reach /6 | Cost | Conf. | Value | V2 status |")
print("|---|---|---|---|---|---|---|---|---|---|")
for k,(v,i,n,src,imp,reach,cost,conf) in enumerate(out,1):
    print(f"| {k} | {i} | {n} | {src} | {imp} | {reach} | {cost} | {conf} | {v:.2f} | {STATUS.get(i,'N')[0]} |")
print()
print("## Impact-led view (impact x reach/6 x confidence, cost ignored)")
print("| # | ID | Proposal | Score |")
print("|---|---|---|---|")
imp=sorted(((r[3]*r[4]/6*r[6],r[0],r[1]) for r in rows),reverse=True)
for k,(s,i,n) in enumerate(imp,1):
    print(f"| {k} | {i} | {n} | {s:.2f} |")
print()
print("## Dropped as already decided in V2")
for k,v in STATUS.items():
    if v.startswith("D"): print(f"- {k}: {v[2:]}")
print()
print("## Withdrawn in round 18 (speculation loop 2)")
WITHDRAWN={"C8":"CGRA/eFPGA tile: only fits Xeon slack; no workload where it beats XMX5/HNPU/QAT-class blocks on perf/W (QuickLogic eFPGA on 18A exists if Francis wants it)",
"X6":"6G front-end: Rel-21 ASN.1 freeze is Mar 2029 and the ~7 GHz band needs new RF hardware (Qualcomm); nothing to build yet",
"XB7":"Ruby-lifetime thermometer: +/-2.5 K at 300 K vs a 14 mK shell gradient; a thermistor behind the shell already reads skin"}
for k,v in WITHDRAWN.items(): print(f"- {k}: {v}")

