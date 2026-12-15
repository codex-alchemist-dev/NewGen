# Morning brief APPENDIX: full detail behind the one-page brief (overnight research, Dec 15-16)

Product research, not V2 and not page work. **Every item below is proposed. Nothing is decided; Francis decides.** Full files are in `/mnt/project-files/research-overnight/missing-tiles/` and on branch `claude/project-thread-5llci9` under `research/overnight/missing-tiles/`.

**V1 already covers more than it first looks.** The 107 SKU pages list QAT, DSA, IAA, DLB, TDX, SGX, RDT and UPI on Xeon, and TME-MK, AMT, CET and Key Locker everywhere. None of these is re-proposed.

## Top proposals
1. **Proposed: on-package power delivery (A4).** 2 kW is ~2,400 A of core current. Feeding it at 48 V needs ~84 balls instead of ~5,000. The cost is +2.8 °C at 2 kW from conversion loss. Schedule-aware regulators could add +2.5-8 % V8 burst clock.
2. **Proposed: memory tagging in the ECC bits (B1).** 0.66 mm², no capacity cost (AmpereOne precedent). Async ~1-2 % cost, sync −7.6 %.
3. **Proposed: LLM context engine on the Kache gain-cell tiers (C1).** 8B at 128k goes from 289 to 1,240 tok/s. A 70B model's 128k INT4 context fits every 2 GB+ Kache.
4. **Proposed: post-quantum crypto engine in the PSM (C2).** 0.4 mm². The case is side-channel-safe keys and PQ secure boot, not throughput.
5. **Proposed: sensor hub with a micro-NPU for Atom (A2).** Estimated +20-54 % phone standby.
6. **Proposed: silicon lifecycle monitors (A3).** 3-5 % young-part margin in every family; healthiest-octet V8 picking (+3.7 %) on Xeon.
7. **Proposed, new from the horizon scan: ZAM row-grain activation (H1).** Precedent is AMD US 12,763,111 B2. Patent verified on Google Patents. Est. 6-10 W saved at V1 ZAM rates and ~36 W at the 2 kW input, for ~1-2 % of each ZAM logic base die (round 4).

## Fit on the locked X9 layout (B6c)
- **Proposed placements:** all four candidates that need their own silicon fit the existing slack with no size change and no locked block moved. C3 photonic external I/O goes on the right edge, C8 CGRA on the left edge, A1 accelerator home tile ×2 under CPUs 2/3, and A7 XR vision in the west hub.
- **Thermals:** 2 kW with everything added on top peaks at 101.1 °C, under the 105 °C limit. Held at 2 kW, the peak is 90.7 °C, but CPU+GPU get 11-16 % fewer watts.
- **Francis's call:** the C1 logic would sit in the Kache tier stack, because Kache must not grow under the B3 rule.

## Per family (from SKU data)
- **Proposed:** phones (Atom, Atom Ultra) gain the most at almost no area, with 18 of 26 candidates.
- Core i500 has no NPU, ZAM or E1080, so 6 candidates drop out there.
- Only Xeon needs new tiles (C3, C8, A1).

## Horizon 2028-2032 (proposed additions)
- **H1** ZAM row-grain activation.
- **H2** per-bank PIM for LPDDR6X/DDR6 families (Samsung LPDDR5X-PIM, 8× internal bandwidth).
- **H3** Kache window as HNPU scratchpad (AMD application).
- **H4** decode lane inside C1 (Groq 3 LPX-style).
- **H5** DCIM micro-NPU for A2 (VLSI 2026).
- 11 other horizon items were already covered by V1 or V2, so they are not proposed.

## Inventive pushes after the loops (proposed)
- 8 of 9 hold. Push 2 is re-scoped: IGZO refresh is only ~mW, so "decay" saves little. It becomes multi-level INT4 KV by importance.
- **Strongest:** burst-scheduled power, beam-raced pose (a 1-2 kHz IMU is enough), tags inline in Kache lines, and dark-lane photonics.

Source status for every cited patent and paper: `SOURCES-VERIFICATION.md`. Unverified items are marked, and no proposal rests on one alone.

## Competitor blocks and I/O (round 5, proposed)
- **Covered by V1:** NVLink-C2C-style coherence inside the package (V1 has hardware coherency across all tiles over FOveros 2.0, which is far wider) and USB4 v2 (TB6 is built on it).
- **Gaps, with proposals:**
  - Sensor hub (already A2).
  - CXL. **Proposed:** CXL 3.2 on the existing PCIe 6.0 lanes everywhere, CXL 4.0 at 128 GT/s on Xeon.
- **Partial, small additions proposed:**
  - P1, a memory protection engine for the PSM with integrity and anti-replay, Secure Enclave-style.
  - P2, a secure biometric mode on LPNPU.
  - P3, HNPU spatial partitions scheduled by the HWTD, XDNA-style.
- **Francis's call:** P4, a UCIe protocol port for partner chiplets, only over FOveros photonics, because an electrical UCIe PHY would break the all-photonic rule.

## Xeon at datacenter scale + RAS (round 6, proposed)
- **Framing:** X9 is a workstation laptop part, so this asks what the Xeon-only candidates buy if X9 is deployed at scale. X9's edge is 31 GB/s of memory bandwidth per watt, against 1.7 (Xeon 6980P) and 2.7 (EPYC Venice).
- **Proposed order for the Xeon-only candidates: C4 > A1 > C3 > C8.**
  - C4 (CXL): Diamond Rapids ships CXL 3.0 on all 128 lanes, so CXL is a visible gap.
  - A1: 2 complexes on X9, sized by ZAM bandwidth.
  - C3: 3.9× Diamond Rapids' whole I/O lane budget, dock-only.
  - C8: needs a compiler story.
