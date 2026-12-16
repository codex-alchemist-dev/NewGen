# Display link check: 16K @ 1200 Hz on iDP 1.0 (reference only)

This is overnight research, not V2. It extends [dossier 07](dossiers/07-Display.md) finding 1. Nothing here is a decision.

## V1's own basis (Display page)
- **Resolution:** "16K (16384×9600)". V1's 16K is 16384×9600, not the 15360×8640 TV 16K.
- **Refresh:** 1200 Hz.
- **Depth:** "96-bit (RGB+MCY)". That is **6 primaries × 16 bits**, which is the XCD-LED / Puretone six-primary pipeline. So V1 has a clear basis for 96 bpp.
- **Link:** "PCIe 6.0 ×16×3", "Up to 2× iDP ports", 64 GT/s per lane. "VRV1 / VRV2 over iDP for >raw bandwidth resolutions", and "VRV2 visually-lossless compression bridges the gap".

## The arithmetic
- **Pixel rate:** 16384 × 9600 × 1200 = 1.89e11 px/s.
- **Uncompressed:** × 96 bpp = **18.1 Tbps**. This follows exactly from V1's own resolution and depth; blanking isn't counted.
- **V1's "≈4.7 Tbps":** this is what 15360×8640 @ 1200 Hz × **30 bpp** (10-bit RGB) gives: 4.78 Tbps. **So 4.7 Tbps is a three-primary, TV-16K figure.** It doesn't match V1's own six-primary 16384×9600 spec. (The coordinator's ~114 bpp reading came from dividing 18.1 Tbps by the TV-16K pixel rate. On V1's own 16384×9600, it is exactly 96 bpp.)
- **Link capacity:** PCIe 6.0 ×16 ×3 = 48 lanes × 64 GT/s = **3.07 Tbps** raw per direction per port (before FLIT/FEC overhead).
- **Needed compression on one port:** 18.1 ÷ 3.07 = **5.9:1**, or about **16 bpp** for six primaries (≈2.7 bits per primary). Across both iDP ports (if one display may span them), it is **2.95:1**, or about 33 bpp.

## Real references
- VESA **DSC supports up to 3:1**, to 8 bpp, with a minimum of 6 bpp. DSC 1.2a goes up to 16 bits per component ([Wikipedia, Display Stream Compression](https://en.wikipedia.org/wiki/Display_Stream_Compression)). VDC-M compresses further at 6 bpp.
- **HDMI 2.2: 96 Gbps,** up to 16K ([HDMI Forum, HDMI 2.2 overview](https://www.hdmi.org/spec/hdmi2); search-confirmed, not fetched). DP 2.1 UHBR20 is 80 Gbps (standard spec, not fetched tonight).

## Does V1 close? (reference only)
1. **Over two iDP ports, yes, with DSC-class compression.** 2.95:1 is inside DSC's real 3:1. So V1's "VRV2 visually-lossless compression bridges the gap" holds today **if a 16K@1200 panel is driven over both iDP ports.**
2. **Over one iDP port it needs 5.9:1.** That is beyond DSC and in VDC-M territory. It is plausible for a 2028 NewGen codec (VRV2), but it is a new-codec claim, not a DSC one.
3. **The "≈4.7 Tbps" label** should either read as the three-primary TV-16K figure or be replaced by 18.1 Tbps uncompressed / about 6 Tbps after 3:1 (the dossier 07 point, now with its basis shown). This is an open item for Francis.
4. **The DP 2.1b row needs about 15:1.** V1's DP fallback, "16K (16384×9600) 480 Hz, 32-bit" over "DisplayPort ×2" (2 × 80 = 160 Gbps), needs 2.42 Tbps, which is **about 15:1 compression, far past DSC's 3:1**. Read as written, it can't close on real DP 2.1b. It would close at about 32 Hz uncompressed, or 96 Hz with DSC 3:1. This is new tonight, and it is Francis's call whether to lower the DP row or credit VRV over DP.
