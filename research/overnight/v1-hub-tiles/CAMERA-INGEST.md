# Camera RAW ingest: IPU or BionzXR, and IPU on phones (Round 58, reference only)

Research only, not V2. Covers OPEN-QUESTIONS #29. Web-checked where marked. Nothing is ruled; Francis decides. V1 quotes come from [dossier 05](dossiers/05-IPU.md) and [dossier 09](dossiers/09-BionzXR.md).

## What V1 says (verbatim)
- IPU hub card: "Eventide's Image Processing Unit supports up to 201 megapixel camera input, with Sony α-series and Cinema Line plug-and-play via USB-C and Thunderbolt 5…"
- IPU catalog: "native USB-C/Thunderbolt camera ingestion — no external ISP required"; "Feeds directly into BionzXR for hardware encode of camera pipelines without round-tripping through system memory."
- BionzXR hub: "Sony USB-C/Thunderbolt plug-and-play: connect an α-series camera and immediately stream or encode RAW frames with zero software overhead." BionzXR spec: "Sony USB-C / TB5 plug-and-play RAW ISP".
- IPU power: "8.5 W active / 0.3 W standby".
- Phones: no IPU in the Atom family cards. MFX acts as "camera pipeline", and Atom Ultra lists a "Single BionzXR core (tiny)" as "phone camera ISP" (tile-sizes).

## Real practice (web-checked where marked)

| Item | Real status | Source |
|---|---|---|
| Intel IPU line | IPU6 (Tiger/Alder Lake), IPU7 (Lunar Lake). Panther Lake also uses IPU7-family firmware ("ptl-ipu7"). **IPU8** support was upstreamed in **Linux 7.4 for Nova Lake** laptops. | Phoronix headlines (search results; pages not readable here) |
| Qualcomm Spectra (Snapdragon 8 Elite Gen 5) | ISP with a **20-bit pipeline** for "4x dynamic range"; first to support Android 16's **APV** near-lossless video capture, together with the Hexagon NPU. | 9to5Google (Sep 2025) |
| Who runs the phone camera | Phones run the camera through the SoC ISP plus NPU. There is no separate "camera ISP core" in an encoder block. | Spectra example above |

## What it shows

1. **"IPU 8.2" now has a real predecessor.** IPU8 is coming with Nova Lake, so "IPU 8.2" for a 2028 part reads as a natural point release, not an invented number. The dossier's "no stated predecessor" note can become a lineage line: IPU6 → IPU7 → IPU8 → IPU 8.2.
2. **Clean split (real practice):** the ISP (IPU) does RAW ingest, demosaic, HDR and noise reduction, and the encoder (BionzXR) does compression. That is exactly the IPU catalog's "Feeds directly into BionzXR". BionzXR's own "RAW ISP" spec line duplicates the IPU's role.
3. **Ingest from external cameras** (α over USB-C/TB) is a host-I/O job. Frames arrive through the I/O tile, and the IPU or BionzXR picks them up. V1 can keep "plug-and-play" on both pages as long as one tile is named as the processor.
4. **Phones.** Real phones (Spectra) run a full ISP. Atom using a "tiny BionzXR core" as the phone ISP mixes encoder and ISP roles. A small IPU on Atom matches real phones better. Spectra's 20-bit pipeline and APV capture are the real 2025 bar.
5. **8.5 W active** is high next to phone ISPs (~1 W, dossier 05 note 11). For 201 MP pro tethering on X9 it is defensible. For Atom it would need its own lower figure.

## Options for Francis (none chosen)
- **Ingest owner:** A the IPU ingests and processes RAW, then BionzXR encodes (catalog reading; the BionzXR "RAW ISP" line becomes "RAW encode"); B BionzXR owns α tethering end to end and the IPU covers built-in cameras only.
- **Phones:** A add a small IPU to Atom and Atom Ultra; B keep the BionzXR core as the phone ISP; C MFX plus LPNPU as on V1 family cards.
- **Lineage line (optional):** "IPU 8.2: the next step after IPU7 (Lunar/Panther Lake) and IPU8 (Nova Lake)".

## Sources
- [Phoronix: Intel IPU8 support upstreamed in Linux 7.4 for Nova Lake laptops](https://phoronix.com/news/Linux-7.4-Media)
- [Phoronix: Intel preparing Linux for IPU8 with Nova Lake](https://phoronix.com/news/Intel-IPU8-With-Nova-Lake)
- [Phoronix: Panther Lake IPU7 firmware](https://phoronix.com/news/intel-ptl-ipu7-firmware-go)
- [9to5Google: Snapdragon 8 Elite Gen 5, Spectra 20-bit pipeline, APV capture](https://9to5google.com/2025/09/24/snapdragon-8-elite-gen-5/)
