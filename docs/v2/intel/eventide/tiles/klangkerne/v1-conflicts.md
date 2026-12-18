# Klangkerne V1 conflicts

Found while reading V1 (Dec 17 2026). Each item quotes both sides. These are notes for the coordinator; none is a correction of V1 and none is decided. Items marked **(SoRT)** belong to the SoRT V2 thread and are listed here only because the Klangkerne page carries the number.

## A. V1 against V1

1. **Tiefton is described two ways.**
   - Tile page: "Tiefton — Modal Correction … offline FEM solve … 48 biquad resonators … crossover 180 Hz".
   - Tile catalog and SKU pages: "Tiefton Resonator Bank — Physical-modeling resonance synthesis for spatial reverb".
   - The page's version is room-mode correction below 180 Hz, not reverb synthesis.

2. **Legacy audio blocks listed as "Yes" on SKU pages.**
   - Tile page lists "Intel Smart Sound Tech" and "Intel HD Audio (HDA) Bus" as hops in the *legacy* chain that Klangkerne removes.
   - SKU pages: "Intel® Smart Sound Technology — Yes — accelerated by the GNA tile" and "Intel® High Definition Audio — Yes"; the generator's platform card says HDA is "layered beneath Klangkerne's DSP pipeline".
   - Readable either as compatibility (the OS still sees an HDA-class device) or as a contradiction.

3. **API and OS names.**
   - Tile page: "Sonica™ Hardware-Direct API", "Alloy OS".
   - Hub: "Intel × B&O Sound API", "the Eventide OS". (Also raised by the SoRT thread.)

