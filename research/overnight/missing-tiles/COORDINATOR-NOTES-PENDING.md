# Coordinator notes not delivered (message limit reached, lifts 2026-12-16 18:45 UTC)

## Round 105 (daf945a)
DBG1 audit. Grounded pattern (Intel Trace Hub, PT TSC/MTC/CYC, CoreSight CTI/CTM). PT makes "hundreds of MB/s per core" (perf manual), so at 300 MB/s the 64 MB ring holds ~2.4 pre-trigger frames, not ~7. Proposed fix: rate-sized ring 64-192 MB (armed only, <=~5 % of the 4 GB Kache) or ZAM spill (~38 mW at 4 GB/s). Impact 3.0 and confidence 0.9 kept; no re-rank. Small MB/MiB slip in r69 (78.1 vs 80 ms). HANDOFF DBG1 line updated (708 words).

## Round 106
PW5+PH5 audit. Grounded by Apple iPhone performance management (HT208387: impedance + cold + low SoC, with peaks managed to prevent shutdown) and by Intel Core Series 3 "Vsys_crit based Reactive PL4" (section title). Round 11's laptop "~400 W at 10 %/0 °C" is too high; with realistic cell + pack resistance and a ~10 A pack cap it is ~55-120 W. This has no effect, because V1 X9 runs at 5.7 W or less on battery (55/176 W are ADAPTER profiles). Phone: a higher-R pack (~0.2 Ω at 0 °C) reaches the 7.3 W radio + flash peak even when new, which strengthens PH5. Impact and confidence kept; no re-rank (still tied to Q14).

## Round 107
XB6 audit (TH1 skipped: owned by tile-tech T4). Qualcomm XPAN (Snapdragon S7 Pro) ships 24-bit/96 kHz lossless Wi-Fi headset audio, P2P or via AP: the same format the wH105 page promises. Sub-2 ms stays S: an R-TWT study gives <3 ms average at a 4 ms period, so it needs a ≤~1 ms period plus XB6's OS bypass. Air time is 4-31 µs per block; head pose costs 13-19 kb/s. V1 Sonoral still has no listener-pose input. Confidence 0.8 -> 0.85, value 2.40 -> 2.55, order unchanged (#8).

## Round 108
A9 camera privacy audit. V1 has no camera gate or indicator; its privacy line is SONAR's "no camera". A9 is complementary to P2 (P2 covers biometric matching, A9 every frame). It is grounded by the Apple MacBook Neo indicator ("even with root or kernel privileges", exclave blit) and Windows Hello ESS (isolated camera pathway into VBS). Round 1's "Lunar Lake PSE camera/ISP security" precedent is not confirmed by sources and is downgraded to A. New dependency: a PSM-owned indicator overlay plane in the display path. Confidence 0.9 kept, no re-rank.

## Round 109
TH4 audit. V1 has "fans audible", "thermal silence" and GNA "Acoustic Context Awareness", but no fan control tied to room noise, so TH4 stays N. However, the core idea is prior art: HP US 11,720,154 B2 (2019) uses a mic to measure ambient noise and allows more fan noise in loud rooms, and older patents exist. Round 12's "most inventive" label is withdrawn. NewGen's additions are GNA scene classes, a fan-aware estimate, a tonality margin, AFFINITY dBA budgets, pre-spin and the dock. The 40 dBA gain drops from +45 % to +16-29 % with a 3-6 dB tonal margin. Confidence 0.8 -> 0.85, impact kept, value 2.12, order unchanged.

## Round 110
P1 audit. Not a re-proposal: V1 TME-MK has no integrity, and V1 PSM anti-replay covers attestation only. Apple SEP MPE is the same design (AES-XEX + CMAC, replay protection from A11/S4); Gueron's SGX MEE is the second precedent. P1 stays off B1's ECC bits (separate table) and differs from TDX by adding freshness. Correction to round 33: split counters cut the table ~1.6× (23.4 % → 14.3 %), not several-fold; a 28 b MAC gives ~7 %. New question for Francis: MAC size (56-64 b recommended). Confidence 0.8 -> 0.85, order unchanged.

## Round 111
AUD2 audit. V1 has no speaker protection (0 hits); the wH105 page already credits Klangkerne with "Driver-Aware DSP". Grounded by TI TAS2563 and by Apple's host-side model (TAS2764 I/V sense + CoreAudio plugin). New headline value: protection in Klangkerne is OS-independent. Asahi Linux had to write speakersafetyd because Apple's protection is OS-resident. Wording fix: use I/V-sense amps with the model in Klangkerne, not a second model on top of smart amps. Confidence 0.95, value 1.90 kept.

## Round 112
D1 audit. V1 has ROD ("to zero" when static) and Full VRR with per-display VRR curves, but no rate policy for slowly changing content, so D1 stays E. Windows 11 DRR (60 Hz for writing, seamless 120 Hz for inking/scrolling) and Android setFrameRate (cadence-matched video) ship the governor. D1's new part is the hardware 2DKR velocity signal (S), which works for apps that never declare a rate. Condition added: step only within VRR, no mode switches. Confidence 0.7 -> 0.75, value 1.87 -> 2.00, now ranked above AUD2.

## Round 113
CAM3-4 audit. V1 BionzXR already has ProRes ("First Non-Apple ProRes") and ProRes RAW, with no APV and no log curve on any Intel page. APV (royalty-free, intra-only, 10-16-bit) is in Android 16 and Galaxy S26 (Wikipedia; RFC 9924 listed). Reframed: CAM4's value is Android interchange plus royalty-free licensing, since ProRes already fills the mezzanine role. CAM3: the Xperia 1 VI page names S-Cinetone, not S-Log3, so the proposal becomes a preset pair S-Log3 + S-Cinetone (LUTs). Value 1.80 kept.

## Round 114
PH1-Z audit. Round 20's 322 mW (512 GB) and 1.29 W (2 TB) match the floorplan's 0.161 W per 256 GB stack exactly. The 10× requirement now splits into LPDDR-style low-temperature refresh scaling (~4×, A) times retention-aware binning (RAIDR: 74.6 % fewer refreshes, G), ~15× in total, so the kept 06E-M cells' longer retention becomes margin rather than a must. New requirement from the IGZO lesson: an ECC scrub on sleep entry and exit, because VRT cells flip and refresh keeps the flip. Confidence 0.6 -> 0.7, value 1.80 -> 2.10.

## Round 115
PH2 audit. V1 has the Boot Guard + measured chain ("Deviations halt the system") but states no cold or update boot time, so PH2 stays E. It is grounded by dm-verity (blocks hashed as read; hashing everything at boot would mean "long periods to boot") and by coreboot saving RAM training to flash. Fix: the training cache lives in boot flash with a PSM MAC, so the C7 MRAM dependency is removed (dependency graph r42 is affected). UFS 5.0 "inline hashing" semantics are not public, so it is used only as an accelerator under a PSM-anchored root hash. Value 1.60 kept.

## Round 116
P2 audit. V1 binds Hello credentials to Pluton but names no protected matching path, so P2 stays E. Apple's Secure Neural Engine ("A portion … protected within the Secure Enclave") is the same design, and Windows ESS and the Snapdragon 845 SPU also ship. New requirement for a time-shared LPNPU: scrub SRAM on secure-mode entry/exit and deny debug access. Applies to built-in IR cameras only (ESS rule). Confidence 0.8 -> 0.85, value 1.60 -> 1.70. Also noted in round 42: PH2 no longer depends on C7.

