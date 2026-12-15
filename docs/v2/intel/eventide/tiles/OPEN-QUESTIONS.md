# Eventide V2 tiles and audio: open questions for the coordinator

## Rulings received (coordinator, Dec 15)
- Q1 A, Q3 A, Q4 A, Q5 A, Q6 A, Q13 B (Pluton renamed; Microsoft is not a NewGen member).
- Q4: 42 TB/s peak is a burst (about 403 W at 1.2 pJ/bit); sustained about 20 TB/s (about 192 W).
- Q12 (Need Technologies name): with Francis.
- Fixes go into the docs as proposed page fixes (display 16K raw rate, IPU eSRAM).

## Proposed, awaiting Francis (not applied to the V1 canon)
- Q2 IPU 06E: kept decision, stands.
- Q7 HNPU FP16: V1 headline 64 and table 48 stay as the record. Proposed: 48, about 1.4x INT4, LLM weights from ZAM. Awaiting Francis.
- Q8 BionzXR 18 W: keep until a thermal run. Awaiting Francis.
- Q9 "first AV2 encode" on BionzXR only. Awaiting Francis.
- Q10 GNA history: V1 line "Meteor Lake (2023) GNA 3.5" stays as the record. Proposed change awaits Francis.
- Q15 transducer handshake on Killer S1. Awaiting Francis.
- Q16 125 dB as design target. Awaiting Francis.
- Q17 Dolby Vision 2 "enhanced" claim: awaiting Dolby confirmation and Francis.
- Q21 IPU 1 GB eSRAM: V1 canon stays as the record. Proposed move of LUTs and models to ZAM awaits Francis.

## Still open
- Q11 LC3: V1 error kept. LC3 is the LE Audio codec from Bluetooth 5.2, not 6.2.
- Q12 Need Technologies name (with Francis).
- Q22 AP total die area (needed to recompute the BionzXR 3.2% share).

## Proposed page fixes (awaiting Francis)
- Display: raw 16K@1200 Hz 96-bit = 18.1 Tbps (not 4.7); PCIe 6.0 x16 is ~128 GB/s per direction; state the VRV2 compression ratio needed (about 23x for the 786 Gbps fabric as V1 states it, to be recomputed on the photonic fabric).
- IPU: drop the 1 GB eSRAM line; LUTs and models in ZAM.
- Sonoral: fix the "22 ray-steps" fetch line (about 0.9 steps at 9 ns; use 8 ns Kache Kore).
- Klangkerne: ITD readout to match head radius 0.0875 m (about 381 µs at 45°), or change the radius.
- PSM: rename Pluton to a platform root of trust; drop FIPS/EAL claims until certified.

## Original question list

Each question has options and my pick. Answer with the number and the choice (for example "Q3 B"). Picks are my default if you say nothing.

## Decisions needed

Q1. Photonic fabric vs PCIe 6.0 inside the package (Display, I/O, PSM).
- A: All tile-to-tile data photonic (kept). External ports stay electrical at the package edge (TB6, PCIe to cards, USB, Ethernet, display connectors).
- B: Keep PCIe 6.0 as the internal display and I/O fabric.
- Pick: A. The V1 Display page and I/O page both name PCIe 6.0 as the internal fabric, so both need rewording.

Q2. IPU node.
- A: 06E beside BionzXR (kept). V1 says 14A-E.
- B: 14A-E as V1.
- Pick: A. Also, move the IPU's "1 GB eSRAM" (V1) to ZAM, since 1 GB of SRAM does not fit a 06E tile (see Q21).

Q3. SoRT die count.
- A: 4 SoRT dies, one cluster each. Core 500 powers 1 die, Laptop 2, Xeon 500 4. Unused dies are gated.
- B: One SoRT die with 1, 2 or 4 clusters (V1 layout).
- Pick: A. It matches the kept 4 dies and the V1 tier table (×1 / ×2 / ×4) with the same total.

Q4. ZAM bandwidth and power at X9.
- Numbers: 42 TB/s peak over 8 stacks is about 5.25 TB/s per stack. At 1.2 pJ/bit, 42 TB/s is about 403 W. The floorplan note's 20 TB/s is 192 W.
- A: Keep 42 TB/s as the peak, state a sustained figure (about 20 TB/s, 192 W) and label 42 TB/s as burst.
- B: Keep 42 TB/s sustained and accept a ~400 W memory term in the thermal model.
- C: Drop to 2–3 TB/s per stack (V1 base figure), about 16–24 TB/s total.
- Pick: A. It keeps the kept 42 TB/s and gives a physics-safe sustained number.

Q5. DDR-family controller.
- A: One multi-standard controller on every SKU (DDR5, LPDDR5X, CAMM2, DDR6, LPDDR6X), populated per SKU (kept).
- B: V1: the third controller on higher SKUs only.
- Pick: A. Confirm, since V1 pages say "higher SKUs only" in three places.

