# Morning brief: tiles Eventide may be missing (overnight, Dec 15-16)

Product research, not V2 or pages. **Every item is proposed; Francis decides.** Full detail is in `MORNING-BRIEF-APPENDIX.md`; source status is in `SOURCES-VERIFICATION.md`. Branch: `claude/project-thread-5llci9`, `research/overnight/missing-tiles/`.

**V1 covers more than it first looks.** The 107 SKU pages already list QAT/DSA/IAA/DLB/TDX/SGX/UPI on Xeon and TME-MK/AMT/CET/Key Locker everywhere, so none of these is re-proposed.

## Top proposals
1. **On-package power delivery (A4):** 2 kW ≈ 2,400 A. At 48 V that needs ~84 balls instead of ~5,000. Costs +2.8 °C at 2 kW; enables +2.5-8 % V8 burst clock.
2. **Memory tagging in the ECC bits (B1):** 0.66 mm², zero capacity cost (AmpereOne, verified).
3. **LLM context engine on Kache gain-cell tiers (C1):** 8B @128k goes from 289 to 1,240 tok/s. A 70B 128k INT4 context fits 2 GB+ Kache.
4. **ZAM row-grain activation (H1):** AMD patent verified. Saves ~6-10 W at V1 rates and ~36 W at 2 kW, for ~1-2 % of the ZAM base die.
5. **PQC engine in the PSM (C2):** 0.4 mm². The case is side-channel safety and PQ boot.
6. **Phone-tier budget for V1's Connected Standby (PH1) + sensor front-end feeding GNA (A2):** ~19 → ~10 mW on Atom (~41 → ~76 days on 18.5 Wh). Extends V1's Connected Standby; not a new state.
7. **Silicon lifecycle monitors (A3):** 3-5 % young-part margin in every family; healthiest-octet V8 on Xeon.

## Fit and families
- **Locked X9 (B6c):** all 4 new tiles fit the existing slack with no size change. At 2 kW the peak is 101 °C added on top, or 91 °C held to the budget, which costs CPU+GPU 11-16 % of their watts.
- **Families:** phones gain 18 of 26 candidates at almost no area. Core i500 (no NPU, no ZAM) loses 6. Only Xeon needs new tiles.

## Rounds 5-10 in one line each
- **Competitors / I/O:** CXL is a real gap (CXL 3.2 on PCIe 6.0; CXL 4.0 on Xeon). USB4 v2 and on-package coherence are covered. Small adds: PSM memory integrity, secure biometric mode, HNPU partitions.
- **Xeon at scale:** proposed order C4 > A1 > C3 > C8. X9's edge is ~31 GB/s per W of memory bandwidth vs 1.7-2.7 for server parts.
- **RAS:** add data poisoning, patrol scrub, chipkill-class ZAM ECC, a lockstep HWTD root, FOveros CRC/retry/lane sparing, and Kache ECC.
- **Phone camera/display/audio (round 8):** V1's IPU ingests sensors over "native USB-C / Thunderbolt", so the biggest add is in-chassis multi-sensor ports (CAM1, ~55 Gbps for 4 streams). Display is covered (V1 "Refresh On Demand" below 1 Hz; DSP2 withdrawn). Small adds: genlock, S-Log3 preset, APV codec, per-pixel night-video denoise, speaker protection, haptics. Audio is mostly covered by GNA + Klangkerne.
- **Wireless (round 9):** V1's Killer S1 has no positioning at all: no GNSS, UWB, NTN satellite, Thread or NFC. Proposed: GNSS (G1, also needed for satellite N1), UWB 802.15.4ab (U1, its sensing extends SONAR), Thread (T1), NFC + iSIM in the PSM. ~3–4 mm² of 14A-E. Wi-Fi 8 fits Killer; 6G is horizon only.
- **Storage (round 10):** V1's DirectStorage 2.0 has no decompression stage. Proposed: inline decompression cores in the storage path (ST1; ~0.8 W fixed-function vs ~7.7 W of GPU shader at X9 rates), inline storage crypto + one-command crypto-erase in the PSM (ST4/5), near-storage filter (ST2), and a battery-backed persistence domain (ST3, ~1 Wh hidden reserve).
- **Phones:** instant verified cold/update boot ~262 → ~59 ms (memory training is the bottleneck, not crypto). Predictive skin throttle: 10 W lasts ~6 min at a 45 °C skin. Brownout current limit.

## Correction made overnight
A2's earlier "+20-54 % standby" used V1's display-on floor, so it is withdrawn and replaced by the PH1 figures above. "Doze" withdrawn: V1 already has Connected Standby (Darkmont page) and GNA sensor-stream classification.

## Questions for Francis
1. Should C1's logic go in the Kache tier stack (the B3 rule keeps Kache's footprint fixed)?
2. DLB inside the HWTD for every family, or Xeon only as in V1?
3. Do the Xeon-only new tiles (C3, C8, A1) belong in the product?
4. A UCIe partner-chiplet port over FOveros, or none?
5. A spare ZAM die per stack, at a 1/N capacity cost?
6. A phone chassis target of ≤3.3 K/W (e.g. a Ceraluminesium back) to hold Balanced 6 W passively?
7. Night-video denoise: grow the IPU's own neural fabric, or stream through the LPNPU?
8. Claim Wi-Fi 8 (standard 2028) and "6G-ready" (first spec Rel-21), or keep V1's Wi-Fi 7 / 5G-Advanced?
9. Battery-backed persistence (ST3): hide ~1 Wh below 0 % so memory survives power loss?