## Round 117
ST3 audit. Round 18's 83 s / 0.9 Wh assumed V1's 24 GB/s sequential rate for all 2 TB. Real SSDs write fast only into their SLC cache: Samsung 9100 Pro 2 TB does 12.9 GB/s for 226 GB, then ~1.9 GB/s. That makes a full 2 TB image ~10.8 Wh (~4.8 Wh with both X9 SSDs). Re-scoped: size the image from in-use pages (Windows hiberfile 40 %/20 % of RAM) and cap it to the cache, giving 0.1-1.3 Wh, so the ~1 Wh reserve holds. PH1-Z's 0.13 W sleep makes hibernate the critical-battery action only. Value 1.40 kept.

## Round 118
R1 audit. V1 "Network Channel Flow Analysis" classifies and routes flows but never defers them, so R1 stays N. However, Android Doze already suspends network access and batches syncs and jobs into maintenance windows. Round 26's ~3 mW was measured against unbatched wakes, so it is now an upper bound. R1 is reframed as a Killer S1 → HWTD "radio already awake" hint that lets deferred work ride existing RRC tails. Confidence 0.7 -> 0.6 (first downgrade this audit series), value 1.40 -> 1.20.

## Round 119
B5 audit. V1 has 0 SIM/eSIM/iSIM/eUICC hits (earlier "esim" matches were CSS class names), so B5 stays E. Grounded by the Qualcomm/Thales Snapdragon 8 Gen 2 iSIM ("less than 1 sq mm", first GSMA iSIM certification). Fixes: area <1 mm² (was <0.5). GSMA SGP.18 requires the integrated TRE to be certified against PP-0117 via GSMA eSA or SOG-IS EUCC, which V1 PSM's FIPS 140-3 L2 does not cover; that is a programme requirement. Value 1.35 kept.

- r120 PH3+TH3: V1 has no skin-temperature limit (Tj 105 only). Precedent: Panther Lake datasheet "Skin Temperature Control", Intel DTT, Android Thermal HAL skin sensor + getThermalHeadroom. Reframed as extension (HWTD RC skin forecast exported to AFFINITY/OS). IEC TS1 values = A. 1.33 kept.

- r121 ST1b: V1 DirectStorage 2.0 names no decode stage on any SKU; QAT/IAA Xeon-only. Console fixed-function decoders (PS5 Kraken ~9 Zen 2 cores; XSX ~5) ground it. 8 vs 80 pJ/B remain A. 1.33 kept. Still Question 10 for Francis.

- r122 D4: V1 has no content-adaptive display luminance; V1 Elementalist VRS 3.0 already uses an LPNPU saliency model. Panther Lake DPST 8.0/OPST 1.1 = precedent, so D4 = spatial extension reusing that map. 1.33 kept.

- r123 C1+H4: split into C1-placement (lossless default, 2.05x on 8B@128k only if Kache >=10 TB/s, an unset number) and C1-eviction (opt-in; 20 % eviction loses quality per arXiv 2510.13334; V1 HNPU says "full context windows"). X9 must split pages by bandwidth. 1.19 kept.

- r124 XB4: correction: α0 V1 page names "6-CH SPECTRAL DEMOSAIC" in BIONZ-XR, so keep a 6-ch registration/demosaic stage. Default 6x6 matrix must be Puretone-sparse (pure M -> display M only). Placement IPU 8.2 vs BionzXR tile = Francis. 1.17 kept.

- r125 PW3+PW4: bypass charging is shipping in-lineage (Sony Xperia HS power control, ROG Phone, Samsung with PPS), all app-triggered. Eventide's new part = HWTD load-predicted bypass/fast-charge split (PW3). 1.12 kept.

- r126 PW1: re-ranked 1.12 -> 1.00 (no shipping dual-USB-C aggregation precedent). Arithmetic confirmed (3.6 h on one 240 W at X9 Performance). Alternative for Francis: cap ~150 W package while charging instead of two inputs.

- r127 B6=AUD3: re-scoped smaller: waveform DSP lives in CS40L-class driver ICs already (audio-coupled haptics over I2S); Eventide adds only a sample-locked haptic TDM slot on Klangkerne. 1.08 kept.

- r128 P3: extends kept Elementalist MIG-style partitioning to the HNPU. XDNA docs confirm mechanism + ~0 area. HWTD-owned bind/merge = S. i500 excluded (no NPU). 1.07 kept.

- r129 H1: possible new Francis question: does ZAM's kept 1.2 pJ/bit assume full-row or fine-grained activation? If fine-grained, H1's ~36 W (docked, 20 TB/s) mostly double-counts. FGDRAM grounds the mechanism. 1.07 kept.

- r130 R1-R7: confirmed vs HBM3/UCIe practice. NEW sub-item R8: ZAM row-hammer management (RFM/PRAC-class) is in neither V1 nor the bundle; added inside R1-R7 at ~0 area. Patrol scrub 23 MB/s, 0.22 mW confirmed. 1.05 kept.

- r131 B4: U1 reframed to ship 802.15.4z first (4ab got a PAR extension in 2025); T1 grounded by Apple (iPhone 15 Pro+, M3/M4 Macs/iPads); F1 + B5 share a PSM certification burden. 0.94 kept.

- r132 PH1: LPDDR5X datasheet self-refresh = 0.39 mW/GB (G) -> 21.3 / 10.5 mW, 36 / 73 days. Headline holds. Retained state re-cited to kept 06E ferroelectric NV flops (not C7 MRAM). 0.93 kept.

- r133 R2 (MLO parking): best framing = V1's own Bluetooth "Power-Saving Default" rule applied to Wi-Fi 7 MLO (STR -> EMLSR when no game). Mechanism shipping; new part is HWTD-driven policy. 0.80 kept.

- r134 DSP3: colour half already real Intel hardware (degamma/CTM/gamma); new = Puretone-safe 3x6 stage + AI pipe scaler. Possible overlap with tile-tech XB1 (M). Tone-map offload framed as an extra low-power playback path, BionzXR kept. 0.80 kept.

- r135 CAM1: lane math confirmed (55 Gbps = 3 C-PHY v2.1 trios, ~82 mW Rx). Always-sensing cameras kept out of CAM1 scope. Atom 12x10 fit still open. 0.79 kept.

- r136 A5: mechanism grounded (DLB2), client benefit depends on runtime adoption (A). TD tile is 06E per the approved move, so A5 sits on 06E (round 1 said 14A-E). Overlaps tile-tech C1 task rings. 0.70 kept.

- r137 A7: framed as the pose source for V1's existing consumers (VRV2 head-motion compensation, XeLL Pro+ warp). Scope = head/world pose + depth only (eye tracking has its own page). 0.70 kept.

- r138 CAM5: utilization correction (peak 11-28 % -> ~23-57 % effective of LPNPU) strengthens Q7's default = IPU neural fabric (IPU on 06E per approved move). 4K30 grounded by Qualcomm; 4K60 frontier. 0.58 kept.

- r139 XB2: for Q11, VESA VDC-M over iDP 1.0 covers new 16K content up to ~870 Hz (DSC ~650 Hz); AV2 only needed above that. AV2 v1.0 spec released May 2026. Puretone risk = chroma error before Meridian's split. 0.50 kept.