Q6. Display 96-bit transport and the 16K math.
- V1 says 96-bit RGB+MCY and also 32+32+32+16+16 (=128 bits). Its 16K@1200 Hz raw rate is 4.7 Tbps, but the math gives 18.1 Tbps.
- A: 96 bits = six primaries at 16 bits each (R, G, B, M, C, Y). Raw 16K@1200 Hz = 18.1 Tbps. Needs VRV2 compression of about 23x to fit the fabric.
- B: Keep 128-bit transport and drop the "96-bit" label.
- Pick: A. It matches the 6-primary model used by CRT-VR and XCD-LED.

Q7. HNPU headline numbers.
- Headline says 64 TOPS FP16; table says 48. INT2 vs INT4 is 256 vs 180 (1.4x), not 4x in the text. The page says 7B–13B LLMs run in real time from 32 MB of SRAM.
- Pick: 48 TOPS FP16, "about 1.4x INT4", and LLM weights streamed from ZAM with the token rate left as a simulation target.

Q8. BionzXR power at 35 mm2.
- 18 W over 35 mm2 is 0.51 W/mm2 (was 0.43 at 42 mm2). Also the "3.2% of AP die" needs the AP area.
- A: Keep 18 W until a thermal run exists. Give me the AP die area so I can recompute the %.
- Pick: A.

Q9. Who owns the AV2 "first".
- MFX (decode) and BionzXR (encode) both claim AV2 hardware first.
- Pick: "first AV2 encode" on BionzXR only. MFX says "AV2 decode" without "first".

Q10. GNA history line.
- The GNA page says GNA 3.5 both through Arrow Lake and on Meteor Lake. My understanding of the public record is Meteor Lake shipped GNA 3.0. Keep a real-world timeline and fix the page.
- Pick: real timeline (Meteor Lake GNA 3.0), with the V2 GNA 5.0 line unchanged.

Q11. LC3 in Bluetooth 6.2.
- V1 calls LC3 "Bluetooth 6.2's new mandatory codec". LC3 came with LE Audio in Bluetooth 5.2. Bluetooth 6.2 was adopted late 2025.
- Pick: "LC3 (LE Audio)", and cite 6.2 only for features it added.

Q12. "Need Technologies" name.
- V1 uses "Intel Need Technologies" in the I/O page and in Killer and the QoS text. It reads like a typo or a placeholder.
- A: Keep the name and ask Francis.
- B: Rename, for example "Intel Need-QoS".
- Pick: A until Francis confirms.

Q13. WITHDRAWN (coordinator, Dec 15): Pluton stays as V1. The Xeon 500 dual root depends on it.

Q14. WITHDRAWN (coordinator, Dec 15): threat detection (TDT) stays on the PSM, as V1 has it.

Q15. "OPPO networking tile" in Klangkerne.
- No such tile exists in the set. The handshake for transducer profiles is most likely on Killer S1.
- Pick: Killer S1. Confirm.

Q21. IPU "1 GB eSRAM".
- At SRAM density, 1 GB is on the order of 100 mm2 or more. It does not fit a 35 mm2-class tile.
- A: Move LUTs and AI models to ZAM. Keep 256 MB frame SRAM only if the 06E area allows it.
- Pick: A.

Q22. AP total die area.
- Needed to recompute BionzXR's "3.2%" share. The floorplan has the total; please send it.

## Real V1 errors kept (flagged, arithmetic or factual)
- Sonoral: "22 ray-steps per 9 ns" is arithmetic-wrong (96M steps/s is about 0.9 steps in 9 ns).
- LC3 is the LE Audio codec (Bluetooth 5.2), not new in Bluetooth 6.2.
- Display 96-bit: the V1 breakdown is 128 bits. The 6 x 16 reading matches the 6-primary model.
- Display 16K@1200 Hz raw is 18.1 Tbps (page says 4.7). PCIe and fabric arithmetic also flagged.

## Proposed changes awaiting Francis (V1 values stay until he decides)
- Motion-to-ear: 6.4 ms (Sonoral) vs 6.5 ms (Klangkerne).
- Kache Kore latency: 8 ns (ZAM page) vs 9 ns (Sonoral).
- Klangkerne ITD readout 312 µs at 45°, against Woodworth with the AcoustX head radius (about 381 µs).
- MFX "Max Resolution 8K @ 60fps" vs codec table "8K120".
- "Ford x B&O ... F-150": Mach-E verified, F-150 not confirmed.
- Killer S1 "WLAN-6" and "WiFi-5 approved channels" wording.
- Display "LPiGPU / HPiGPU" names (V1 names; Druid and Elementalist proposed).
- Removal or "mark S" of V1 claims: MFX battery life, ZAM percentages, PSM FIPS/EAL, Dolby Vision 2, Klangkerne 125 dB and "world's first".

## Audio-specific (for Sonoral and Klangkerne)
- Q16 (proposed). Dynamic range and SNR "125 dB" (Klangkerne). Above current DAC silicon. Pick: mark as design target (S).
- Q17 (proposed). Dolby Vision 2 "enhanced" in Alloy OS: needs Dolby confirmation. Pick: drop from V2 copy until confirmed.
