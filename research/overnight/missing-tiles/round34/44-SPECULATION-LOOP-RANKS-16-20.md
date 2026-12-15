# Round 34: speculation loop on ranks 16-20

Research only, not V2. Everything is **proposed**; Francis decides. Numbers: `loop_ranks16_20.py` / `.out` ((A) = assumption).
Items: AUD2(+XB5), D1, C10, CAM2-4, PH1-Z.

## Overlap check
| Item | What else touches it | Status |
|---|---|---|
| AUD2 speaker-protection DSP | tile-tech S5 "Sweet Spot Follow" is crosstalk cancellation on laptop speakers, which is a different job. The wH105 page credits Klangkerne with driver-aware DSP (XB5). | Stays N |
| D1 content-adaptive refresh governor | tile-tech A1 **Jank Ledger**: "The Display Engine and 2D Kanvas report every missed frame deadline ... to the HWTD". | Stays E. **Paired with A1**: the Jank Ledger is the judder guard D1 needed (round 24 trade-off) |
| C10 event-sensor port + binner | **tile-tech I2 "Event lane for always-on vision"**: a Sony/Prophesee event sensor feeding the LPNPU next to SONAR. That is the same proposal. | **Merged into tile-tech I2.** My sizing (GenX320 36 µW ULP, ~4 MB/s at 1 M events/s, binner instead of a neuromorphic core) and the round 19-27 attention-dimming energy use go with it as supporting numbers. Later docs refer to it as "C10 (= tile-tech I2)". |
| CAM2-4 genlock, S-Log3, APV | **Genlock duplicates tile-tech B3** "Multi-cam genlock" (PTP/IEEE 1588 timestamps; V1: "Synchronous tethering of 4× α1 cameras"). V1 has ProRes 8K120 encode and AV2, but no S-Log, no APV and no genlock (repo grep). | **CAM2 merged into tile-tech B3.** CAM3 (S-Log3 preset, Sony lineage via BionzXR) and CAM4 (APV codec) stay N. |
| PH1-Z sleep refresh | Already E (tile-tech C18/C29/C65). Nothing new. | Unchanged |

## Pushes
- **AUD2:** with model-tracked voice-coil temperature and cone excursion, a laptop or phone micro-speaker can use ~1.5-2× the excursion a static worst-case EQ allows. That is about **+3.5 to +6 dB at low frequencies** (A) with no added thermal risk. This is the bass Klangkerne's "no external codec" story currently leaves on the table.
- **D1 + A1:** the governor lowers refresh only while the Jank Ledger shows zero missed deadlines and input latency is under the profile budget. It jumps back to full rate on the first miss. This turns round 24's judder risk into a measured control loop.
- **CAM3/CAM4:** S-Log3 is a tone-curve preset on BionzXR's existing tone-mapping stage, so its area is ~0. APV is a light intra codec that would sit beside ProRes in MFX. Both are lineage items: Sony log for BionzXR, and a royalty-free pro intermediate next to ProRes.

## Net effect
Two more merges into tile-tech: C10 into I2, and CAM2 (genlock) into B3. D1 is now paired with tile-tech A1. AUD2 gains a number. No withdrawals.