- r140 H2: JEDEC LPDDR6-PIM "nearing completion" (Apr 2026) -> conf 0.7, value 0.47, rank 51. Corrected r18's LPDDR6X-10400 to V1's 8600-10200: Atom 8B 17-20 -> 34-82 tok/s. No-ZAM counterpart of C5. Vendor-part dependency + bank contention flagged.

- r141 ST2: split into ST2a inline I/O-tile filter (any NVMe drive; X9 reuses V1 IAA filter primitives, inline before DRAM write) + ST2b NVMe Computational Programs host support (driver-only option). Device CS market stalled (SmartSSD shelved, ScaleFlux dropped CS). conf 0.7 -> 0.6, value 0.20, rank 54. V1 has two NVMe figures (IO tile ~24 GB/s, ZAM diagram ~32 GB/s); not overruled.

- r142 A4+PW2: A4 = 48 V -> ~1.4 V input stage feeding FOveros 2.0 spine #5 (approved set). Intel IEDM Dec 2025 GaN chiplet (300 mm, 19 um, Si PMOS on same chiplet, 78 V) grounds PW2 -> conf 0.8, value 0.42, rank 52. FLAG for the floorplan: conversion loss 402-544 W at 2 kW (SC 90 vs 85 %) is NOT in B6c 2 kW thermal runs; the 1.4 V feed is ~1.7 kA, so stages must be distributed per tile; 1.4 V vias ~635 mm2 (~15 % of B6c). Dock current is 50 A at 48 V (r11 said 42 A, pre-loss).

- r143 DSP1: "iDP Lite" dropped. V1 eDP 1.6 is on every SKU incl. Atom (A3-533U), and 1 eDP lane + DSC covers a phone panel. Re-scoped to an optional MIPI DSI-2 v2.2 TX on Atom (V1: 0 MIPI hits), sharing CAM1's C-PHY. RGB third-party panels only, so no Puretone conflict. Q for Francis: do Atom phones need DSI panels? 0.23 unchanged.

