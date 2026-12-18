# Atom Ultra 500: V2 content (rounds 1–2, PROPOSED)

Status: PROPOSED. Product voice. Content only.

## V1 framing (verbatim)

From `scripts/generate-eventide-family-pages.js` (AtomUltra500).
- Eyebrow: "Product Family · Phone · Flagship"
- Headline: "Two radios. / One phone."
- Sub: "Atom's flagship tier adds a bigger Arc Druid class, UHE clocks up to 5.0GHz, and the signature DX suffix: dual Killer S1 controllers running independent quad-band WiFi 7 MLO stacks — 8 bands total."
- Stats: "5.0 GHz peak (P9 flagship)", "7 cores on P7 (foldable)", "8 WiFi 7 bands, DX suffix"
- Features: "2× Lunar Eclipse (UHE, 4.3-5.0GHz) + 5-8× Darkmont (LPE)"; "P7 is a dedicated 7-core config (2 UHE + 5 LPE) tuned for foldables"; "DX suffix: 2× Killer S1 controllers, independent quad-band MLO — 8 bands total, phone appears as two devices"
- Use: "The top phone tier — dual-ISP WiFi bonding is the signature, headline feature."

V1 hub, verbatim: "P7: 7-core foldable config (2 UHE + 5 LPE)" and "HF Foldable — 9-core 3+6 (Atom Ultra 9 only)".

V1 conflicts:
- P7 is 7 cores (2 UHE + 5 LPE), as the family page and hub say. The SKU pages' 10 cores is dropped (round 3l: Francis, Dec 18, the family pages win).
- The HF foldable is 9 cores in V1 text (3+6). The model's P9-599HF has 9 cores.
- "2× UHE" in the family feature line; the model's P9 has 4 UHE.

## V2 technologies that apply

- LP Island on 06E: Lunar Eclipse (UHE, up to 5.0 GHz) and Arctic Wolf (LPE, V1: Darkmont). Micro steps and the Vmin ladder (Francis, Dec 16–17).
- Arctic Wolf cache hierarchy at V1 size (Francis, Dec 16).
- Shader-compile job class on LPE cores (Elementalist V2, kept).
- Director core: open for this family.
- Power: fully dynamic; idles below 1 W (Francis, Dec 16).
- Reliability and temperature: 30-year life, Tj ≤ 105 °C self-heating, −55 to 125 °C external.
- Dual Killer S1 (DX): V1 figure, 8 bands, unchanged in this round.
- Memory (V1 fact, family page and hub): LPDDR6X, "higher capacity than Atom 500", 12–28 GB (hub; the SKU pages' 12–56 GB is dropped). No ZAM, no Kache Kore. Placement is not stated; on the package is kept as a working figure (`A`). Self-refresh counts in idle (IDLE-LEDGER rounds 3k–3l).

## Figures that roll up

- Kache: none.
- L3: LP Island L3 at V1 8 MB (not decided).
- Director cores: open.

## Open for Francis

- P7 and HF core counts: settled by the V1 text (P7 7 cores; HF 9 cores, 3 + 6), round 3l.
- Director core count for this family.

## Round 2: figures from the tile V2 rounds (PROPOSED)

Full table: [ROUND-2-ROLLUP.md](ROUND-2-ROLLUP.md).
- Graphics: Arc Druid D330–D390, off whenever there is no 3D work (Francis, Dec 17). One always-on 2D Kanvas core runs the UI.
- Radio, the family's signature: DX parts carry two Killer S1 chips (8 bands, V1). Idle is 20 mW radio plus 5 mW Bluetooth or less per chip (S1-2), so about 50 mW for two chips, inside the 1 W rule. With Target Wake Time on the ≤0.1 W stretch, each chip idles at 8 mW or less ([IDLE-LEDGER.md](IDLE-LEDGER.md)).
- AI: LPNPU 88 TOPS; always-on Sentinel about 22 µW (V2; V1 "<0.3W Idle" for the tile). GNA 0.5 TOPS.
- Camera and media: one BionzXR core (V1). Encode costs 2.3 nJ/px, so 4K60 AV2 is about 1.1 W. IPU 64–160 MP. MFX with 2 cores.
- Audio: two SoRT dies, same as Atom 500 (S5 gives about 33× V1 without Kache).
- Area: 12 × 10 mm package (V1), same open question as Atom 500.
