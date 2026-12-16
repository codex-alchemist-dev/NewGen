# MFX and BionzXR codecs vs the real 2026–2029 roadmap (Round 51, reference only)

Research only, not V2. Covers OPEN-QUESTIONS #33 (MFX: AV1 encode, 8K60 or 8K120, VVC/VP8 on the tile page) and #34 (BionzXR: AV1 8K240 encode or decode). Real dates are web-checked. Nothing is ruled; Francis decides. V1 quotes come from [dossier 04](dossiers/04-MFX.md) and [dossier 09](dossiers/09-BionzXR.md).

## What V1 says (verbatim)
- **MFX:** stat "AV2 Decode Ready". Codec table: "H.264 4K60 0.6 W · H.265 8K60 0.8 W · AV1 8K120 1.0 W · AV2 8K120 1.2 W · VP9 4K60 0.7 W". Property row: "Max Resolution 8K @ 60fps". Encode: tile "H.264, H.265 (Limited)"; hub adds AV1.
- **BionzXR:** badges "World-First AV2 Encode", "1st AV2 Hardware". Stats "8K120 ProRes Encode" and "8K240 AV1 Encode". Hub prose: "AV1 decode at 8K240". Matrix: AV2 and AV1 encode and decode at 8K240; VVC 8K60 (Main 10).

## The real roadmap (web-checked)

| Item | Real status | Source |
|---|---|---|
| AV2 spec | AOMedia released the **AV2 specification on 9 June 2026**, claiming ~30% better compression than AV1. It was designed and checked "for efficient hardware implementation". | AOMedia press release, heise |
| AV2 hardware | Only IP so far. **Chips&Media** has finished an AV2 hardware **decoder** IP; **VeriSilicon** VC9800D VPU IP supports AV2 **decode** and has shipped to "multiple global customers". No shipping AV2 hardware **encoder** has been found. | Design & Reuse, VeriSilicon |
| AV2 content | YouTube targets **early 2027** for AV2 streams on the web. | TechPowerUp (Oct 2026) |
| VVC (H.266) | Intel was first to VVC hardware decode with **Lunar Lake** (shown with MC-IF at NAB 2025). Intel's Core Series 3 (Wildcat Lake) datasheet says "VVC codec: Not supported", so support is not universal even at Intel. | Neowin, MC-IF, Intel EDC |
| Intel decode ceiling (current) | Core Series 3 datasheet: AV1 Main10 decode at 4K60; HEVC to 16K×16K "unified level". | Intel EDC |

## What it shows

1. **"AV2 Decode Ready" (MFX) is on-roadmap for 2028.** The spec is final (Jun 2026), decoder IP exists, and YouTube starts AV2 in early 2027. A 2028 low-power decode tile with AV2 is realistic.
2. **"World-First AV2 Encode" (BionzXR) still holds as of December 2026.** Only decoder IP has been announced, and no hardware AV2 encoder ships. This is a real first if Eventide ships before one. It is a V1 strength. The claim should be re-checked before launch, because IP vendors move fast.
3. **VVC.** Intel really was first with VVC decode (Lunar Lake). BionzXR's "H.266/VVC Hardware" pillar matches Intel heritage. VVC **encode** in a mobile chip would be new. MFX could list VVC decode on the tile page to match the hub and catalog, which is open question #33 part 3.
4. **8K240 is a lot of pixels.** AV1/AV2 at 8K240 = 7.96 Gpx/s; 8K120 = 3.98 Gpx/s. That is the same "encode or decode" question as #34. As **decode** (hub prose) it is a large but plain throughput figure. As **encode** (tile stat) it is the headline, and it uses the "8× BionzXR cores" (≈1 Gpx/s per core).
5. **MFX 8K60 vs 8K120.** The codec table gives AV1/AV2 8K120 while the property row says 8K60. A consistent reading is 8K120 for AV1/AV2 and 8K60 for HEVC, exactly as the table already lists per codec.
6. **MFX encode.** The real MFX role (decode-first, "a partition") argues for keeping encode minimal (H.264/H.265 for calls). AV1 encode on MFX is optional; the call codec trend (WebRTC AV1) is the case for it.

## Options for Francis (none chosen)
- **#34 AV1 8K240:** A encode (keep the tile stat; hub prose becomes "AV1 encode and decode at 8K240"); B decode only (keep hub prose; tile stat becomes "8K120 AV1 encode").
- **#33 MFX ceiling:** A "8K120 (AV1/AV2), 8K60 (HEVC)"; B 8K60 for all.
- **#33 MFX encode:** A H.264/H.265 only (tile page); B add AV1 for calls (hub).
- **#33 MFX decode list:** add VVC and VP8 to the tile page to match hub and catalog, or drop them from hub and catalog.
- **"World-First AV2 Encode":** keep. It is true today; re-check against IP announcements at launch.

## Sources
- [AOMedia: AV2 released (Jun 2026)](https://aomedia.org/press%20releases/Alliance-for-Open-Media-Releases-AV2-Codec/)
- [heise: AV2 saves ~30% bitrate vs AV1](https://heise.de/-11314822)
- [Design & Reuse: Chips&Media AV2 HW decoder IP](https://www.design-reuse.com/news/202530501-chips-media-completes-development-of-next-gen-av2-hw-decoder-ip/)
- [VeriSilicon: VC9800D AV2 decoding](https://verisilicon.com/en/PressRelease/VC9800DAV2)
- [TechPowerUp: YouTube early-2027 AV2 target](https://www.techpowerup.com/354107/youtube-sets-early-2027-target-for-av2-streams-on-the-web)
- [Neowin: Intel first with VVC decode](https://www.neowin.net/news/just-like-with-av1-intel-beats-amd-and-nvidia-to-support-h266-vvc-decoding/)
- [MC-IF: Lunar Lake VVC at NAB 2025](https://www.mc-if.org/blog/mc-if-member-intel-to-showcase-lunar-lake-processor-integation-with-versatile-video-coding-at-nab-show-2025/)
- [Intel EDC: Core Series 3 hardware decode table](https://edc.intel.com/content/www/jp/ja/design/platforms/core-processor-series-3-datasheet-volume-1-of-2/hardware-accelerated-video-decode/)