- r144 P4: conf 0.6 -> 0.7 (UCIe 3.0 Aug 2025 manageability + Intel Foundry Chiplet Alliance), value 0.23, rank 53. Consistent with D9: UCIe is only the die-to-base hop, then photonic. Note for the 14A-E roster owner: "UCIe 1.1 at 48G" is Cadence IP wording, while 48 GT/s is a UCIe 3.0 rate in consortium numbering. A partner port should target 3.0 (not a correction, Francis's call). Needs PSM isolation + FOveros 2.0 #3 known-good-stack gate.

- r145 D2: hardware half already in kept floorplan 2DKR sizing (16 layer pipes w/ decompress; FB compression enc/dec 0.6 mm2). Residual = one shared lossless compressed-surface format across producers (AFBC/DRM-modifier lesson); format alignment, mostly SW. Impact 0.5 -> 0.3, value 0.08, rank 59. Also fixed r141/r143 rank drift (ST2 55, DSP1 54).

- r146 A1: node corrected 14A-E -> 06E per Francis's node rule (14A-E only for non-scaling unimportant tiles). Complex = QAT+DSA+IAA (DLB in TD tile per r136; IAA filter slice inline per r141). Granite Rapids precedent: all four on the I/O die (HC2023). ~3-6 mm2/complex (2x 06E density, A), 2 per X9/X7, placement = floorplan's call, no B6c block moves. Cost 4 -> 3, value 0.18.

- r147 C3: L200 "available 2026" -> announced; Lightmatter production sampling 2027 (Futurum, Oct 2026 OCP tray = validation platform). New: L20-class 6.4 Tbps (sampling late 2026) + vClick detachable FAU -> fibre dock link for the docked X9 (~40x TB6), sharing the faceplate with the V2 external laser module (light in vs data out). Reach 1.5 -> 2.0, value 0.17, rank 57. Consumer dock-cycle durability of fibre = S.

- r148 A8: laptops covered by TB6 + dock NIC (10GBASE-T ~2.5 W/port, E610-XT2 5.1 W dual -> PHY belongs in the dock); Xeon on-die RoCE stays, folded into the C3 question. Reach 2 -> 1, value 0.05, rank 59. ALL non-M items in rank_all now have an assumption audit (r120-r148 this session + earlier rounds).

- r149 CORRECTION to r142: r35 addendum already modelled the A4 chain (48 V -> GaN 12 V 97.5 % -> R4-5 IVR 97 % = 94.6 %, 115 W on package, 98.6 C at 2 kW, ~44 A). r142's 400-550 W only applies if the FOveros 2.0 spine's per-tier SC (85-90 % assumed in the V2 doc) FOLLOWS that chain (-> ~350-490 W). Open reconciliation: does the spine's SC replace R4-5's final step or follow it? Existing Francis Q18 covers the chain choice.

- r149 summary: audit pass complete; top 10 + brief top 5 + "53 live" unchanged. 6 new Francis questions (H2 PIM, ST2a filter, DSP1 DSI-2, C3 dock link, H1 ZAM pJ/bit basis, PW1 cap alternative) in round149/154-AUDIT-PASS-SUMMARY.md. Floorplan items: A4 spine-vs-R4-5 reconciliation; A1 06E Data Engine slot.

- r150 TH2 second pass: kept 0.85. Correction to r96: ZAM 10 % TIM change at a 20 W ping = ~0.02 K (not 0.8 K; only the TIM share changes). Detectability = heat flux x TIM share = the fault's own thermal consequence, so TH2 sees the faults that matter: small tiles 0.37 K at 20 W; CPU block ~0.5 K under Unleashed load. VC dry-out = common-mode rise across ping tiles; dock ramp catches it docked. Telemetry accuracy still A (TI VR14 datasheet NDA).

- r151 XB6 second pass: kept 0.85. Link format now 2-vendor grounded (XPAN + vivo TWS 5 Pro, 4.6 Mb/s 96/24, Jul 2026). Shipping latency ~42 ms vs canon sub-2 ms, so S stays. For the wH105 page owner (not questioning canon): vivo buds drop 11 h -> 5 h on Wi-Fi; Qualcomm claims power parity.

- r152 B1 second pass: kept 0.9. Weakest = ChkTag tag geometry (MTE-like 4 b/16 B assumed; no public granule/width). Sensitivity: 8 b/16 B tags push ZAM 17a off the exact chipkill fit and use all LPDDR6 metadata -> costed fallbacks (SEC-DED + tags; Kache +2.8 %). Suggest a one-line caveat in Q17. DDR6 layout still unpublished.

- r153 MF4 second pass: kept 0.9. Dock-magnet flag quantified: STT-MRAM standby safe to a few hundred mT; writes OK to a few tens of mT (arXiv 2409.05584). NdFeB latch (10x3 mm) gives ~25 mT at 10 mm, ~4.6 mT at 20 mm. Rule for the thermal-gate dock design: latch magnets >=20 mm laterally from the PSM tile (or mu-metal patch / 06E ferroelectric route).

- r154 AUD1 second pass: kept 0.9. 2 pJ/MAC still unpublished by vendors (Cadence HiFi: MACs/cycle only). Break-even vs one awake LPE core (0.18 W): X9 57, 594H 86, phone 225 pJ/MAC, so a >=28x margin. At 10x worse (20 pJ/MAC): phone <=16 mW while capturing.

- r155 ST4+ST5 second pass: kept 0.9. Cite SP 800-88 Rev. 2 (not Rev. 1): CE-as-Purge requires encryption from first write (ST4 on from provisioning), zeroizing every key incl. wrapping/derivation and escrow copies, FIPS 140 for federal claims. Rambus ICE 50 Gbps-2 Tbps -> 1 engine covers X9 384 Gb/s.

- r156 DBG1 second pass: kept 0.9. CORRECTION: the global timestamp domain is tile-tech F3 Comb Clock = PROPOSED (medium), not kept; rank_all status text fixed. Precedent Qualcomm US 11,625,064 chiplet counter sync ~52 ns: fine for Jank Ledger (us); cross-tile ns ordering needs F3 or two-way per-link offset calibration on the deterministic 2.6-2.9 ns hops.

- r157 A3+MF1 second pass: kept 0.9. Fleet data (SemiEngineering Sep 2026): SDE ~100-1,000 DPPM, 80 % time-0 escapes, Intel 1.2 M CPUs: >70 % of defects caught by exactly one test. MF1 cadence -> front-loaded early-life campaign (full rotated seed set over first 2-4 weeks, idle/on-charger), then ~1 scan/core/day; seed rotation mandatory.

- r158 PW5+PH5 second pass: kept 0.9 / rank 10. The −20 °C R multiplier ×3.5 (A) is at the low end of a secondary 3-5× band, and a higher multiplier strengthens PH5. Honor (2025) markets 10 % SoC at −20 °C on Si-C phones. Top-10 second pass DONE (r150-r158), no top-10/top-5 change.

- r159 second-pass summary (round159/164): top-10 second pass is complete. There are no confidence or rank changes. Rules gained for MF4, MF1 and ST4+ST5. Corrections for TH2 (ZAM ping ~0.02 K) and DBG1 (F3 is proposed). Next: third pass on ranks 11-15.

- r160 G1 second pass: kept 0.9 / rank 11. Area is bounded by the BCM4778 package (6.5 mm² at 7 nm), giving G1+U1 ~4.5-5.5 mm² on 14A-E. Proposed L6 option (Qualcomm X105, Jun 2026, ships L1/L2/L5/L6). Possible Francis question: should G1 be L1+L5 or L1+L5+L6 on phone/Atom SKUs?

- r161 A2 second pass: kept 0.9 / rank 12. ST ISPU grounds fusion at ~0.41 mW (226 µA) and events at 7-50 µW; A2 quote tightened. Proposed: A2 accepts pre-processed smart-sensor events too (in-sensor processing is the honest alternative).

- r162 A9 second pass: kept 0.9 / rank 13. The secure overlay indicator is grounded: the X230 LED bypass (2024) shows the problem and Apple's exclave overlay (2026) shows the fix. Proposed: PSM-signed camera firmware. An optional hard-cut switch is a possible Francis question, since it touches Ceraluminesium sealing. The display path must grant the PSM one overlay plane.

- r163 TH4 second pass: kept at 0.85 / rank 14. Proposed control target: keep blade-pass tones non-prominent per ECMA-74/418-1 (TNR < 8 dB, PR < 9 dB at ≥1 kHz). The gain hinges on fan tonality, which gives Noctua lineage a concrete role (low-tonality blade design). The library scene keeps the conservative cap.

- r164 P1 second pass: kept at 0.85 / rank 15. Area is corrected to ~0.01-0.05 mm² (CAST AES-GCM 7 nm: 27.6 k gates for 19.8 Gbps). One F-class engine covers PSM spills. The open question is still the MAC width (56-64 b recommended).

- r165 ranks 11-15 second-pass summary (round165/170): no rank changes. Three possible new Francis questions: G1 L6 band; A9 hard-cut switch vs Ceraluminesium sealing; TH4 fan tonality spec (Noctua lineage). P1 MAC width already asked (r110).

- r166 PH1-Z second pass: CORRECTION. Micron LPDDR4X IDD6 at 25 °C is identical for full and 1/8 array (0.40/0.90 mA), so sleep self-refresh is floor-dominated (~0.43 mW/GB typ), not refresh-dominated. A 10× refresh cut alone gives 1.4-5.3×. "322 → 32 mW" also needs the ZAM sleep floor cut to ≤~5 % via 06E base-die periphery gating (proposed; costs wake latency). Confidence 0.7 → 0.6, rank 16 → 20, top 10 unchanged. Relevant to the floorplan thread: its ZAM SR figure (0.161 W/stack) is likely mostly floor, so don't scale it linearly with refresh rate.

- r167 D1 second pass: kept 0.75 / rank 16. LG 1-120 Hz content-adaptive LCD shipped in 2026 (XPS 14, 43 h browsing). The static share is V1 ROD's. D1's differentiator is pre-composition hints (cadence lock, input pre-step). Proposed: cooperate with panel-side detection via an eDP/iDP hint. Sub-20 Hz needs an oxide backplane; do not assume one.

- r168 AUD2 second pass: kept at 0.95 / rank 17. Benefit quoted at ~+3-6 dB plus bass extension (TI SLYP715 "doubles SPL"). Proposed: PSM-signed, factory-calibrated per-SKU speaker models that the OS can't override. This is the hardware form of the OS-independence headline and the guard against the Asahi-style damage risk.

- r169 CAM3-4 second pass: kept at 0.9 / rank 19. Confirmed that the Xperia 1 VII ships S-Cinetone only, with no S-Log3. So NewGen S-Log3 = Sony pro log beyond Sony's own phone (lineage via α/Cinema Line + V1 BionzXR). APV: S26 Ultra (Mar 2026), Qualcomm co-dev, 8K30, APV Log. CAM3 needs 10-bit APV/ProRes, so pair it with CAM4.

- r170 P2 second pass: kept at 0.85 / rank 21. The secure-mode rules are widened, grounded on Whispering Pixels (uninitialised GPU registers, 2024) and GATEBLEED (AMX power-gating timing, MICRO 2025). The rules: scrub registers and accumulators too; pin LPNPU power and clocks during the match (this matters given V1's aggressive gating); run a constant-time match. The dedicated slice vs time-shared choice is still Francis's.

- r171 ranks 16-21 second-pass summary (round171/176): main finding is the PH1-Z self-refresh floor (0.7 → 0.6). The floorplan thread's ZAM self-refresh figure (0.161 W/stack) should not be scaled linearly with refresh rate. Possible Francis question: ZAM sleep periphery gating (~32-50 mW per 512 GB, slower resume) vs ~120-180 mW with fast resume. Top 10 unchanged.

- r172 PH2 second pass: kept at 0.8 / rank 22. UFS 5.0 inline hashing is host-side (UFSHCI 5.0, JESD223G), so it is a hardware hash-on-read in the I/O tile and removes software SHA from the boot path (~9 ms for 96 MB). The algorithm is unpublished. Proposed: the PSM-signed tree root stays the trust anchor, and the PSM verifies the upper tree itself if the JEDEC leaf hash is weaker than the PQ-chain choice.

- r173 ST3 second pass: knock-on from r166. Overnight hibernation is routine on 1-2 TB SKUs unless the ZAM sleep floor is gated (2 TB = 0.19-0.94 W, so a 1 Wh reserve lasts 1-5 h). Proposed trigger: hibernate after N h of standby or at the reserve, whichever comes first. Impact 2.0 → 2.5, value 1.75. This ties to the PH1-Z gating vs resume question (r171).

- r174 B5 second pass: confidence 0.9 → 0.85. iSIM silicon is certified (2023), but there is no named consumer phone and ~0.8 M devices in 2024, mostly IoT (1GLOBAL, a biased source). Proposed: dual-format profiles (iSIM/eSIM) from the PSM TRE, plus an optional eUICC footprint for operators who refuse iSIM. Top 10 unchanged.

- r175 PH3+TH3 second pass: TS1 48 °C for >1 min contact is now grounded (UL brief); 43 °C long contact is still A. Proposed: the Ceraluminesium shell uses metal-class touch limits, because sapphire's high conductivity makes it feel like metal. That costs ~9-17 K of short-contact headroom versus plastic. The value is unchanged.

- r176: summary of r172-r175 (ST3 impact up, B5 confidence down, top 10 unchanged). The running list of Francis questions for r150-r175 is in round176/182-OPEN-QUESTIONS-R150-R175.md: 7 new, plus status updates on earlier ones. The r166 self-refresh floor now touches PH1-Z, ST3 and the floorplan's ZAM self-refresh figure.

- r177 ST1b second pass: area is now ~0.3-1 mm² on 06E, anchored on CAST LZ4-D (7 nm: 42.6 k gates + 549 kbit, ~3.9 GB/s/core). SRAM dominates; keep the history window private, not in Kache. This supports a yes on Q10. Value unchanged.

- r178 D4 second pass: the saving is grounded at ~3-6 % of panel luminance on a laptop field of view (peripheral-dimming threshold 0.39 %/deg, MDPI 2021). VR studies show 11-34 %, but only for wide fields. D4 stays a minor laptop opt-in. Hue is untouched, so it is Puretone-safe. Value unchanged.

- r179 R1: the 5G NSA tail is ~2x LTE (Xu 2020). Mechanism confirmed, no re-rank. Open: current SA/RRC_INACTIVE tail mW.

- r180 C1(+H4): Dynamo KVBM precedent means tiered KV placement is G. No re-rank. Proposed rule: write-through, reuse-gated, IGZO demote-not-refresh. Still blocked on a Kache bandwidth figure from Francis.

- r181 XB4: DNG colour keys cover RGBMCY; V1 α0 lists Hexa RAW as a Log profile, so the path needs per-channel curve metadata. No re-rank. Placement (IPU vs BionzXR) is still Francis's call.

- r182 PW3+PW4: corrected r125's "all app-triggered" claim with OPPO all-scenario and ROG Ally. PW3's predictive skin-budget split is still unshipped. No re-rank.

- r183 AUD3: Android haptic-in-audio channels (HAPTIC_A|B) ground the Klangkerne TDM haptic slot. No re-rank. Windows path unchecked.

- r184 P3: Intel NPU is already multi-context (temporal, A). The Linux 7.1 anti-DoS caps argue for hardware partitions. No re-rank.

- r185 H1: corrected "~3x below HBM" to ~2-2.5x vs HBM4 (A). The photonic I/O share is tiny, so the activation share is plausible. Still needs Francis: does 1.2 pJ/bit assume fine-grained rows? No re-rank.

- r186 RAS: R8 (row hammer) is not ~0 cost. JEDEC PRAC is ~10 % perf / ~18.5 % DRAM energy, i.e. ~35-40 W on ZAM docked (A). Proposed: base-die counters coupled with H1. Question for Francis: always-on or threshold-adaptive. No re-rank.

- r187 PW1: re-framed as dock-side dual-TB6 aggregation (V1 already requires a power-delivery dock). No re-rank. The input standard is still Francis's call.

- r188 B4: FiRa confirms 4ab layers on 4z (backward compatible), so U1's 4z-first rule is grounded. No re-rank.

- r189 DSP3: Sony BRAVIA XR lineage for the display-side scaler. No re-rank. Overlap with DS1/DS2 and the 2DKR overlay pipes is still open.

- r190 CAM1: Rx power assumption is conservative (0.93 pJ/b published), so ~51 mW. No re-rank. Atom package fit is still open.

- r191 A5: re-specified as ADM-style messaging into the HWTD director cores (policy in firmware), not a DLB copy. Proposed answer to Morning Q2: every family, in that form. No re-rank.

- r192 A7: Navion anchors the area/power (~2-5 mm2, mW-class on 06E). No re-rank. Reach still depends on headset makers.

- r193 CAM5: conf 0.7 -> 0.75 (CVPR 2026 UHD raw low-light video denoise on mobile). Rank unchanged. Q7 default (IPU fabric) strengthened.

- r194 C7: BEOL HZO at 22 nm (CEA-Leti VLSI 2026) supports the kept ferroelectric stack as a BEOL add-on for non-06E tiles. Q22 lean to HZO is strengthened. Framing kept (06E is already covered). No re-rank.

- r195 XB2: conf 0.6 -> 0.5, rank 52. The AV2 display-stream band is 64-89x beyond first AV2 HW. Q11 lean: iDP 1.0 + VDC-M, with AV2 later. AV2 as a media codec in V1 is unaffected.

- r196 H2: LPDDR6-PIM is still "nearly complete" (Jun 2026), with no release found. Conf held. Ship gated on JEDEC. No re-rank.

- r197 A4+PW2: conversion heat at 2 kW docked revised to ~525-675 W (central ~600 W). This is relevant for the floorplan thread's 2 kW VC-fin runs, which count tile power only. No re-rank.

- r198 P4: multi-vendor UCIe interop is proven at 16G (Mar 2026), so the partner port should be certified there and 48G is optional. No re-rank. Also from r197: the floorplan's 2 kW re-runs should include ~600 W of converter heat.

- r199 DSP1: DSI gap better grounded. Naming note (not a correction): VESA's real next eDP is 2.0 (Sep 2024); V1 has eDP 1.6 on the panel line and eDP 2.0 on the TB6 tunnel. Francis's call. No re-rank.

- r200 ST2: Phison AI-SSD concept (Nov 2026) keeps the ST2b driver option alive. ST2a is unchanged. No re-rank.

- r201 A1: DSA 2.0 / IAA 2.0 baseline; one shared DSA descriptor format with ST2a/ST4. No re-rank.

- r202 C3: no change. FOveros 2.0 external port would sit in the B6c top-edge photonic zone; no locked block moves.

- r203 D2: no change. Floorplan already sizes 2DKR decompress (4.5) + FBC enc/dec (0.6 mm2); residual is a format contract, no area change.

- r204 A8: no change; second pass finished (ranks 1-59). Third pass starts at rank 1 with fresh 2026 sources only where a verdict could move.

- r205 B1: ChkTag tag width 4 bits now grounded (LWN 1059658, Intel upstream patch). ZAM chipkill 112+16 fit holds if the granule is 16 B. No change to the floorplan.

- r206 TH2: sensor floor grounded (ISSCC 2026, 0.05 °C 3σ). Placement note: BJT-based sensor front ends can't sit on 2D-CFET 04A tiers; put them on 06E/14A-E dies or use MOS/resistor sensors on 04A.

- r207 MF4: eMRAM now reaches 8 nm (Samsung, Feb 2026) with a 5 nm cell shown (VLSI 2026). Q22 (MF4 host node) remains Francis's; no floorplan change.

- r208 AUD1: no change; 2 pJ/MAC stays A (no vendor publishes it), margin ≥28x.

- r209 TH1=T4: tile-tech T4 owner may want the Blackwell hotspot data point (107 vs ~68 °C, hidden BJT array). Suggest exposing the virtual hotspot to the OS.

- r210 ST4+ST5: OS precedent shipping (Panther Lake HW BitLocker). No change.

- r211 DBG1: new rule for the non-F3 time-sync fallback: re-measure offsets on every link recalibration (UCIe 3.0 runtime recal; same for photonic link retunes), with a sync-epoch stamp.

- r212 XB6: no change. Wi-Fi 8 P2P features (TXSPG/Co-CR) noted for Killer S1 timeframe.

- r213 A3+MF1: Intel BFF/bitfix filter (Diamond Rapids, 2027) = new precedent for aging management; still Xeon-only, so A3+MF1 client reach holds.

- r214: third pass on top 10 complete (round214/233). No re-rank. New proposed rules: BJT sensors off 04A, virtual hotspot exposed to OS, time-sync re-measure on recal, A3 agents manage HW error filters.

- r215 G1: L6 option narrowed to offline-capable SKUs (HAS corrections available over Internet). No area change on the S1 by default.

- r216 A2: real Panther Lake ships Intel ISH; A2 framed as its successor in the LP Island (extension, V1 doesn't name ISH). Rule: single signed firmware + HID-sensor interface.

- r217 A9: requirement for the display pipeline (2DKR/Druid): PSM indicator plane is blended after all OS planes, top of order. Needs the display owner's agreement.

- r218 TH4: proposed to apply ambient-masked fan control to the VC-fin dock fans first (low BPF, bigger gain); laptop figure unchanged.

- r219 P1: Battering RAM / WireTap (2025) ground P1's need. Note for Xeon: TDX integrity mode stops aliasing replay; same-address replay needs P1-style counters.

- r220 D1: re-ranked 16 -> 14 (conf 0.8) on the Intel IIDT 2.0 + BOE per-region refresh precedent. Top 10 unchanged.

- r221 AUD2: no change; the loudness gain needs a measurement on a NewGen chassis.

- r222 CAM3-4: Xperia 1 VIII (2026) still no S-Log3. No change.

- r223 PH1-Z: floorplan-relevant proposal: separate low-voltage sleep rail for ZAM periphery on the 06E base die (arrays stay powered, no gating).

- r224 ST3: Windows adaptive hibernate (Insider, Jul 2026) aligns with ST3. No change.

- r225 P2: Windows ESS has no NPU path (2026). Proposed P2 default: PSM-owned LPNPU match, signed result to VBS.

- r226 PH2: no change.

- r227 PH3+TH3: skin targets: 43 °C design (IEC 60601-1 basis) / 48 °C compliance (IEC 62368-1 TS1).

- r228 ST1b: DirectStorage 1.4 (Zstd + GACL) matches the kept Elementalist decoder set; relevant to the Intel graphics driver V2 thread (decoder exposed as the GPU decompression path).

- r229 D4: V1-grounded mechanism (XCD-LED zone backlight). Puretone requirement: dim RGB and MCY backlight zones by the same factor.

- r230 B5: no change; wording proposal "embedded SIM in the PSM, eSIM today, iSIM where supported".

- r231 R1 third pass: SA RRC_INACTIVE (Ericsson/Telia, 2021) shortens the tail to an operator-set timer; R1 window must follow the modem-reported timer. No re-rank. Still no 2026 SA mW tail figure.

- r232 C1(+H4): KV eviction at 20% keep still loses ~12.6% on RULER (arXiv 2609.03515), ~2% on LongBench. Eviction stays opt-in; HWTD disables it for retrieval-heavy contexts. No re-rank.

- r233 XB4: DNG plane cap of 4 verified (dng_sdk_limits.h). Proposed: Hexa RAW as a 6-colour CFA mosaic DNG; linear 6-plane export via Sony's own container. No re-rank. Summary r231-233 at round233/258.

- r234 PW3+PW4: shipping bypass is now load-reactive (OnePlus Jan 2026). PW3's novelty narrows to load forecast + shared skin budget. No re-rank.

- r235 B6=AUD3: Windows (GameInput v2.2, WASAPI endpoints) carries haptics as audio, like Android. Proposed: Klangkerne haptic slots as their own WASAPI endpoint. No re-rank.

- r236 P3: AMD XDNA (kernel 7.4 docs) still does mixed spatial (column) + temporal NPU scheduling. Proposed HWTD column quotas with time sharing inside. No re-rank. Summary r234-236 at round236/262.

- r237 H1: no published HBM4 pJ/bit as of late 2026; Samsung targets core-die (array) power, supporting H1. Open Q for Francis unchanged: does ZAM 1.2 pJ/bit assume fine-grained rows? No re-rank.

- r238 R1-R7: checked against Francis's Dec 16 reliability rule (no perf/efficiency/area cost; twins only at choke points). R8 row-hammer must be base-die counters with ~0 runtime cost (PRACtical precedent). Open for Francis: is the HWTD root a choke point (lockstep R5)? No re-rank.

- r239 PW1: no shipping two-input laptop; ASUS ROG Flux dock (Aug 2026) = lineage for dock power budget/Priority Mode. Reliability-rule compliant. No re-rank. Summary r237-239 at round239/266.

- r240 B4: 802.15.4ab D04 in SA ballot since Feb 2026; U1 silicon 4ab-ready to D04, ships 4z + FiRa. No re-rank.

- r241 PH1 RE-RANK (conf 0.8->0.7, rank 40 kept, top 10 unchanged): 5G modem DRX measured 22-35 mW (TU Dortmund CCNC 2025) vs assumed 6 mW. "~2.5 months standby" only holds for the Wi-Fi/LP tier; cellular-attached standby ~25-40 mW.

- r242 R2 (MLO): EMLSR switch delays <=256 µs + <=256 µs per standard; gaming budget safe. No re-rank. Summary r240-242 at round242/270.

- r243 DSP3: Sony's own May 2026 release backs per-primary RGB LED drive, not XR video upscaling (only B&H says that). Use "based on Sony BRAVIA per-primary RGB drive" as lineage. No re-rank.

- r244 CAM1: C-PHY v3.0 (75 Gbps short channel) supports 3 trios for the 55 Gbps worst case. No re-rank.

- r245 A5: UIPI = 1,360 cycles on SPR (xUI ASPLOS 2025). Proposed: HWTD queues terminate in director cores, xUI-style replies. No re-rank. Summary r243-245 at round245/274.

- r246 A7: Play For Dream Dream X (Jun 2026) = Snapdragon Reality Elite. A7 reach is tethered/PC-VR from Eventide devices. No re-rank.

- r247 CAM5: 4K30 night denoise measured at 12.9 ms, ~1.2 W (5 V x 244 mA, may be whole-device) on S25+ NPU. Power estimate in r138 is likely optimistic. No re-rank.

- r248 C7: HZO FeRAM endurance >10^10 (likely; CEA-Leti Nov 2026) covers 30-yr life (10^8-10^9 cuts). Needs 1.2 V local write boost on 04A. Q22 lean HZO unchanged. Summary r246-248 at round248/278.

- r249 H2: no LPDDR6-PIM JESD published through Dec 2026; JEDEC frames it for edge + data centre. Keep gated. No re-rank.

- r250 A4+PW2 OVERLAP: kept per-island regulators (<=2.4 V input, replaceable edge tiles) already cover the last step. A4 now = only the 48 V -> <=2.4 V input stage (no kept doc names it). r142/r197 ~1.4 V target superseded. No re-rank.

- r251 XB2: AV2 v1.0 final May 2026; no HW encoder; Q11 lean (iDP 1.0 + VDC-M) unchanged. No re-rank. Summary r249-251 at round251/282.

- r252 P4: 32G UCIe silicon single-vendor (Cadence, Feb 2026); keep 16 GT/s partner certification. No overlap with kept FOveros (UCIe-A comparator only). No re-rank.

- r253 DSP1: C-PHY v3.1 (Dec 2025) supports CSI-2 + DSI-2; shared CAM1/DSP1 PHY holds, display in standard mode. No re-rank.

- r254 ST2: mainline Linux won't carry NVMe Computational Programs without consensus; ST2b = Intel/Windows driver option. No re-rank. Summary r252-254 at round254/286.

- r255 A1: Diamond Rapids = 2 QAT/DSA/IAA complexes per Fabric Hub tile; A1 home refines to Xeon I/O tile. No re-rank. Third pass complete over all 59 items.

- r256 THIRD PASS COMPLETE (round256/289). Re-ranks: D1 0.75->0.8, PH1 0.8->0.7; top 10 unchanged. OVERLAPS with Francis's Dec 16 decisions: A4+PW2 (kept regulators), R1-R7 (kept ECC/scrub covers R3/R7; kept DICE latches at HWTD director answer R5 -> propose withdrawing lockstep), A3+MF1 (kept ageing monitors), TH1/TH2 (kept Island Sense Mesh + HWTD thermal), PH1-Z (kept 06E-M ZAM power-down), PH3+TH3 (kept op range), C7, P1/P2 (area -> Francis).
- NEXT BLOCK (proposed, starting r257): "kept-decision reconciliation". One round per ~5 items in rank order: re-word each item as an extension of the kept decision it touches, strip parts now covered, and re-score only where scope shrank (documented). Output a single RECONCILED-LIST.md at the end. A fourth evidence pass is not useful.

- r257 reconcile 1-5: no re-scores. TH1/TH2 = thermal uses of kept Island Sense Mesh; MF4 medium -> Q22 NVM (not MRAM); B1 must state ECC trade vs kept soft-error ECC. RECONCILED-LIST.md started.

- r258 reconcile 6-10: no re-scores. A3+MF1 rides kept ageing monitors (idle-only tests); PW5 brownout via kept regulators; DBG1 = chip-wide epoch extending Elementalist GPU stamps; ST4+ST5 = area -> Francis Q.

- r259 reconcile 11-15: no re-scores. D1 rides kept display-tile XeLL scheduler (power side); A9 on kept display-tile overlay planes; A2 platform sensors distinct from Island Sense Mesh.

- r260: PH1-Z (ZAM sleep refresh) mostly covered by Francis's kept 06E-M long-retention + active power-down (FRANCIS-DECISIONS l.24). Remaining TCSR + 06E periphery-floor gating is a note for the ZAM V2 topic; re-scored to rank 29. P1 memory integrity/anti-replay needs area -> Francis question under the zero-cost security rule.

- r261: no re-scores. Francis questions under the zero-cost security rule now: P1, P2, ST4+ST5. ST1b = kept Elementalist decompressor IP reused on Druid-only SKUs.

- r262: no re-scores. "Uses PSM area, Francis question" list is now P1, P2, ST4+ST5, B5.

- r263: no re-scores. PW3+PW4 grouped with A4+PW2 (platform power upstream of kept regulators).

- r264: R1-R7 mostly covered by kept reliability decisions; re-scored to rank 47 (remaining: poison containment, chipkill-class ZAM ECC). R5 lockstep withdrawal question now cites kept spare director cores. PW1 joins the platform-power group.

- r265: no re-scores. CAM1 camera PHY (C-PHY) is absent from the approved 14A-E PHY roster -> Francis question under the node lock.

- r266: no re-scores. C7 (HZO NV flops on 04A/14A-E) is a post-lock node change: 04A RELIABILITY.md l.82 states NV flops are 06E-only -> Francis question.

- r267: no re-scores. CAM1 + DSP1 = one Francis question (MIPI C-PHY on 14A-E). Platform-power group = A4+PW2, PW1, PW3+PW4.

- r268: RECONCILIATION COMPLETE. 2 re-scores (PH1-Z rank 29, R1-R7 rank 47); top 10 unchanged. Francis question list in round268/301-RECONCILE-final.md (5 groups). Next block: consolidated FRANCIS-QUESTIONS.md, then a freshness pass on the top 10.

- r269: FRANCIS-QUESTIONS.md written (top-level file in missing-tiles/): 5 grouped questions with options + proposed picks, and pointers to round37/47, round149/154, round176/182 lists. Ready to turn into decision cards if the coordinator wants.

- r270: freshness pass started (top 10, one per round). B1: nothing newer than Apr 2026; unchanged.

- r271: TH2 freshness: nothing newer than ISSCC 2026 sensor; unchanged.

- r272: MF4 freshness: nothing newer than the Nov 2026 CEA-Leti HZO deck; unchanged.

- r273: AUD1 freshness: unchanged; framing note that Windows Voice Clarity/Voice Focus (CPU) become clients of AUD1's GNA path.

- r274: TH1 freshness: nothing newer; unchanged.

- r275: ST4 freshness: hardware-accelerated BitLocker shipped in Win 11 25H2 (Dec 2025); OS-path risk closed; unchanged at 0.9.

- r276: DBG1 freshness: MIPI Debug Over UCIe (in development, v1.0 expected 2026) = standard trace framing for UCIe-attached tiles; DBG1's global timestamp stays its own addition. Unchanged.

- r277: XB6 freshness: still 42 ms best shipping Wi-Fi audio (vivo, Jul 2026); unchanged.

- r278: A3+MF1 freshness: unchanged; new supporting source arXiv 2508.01786 (Stanford/Google, 10x test escapes).

- r279: FRESHNESS PASS (top 10) COMPLETE: no re-scores, top 10 unchanged. Summary round279/312-FRESH-SUMMARY.md. Next block: freshness pass on ranks 11-20.

- r280: freshness pass ranks 11-20 started. G1: u-blox F11 (Jul 2026, ~7 mW, Selective L5) as supporting source; unchanged.

- r281: A2 freshness: unchanged (Core Series 3 ISH has I3C; Linux ISH firmware on Dell/HP Panther Lake).

- r282: A9 freshness: nothing newer than Mar 2026; unchanged.

- r283: D1 freshness: XPS 14 + LG 1-120 Hz = 43 h browsing (Apr 2026) as supporting data; unchanged.

- r284: TH4 freshness: three newly cited patents (tonality avoidance etc.); unchanged.

- r285: P1 unchanged. Caliptra 2.1 OCP L.O.C.K. (Oct 2025) = open precedent for ST4+ST5 storage keys + attested crypto-erase.

- r286: AUD2 freshness: nothing new; unchanged.

- r287: C10 freshness: GenX320 still current (2026 briefs); unchanged.

- r288: CAM3-4 freshness: nothing beyond r169's S26 Ultra/Android 16 APV; unchanged.

- r289: FRESHNESS PASS ranks 11-20 COMPLETE, no re-scores. ST3: Microsoft adaptive hibernate shipping (Nov 2026 blog); suggest wording "hibernate energy reserve". Next: ranks 21-30.

- r290: freshness pass ranks 21-30 started. P2: Nov 2026 Hello update is UX only; unchanged.

- r291: PH2 freshness: Samsung UFS 5.0 mass production Q4 2026; unchanged.

- r292: PH3+TH3 freshness: new prior-art patents; sharpens the Ceraluminesium touch-limit question (activity-aware limit is the main lever on sapphire). Unchanged.
- r293: ST1b unchanged (rank 24). DS 1.4 + GACL 1.2 final Dec 1 2026; kept Elementalist decoder already covers BC7.
- r294: D4 unchanged (rank 25). New precedent: Intel SmartHDR on Panther Lake vPro (~20% panel power, global per-frame luma -> TCON). Not in V1/kept docs; possible zero-area companion for Francis.
- r295: B5 unchanged (rank 26). No new iSIM phone/laptop; GSMA eSIM data same as r230.
- r296: C9=W1 (Wi-Fi 8 on Killer S1) DROPPED as already kept: approved 14A-E roster S1 (tech-roster.md l.117, README l.470). Also covers tile-tech W1 (W2-W4 not covered). Ranks 28+ shift up one; top 10 unchanged.
- r297: R1 unchanged (now rank 27). Rel-19 LP-WUS complements it; whether S1 gets an LP-WUS receiver is a possible Francis radio question.
- r298: PH1-Z unchanged (rank 28), re-framed: extend kept Heat-Aware Refresh Ladder (IGZO, FRANCIS-DECISIONS l.82) to ZAM self-refresh + gate 06E periphery floor.
- r299: C1 unchanged (rank 29). Software tiering precedent (Dynamo, LMCache); placement engine must respect kept Heat-Aware Refresh Ladder for dirty KV pages.
- r300: XB4 unchanged. Ranks 21-30 freshness done (C9 dropped as kept, PH1-Z re-framed). HANDOFF merge line now marks C9 as kept.
- r301: kept sweep ranks 31-58: no drops; A8 cost 4.0->2.0 (14A-E roster P8 Ethernet PHYs kept on I/O); C4 CXL 3.0 PHY kept, pooling protocol remains.
- r302: kept sweep ranks 1-20 clean. Whole-list kept sweep complete: C9 dropped, PH1-Z re-framed, A8 re-scored, C4 partial; top 10 unchanged.
- r303: FLAG: Francis's "external DRAM up to 2 TB on every SKU" (Dec 16 23:15 PH) widens ST3's reach (hibernate reserve for TB-memory SKUs). Reach 3->4 would put ST3 at rank 10 (PW5+PH5 to 11). Not applied; your call. Memory V2 NOTES.md now lists missing-tiles C5 as a candidate.
- r304: XB1 unchanged (rank 31); v2-docs unchanged since e408aaa.
- r305: PW3+PW4 unchanged (rank 32); v2-docs unchanged since e408aaa.
- r306: B6=AUD3 unchanged (rank 33); v2-docs unchanged since e408aaa.
- r307: P3 unchanged (rank 34); AMD XDNA column partitions are precedent; v2-docs unchanged.
- r308: H1 unchanged (rank 35); refinement: per-request row-grain mode so AI streams keep full rows (RoMe, arXiv 2512.01541).
- r309: PW1 unchanged (rank 36); v2-docs unchanged.
- r310: B4 unchanged (rank 37); not on 14A-E roster; v2-docs unchanged.
- r311: PH1 unchanged (rank 38). Possible Francis radio question: LP-WUS receiver on the Killer S1 (helps R1 + PH1).
- r312: R2 unchanged. A8 impact 1.7->1.0: tech-roster S4 10GbE on I/O is kept (missed in r301). S5 6G-ready front end kept as wording (cf. withdrawn X6).
- r313: DSP3 unchanged. Full 14A-E roster read: no new overlaps beyond C9/A8; A2 partly touched (GNA ADC, proposed). Ranks 31-40 done.
- r314: full read of FRANCIS-DECISIONS.md: no changes; MF4 could log replaceable-tile swaps (note only).
- r315: 06E + 04A decision logs read in full: no changes.
- r316: security docs read: no duplicates of our area-security rows; FOveros link encryption adjacent to P1 (share PSM keys if both taken).
- r317: Elementalist kept read: D2 impact 0.3->0.2; A7 and ST1b supported. Top 10 unchanged.
- r318: SWEEP COMPLETE, see round318/354-SWEEP-COMPLETE.md (one table of every change r296-r317). Top 10 unchanged.
- r319: CAM1 unchanged; CSI-2 v4.2 event-sensing payloads (likely) -> C10 can share the CAM1 PHY; add to node-lock Q 4a.
- r320: C5 freshness: SK hynix + Samsung aHBM base-die MAC/PE roadmaps ground C5; heat caps stack height; aHBM base-die telemetry/aging sensors = 'based on' line for HWTD sensors. No re-score.
- r321: A5 freshness: no V2 DLB decision; DLB current on Xeon 6; fold into director cores as a mode (TD tile area/power trade-off). No re-score.
- r322: A7 freshness: no V2 pose source for kept late-warp; Snapdragon Reality Elite (Jun 2026) reference; share always-on sensor path. No re-score.
- r323: CAM5 freshness: AI-ISP precedent (Chips&Media/Visionary.ai CES 2026) favours IPU placement over LPNPU. No re-score.
- r324: R1-R7 freshness: poison + chipkill ZAM still the only new parts; HBM strong-ECC precedent; frame as fast-path detect / slow-path correct. No re-score.
- r325: C7 freshness: 06E-only NV flops leave 04A/14A-E gap; eMRAM at 8/5 nm (Samsung 2026) grounds a 14A-E MRAM vault; nodes stay locked. No re-score.
- r326: C4 freshness: kept 64G PHY covers CXL 3.0; CXL 4.0 = roster change. v2-docs new commit be33821 (Elementalist SKU pass, E1070/E1060 names) - no tile impact; watch base now be33821. No re-score.
- r327: H2 freshness: LPDDR6-PIM still nearing completion; no re-score. v2-docs 4317751 Elementalist V2 LOCKED (GPU only); watch base now 4317751.
- r328: A4+PW2 freshness: names the kept regulators' 'higher-voltage rail'; 2026 GaN chains ground it; 2 kW-only payoff. v2-docs f6a274c Elementalist hero line; watch base now f6a274c. No re-score.
- r329: XB2 freshness: AV2 released, decoders only, no HW encoder IP. v2-docs 10 CPU-core V2 note commits to b0c9d49 (no tile decisions); watch base now b0c9d49. No re-score.
- r330: P4 freshness: UCIe 4.0 released Nov 12 2026 (memory chiplets); no re-score. v2-docs feab9f1 Lunar Eclipse P7-P10; watch base now feab9f1.
- r331: coordinator message SENT (18:47Z)
- r331: STOPPED at coordinator's request (18:47Z, Francis awake). DSP1 pass not written. Final state = HANDOFF.md; ranks 1-52 freshness-passed.