- **RAS:** V1 has inline ECC everywhere and Run Sure (machine-check recovery, mirroring, rank sparing) on Xeon. **Proposed:**
  - R2 data poisoning in FOveros flits and Kache lines.
  - R3 patrol scrub (~0.2 mW).
  - R4 chipkill-class symbol ECC with ZAM repair and spare TSVs.
  - R5 lockstep HWTD root director.
  - R6 FOveros CRC, retry and dark-lane sparing.
  - R7 Kache SRAM/IGZO ECC.
  - R1 MCA recovery on Core Ultra.

## Open questions for Francis
1. Should C1's logic go into the Kache tiers (footprint unchanged)?
2. DLB inside the HWTD for every family, or Xeon only as in V1?
3. Do any of the three Xeon-only new tiles (C3, C8, A1) belong in the product at all?
4. A UCIe port for partner chiplets (P4) over FOveros, or none?
5. Should ZAM stacks carry a spare die for sparing, at a 1/N capacity cost?

## Atom / phone lens (round 7, proposed)
- PH1 Connected Standby phone-tier budget (extends V1's Connected Standby; "Doze" withdrawn): ~19 mW → ~10 mW with PASR + MRAM retention (~41 → ~76 days on 18.5 Wh).
- PH2 instant verified cold/update boot (V1 Connected Standby already = "zero boot delay"): ~262 ms → ~59 ms. Memory training, not crypto, is the bottleneck.
- PH3 predictive skin throttle: 10 W lasts ~6 min before the ~45 °C skin limit; ramp to ~5 W smoothly.
- PH4 chassis ≤3.3 K/W to hold V1's Balanced 6 W in a passive phone.
- PH5 µs current-limit loop against brownout.
- Correction: the round-3 A2 "+20-54 % standby" is withdrawn, because it used the display-on floor.
- Detail: round7/16-ATOM-PHONE-LENS.md.

## Round 8: phone-flagship camera, display, audio (round8/17-PHONE-FLAGSHIP-CAMERA-DISPLAY-AUDIO.md)
- Reference phones (checked live): iPhone 17 Pro (3× 48 MP, ProRes RAW, Apple Log 2, Genlock, 4 mics), Galaxy S26 Ultra (200 MP, APV, 1–120 Hz, Privacy Display), Find X9 Pro (200 MP tele, 4K120).
- CAM1 native multi-sensor ports on the IPU (~55 Gbps, 3 C-PHY trios, ~82 mW Rx, A). CAM2 genlock/timecode shared with Klangkerne. CAM3 S-Log3 preset. CAM4 APV in BionzXR. CAM5 per-pixel night-video denoise, 10–25 TOPS at 4K60.
- DSP2 WITHDRAWN: V1 Thread Director page already has "Refresh On Demand" below the 1 Hz floor "to zero". DSP1 one-lane "iDP Lite" demoted to low priority (~35 mW active saving, pins). DSP3 display-pipe scaler/colour.
- AUD1 named capture path (beamform → GNA → ambisonic, timestamped). AUD2 speaker protection. AUD3 audio-haptic engine.
- Covered by V1: Dual Capture (BionzXR multi-camera), ProRes RAW / Dolby Vision, voice isolation (GNA), LC3/LDAC (Killer S1).
- Standby correction: "Doze" withdrawn; PH1 = phone-tier budget inside V1's Connected Standby; A2 = sensor front-end feeding GNA; PH2 = cold/update boots only.

## Round 9: wireless vs Killer S1 (round9/18-WIRELESS-VS-KILLER-S1.md)
- V1 zero hits: UWB, NTN, 6G, Wi-Fi 8, Thread/Matter, 11bf, GNSS, eSIM, NFC, Channel Sounding.
- G1 dual-freq GNSS (~15 mW continuous, ~1.5 mW batched via A2). N1 NR-NTN Rel-19 (LEO Doppler ±40–50 kHz, FSPL 154–162 dB, PC3 23 dBm → messaging/low-rate). U1 UWB 802.15.4ab (+18 to +30 dB, ~0.5–5 mW ranging; sensing extends SONAR). T1 Thread 1.4 on S1's 2.4 GHz FE (~0.2 mm²). F1 NFC + SE in PSM. iSIM in PSM.
- W1 Wi-Fi 8 UHR = MAC/baseband rev, fits Killer (ratification Sept 2028). X6 6G = horizon (Rel-21 first normative spec). Channel Sounding covered by V1's BT 6.2 version; 11bf ≈ SONAR.
- Round-8 V1 re-check: DSP2 WITHDRAWN (V1 "Refresh On Demand" below 1 Hz); every other round-8 item confirmed absent from V1.

## Round 10: storage and memory-adjacent (round10/19-STORAGE-AND-MEMORY-ADJACENT.md)
- V1 covers UFS 5.0 (~7 GB/s), NVMe 3.0 ×2 (~24 GB/s), VMD RAID, DirectStorage 2.0 4-tier walk, Pluton BitLocker keys, TME-MK. Zero V1 hits: decompression stage, computational storage, persistent memory, Opal/SED, sanitize/crypto-erase, inline storage crypto.
- ST1 inline GDeflate/Zstd/LZ4 decoder cores on the storage DMA path (X9 96 GB/s out ~0.8 W vs ~7.7 W GPU shader; ~0.6–4 mm²). ST2 NVMe Computational Programs + near-storage filter (−90 % staging writes at 10 % selectivity). ST3 battery-backed persistence domain (Atom 48 GB 21 J; X9 64 GB dirty 80 J; full 2 TB 0.71 Wh). ST4 inline AES-XTS storage engine keyed from PSM. ST5 crypto-erase <1 ms + NVMe Sanitize.
- PH2 now uses UFS 5.0's standard inline hashing (JEDEC).