4. **Where GNA sits.**
   - Generator and lithography row: GNA is its own 14A-E tile.
   - GNA page: "Integration Klangkerne tile (direct coupling on uncore)". Overnight research left this open (v1-hub-tiles OPEN-QUESTIONS #31).

5. **Motion-to-ear latency.** Klangkerne page: "6.5 ms full-RT". Sonoral benchmark table: "6.4 ms". The page's own waterfall sums to 6.52 ms.

6. **Peak power versus SoRT cluster count.**
   - Page: "412 mW Peak combined power" for the whole tile, and "Traversal Engine … 210 mW peak".
   - SKU model: 1 SoRT cluster on Core 500, 2 on Core i500, Core Ultra, Atom and Atom Ultra, 4 on Xeon 500 (wording corrected in round 17), with the TE figure given "per cluster".
   - On a 2-cluster part the two TEs alone reach 420 mW, above the 412 mW combined peak (840 mW for four on Xeon 500). The 412 mW figure only closes for the 1-cluster Core 500 case. Same wording as SoRT V2's list.

7. **Bond name casing.** The Klangkerne page, Sonoral page, SKU generator and glossary all write "Foveros 2.0" for the SoRT-to-Klangkerne bond, next to "ASSI 2.0 … 0.4µm-pitch hybrid bond". The hub and SKU lithography rows write "FOveros 2.0 (FiberOptic-VEROS) — photonic". The 14A-E node README quotes the Klangkerne page as "FOveros 2.0 hybrid bond", which is not the page's casing. Whether this face-to-face bond is the photonic FOveros 2.0 or a copper hybrid bond (ASSI 2.0) inside the FOveros 2.0 package is a question, not a typo (open-questions Q1).

8. **Material LUT size (SoRT).** Sonoral: "one 8 KB table". SKU generator: "64 × 8 bands × 16-bit SRAM": 64 × 8 × 16 bit = 8,192 bit = 1 KB, not 8 KB. Same wording as SoRT V2's list. Klangkerne page: absorption stored as "eight 8-bit values". **Update (round 18):** per the SoRT thread, Francis chose the 8 KB table as V1 states; SoRT round 10 fills it with 16 half-octave bands per material. Klangkerne uses all 16 for the early IR and keeps 8 bands for the late tail.

9. **Tiefton LUT bytes.** "up to 48 modes, each stored as frequency, Q, and per-band coupling gain. 288 bytes per zone." 288 / 48 = 6 bytes per mode, which fits frequency + Q + one gain at 16 bits each, not a gain per band.

10. **Headphone product nodes.** wH105: "Klangkerne™ Perf DSP node Intel 04A Efficiency node Intel 06E". The tile is "Intel 14A-E". This reads as a separate in-headphone Klangkerne variant; V1 does not say so.

11. **Hallraum profile handshake.** "handshaken over the OPPO networking tile's BT/USB negotiiation" (spelling as on the page). USB negotiation runs on the I/O tile, BT on Killer S1 (Intel × OPPO).

18. **Profiles "from ZAM" on parts without ZAM** (raised by the SoRT thread). Hallraum: "loaded from ZAM in under 0.2 ms". SKU model: Core i500 has no ZAM ("Core i500 uses classic DDR, no ZAM"). On i500 the profile comes from DDR, and the 0.2 ms figure is unchecked there. **Widened (round 17):** Atom and Atom Ultra have no ZAM either (A9-593U: "Up to 24 GB on-package LPDDR6X (no ZAM, no DDR6)"). Profiles load from LPDDR6X there; 1.1 MB at ≥50 GB/s is ≤0.03 ms, so the 0.2 ms figure holds on every family.

## B. V1 against arithmetic or real-world facts

12. **Raw-mode latency against the block size.**
    - Page: raw mode = "Mixer / DSP path 1.0 ms" + "Hallraum output 1.9 ms" = 2.9 ms. The SoRT contract is "128-sample block, 2.67 ms".
    - If the raw path also ran in 128-sample blocks, buffering alone would be ≥2.67 ms before any processing. The 1.0 ms mixer figure implies a smaller block or per-sample streaming in raw mode. V1 does not say which (round-1 K3 addresses this).

13. **Integrated analog output on 14A-E.**
    - Page: "No External Codec", "Signal-to-noise ratio >125 dB A-weighted", "Dynamic range 125 dB", "Headphone drive 200mW @ 32Ω".
    - 200 mW into 32 Ω needs about 2.53 V rms, about 3.58 V peak. Leading-edge logic devices run near 0.7–0.8 V; the 14A-E tech roster lists thick-oxide high-voltage I/O and precision analog as "not published by Intel … proposal space only".
    - For scale: ESS ES9039PRO, a discrete flagship DAC, specifies 132 dB dynamic range per channel (8-channel mode) and −120 dB THD+N (ES9039PRO datasheet v0.3.2). 125 dB from a DAC on a logic tile beside digital blocks is a stretch target that needs a stated isolation route (K10).

14. **Output impedance.** "Output impedance <100Ω line-level analog" next to "Headphone drive 200mW @ 32Ω". 100 Ω is fine for line out; a headphone output is normally well under 2 Ω so that low-impedance headphones are not coloured. V1 gives no separate headphone output impedance.

15. **0.4 µm bond pitch.** imec reported 400 nm pitch Cu/SiCN **wafer-to-wafer** hybrid bonding at IEDM 2023 (imec article, Feb 2024). SoRT (7.2 mm²) on Klangkerne (18 mm²) is a different-size stack, which is normally **die-to-wafer**; imec's published die-to-wafer pitch is 2 µm. Intel's public Foveros Direct figure is "less than 5 µm". The 14A-E notes already record 0.4 µm as canon stretch target ("ruling 7"). Real precedent exists for the pitch, not yet for the die-to-wafer flow.

16. **Transistor count.** "2.1B transistors" in 18 mm² ≈ 117 MTr/mm². No source; plausible for a node one step behind the leading edge (14A-E notes ledger row 11).

17. **Real-world "first" check (tile lede).** "The world's first fully vertically integrated audio stack on a consumer APU." Shipping APUs integrate audio DSPs (Intel ACE / Smart Sound, Apple, Qualcomm ADSP; PS5's Tempest Engine is a modified GPU compute unit for 3D audio) but pair them with an external codec or amplifier. The claim holds only while "no external codec" holds, which depends on item 13.

19. **Tiefton's 48 modes against the 140–220 Hz blend.**
    - Page: "up to 48 modes … 48 biquad resonators"; "crossover to geometric ray tracing sits at 180 Hz, blended at 24 dB/oct across the 140–220 Hz region".
    - In a 100 m³ rigid rectangular room the 48th mode is at about 140 Hz; 159 modes lie below 220 Hz (exact count, round 8 §3). Sonoral V2's coarse solve found about 128 Hz (PR 555, B1).
    - 48 matches the distinct modes below the Schroeder frequency of a typical 100 m³ room (T60 0.5 s). Above that, modes overlap. V1's count holds if the band from the Schroeder frequency to 220 Hz is covered by cluster resonators (round 8 K19, proposed).
20. **.ablx "lives in shared bLLC" on parts without bLLC** (round 17). AcoustX/Sonoral: ".ablx … lives in shared bLLC beside it." Atom family page: "no Kache Kore" (SKU model agrees: Atom and Atom Ultra have no Kache Kore ("phone die is too small to host the bLLC interposer"; page: L4/bLLC "0 GB")). On Atom the proxy must live in LPDDR6X. Recommendation: state the per-family home of .ablx. SoRT thread (round 9): on Atom it lives in on-package LPDDR6X, with the listener's 15-zone neighbourhood in each SoRT die's 4 MB S5. Klangkerne reads it from LPDDR6X on Atom.
