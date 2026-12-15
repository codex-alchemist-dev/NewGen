# 15–16 · Eventide Display Engine and I/O Controller

Overnight research dossier, product research only. **G** grounded, **S** speculation.

## V1 baselines

**Display (Tile/Display, 14A-E)** · "One Controller. Six Displays. No Limits." No-MUX unified display fabric; any GPU to any display; **iDP 1.0** ("evolution of eDP", tunnelled over PCIe 6.0 ×16×3), **16K@1200Hz**, **96-bit colour (RGB+MCY)**, DP 2.1b UHBR20, eDP 1.6, HDMI 2.2, 6 displays, HDR10+ Ultra, Dolby Vision 2, XCD-LED DIAC VRR, VRV1/VRV2 codec transport. Elementalist-thread decisions (read only): display engine is its own tile shared by Elementalist, Druid and 2DKR; kept on this tile: late-warp engine, beam-raced slice warp, direct HID-to-warp input, HW XeLL, direct-scanout overlay planes, flip metering.

**I/O (Tile/IO, 14A-E)** · "Every Wire. Every Protocol. One Tile." TB6 160 Gbps sym / 240 Gbps boost, 4 ports, PCIe 6.0 (×4 NVMe ~24 GB/s), "NVMe 3.0", USB4 Gen 5 80 Gbps, 2.5GbE, **Intel Need Technologies** 5-tier QoS (display <100 µs → audio → storage → PCIe → USB bulk), VT-d per-port domains, PSM DMA-abuse monitoring, vPro AMT channel.

## Page-math check (arithmetic, for whoever rewrites the pages; not a product flaw)
- 16384 × 9600 × 1200 Hz × 96 bit = **18.1 Tbps**, not the page's "~4.7 Tbps" (4.5 Tbps is what 24-bit gives).
- PCIe 6.0 ×16 = 64 GT/s × 16 ≈ **1.02 Tbps per direction**; ×16×3 ≈ **3.07 Tbps per direction**. The page's "~768 Gbps" mixes GB/s and Gbps.
- So 16K@1200Hz 96-bit needs **~6:1** transport compression over iDP (page says VRV2 visually lossless bridges it; VESA DSC is typically ~3:1, so VRV2 must do ~2× better than DSC; plausible for a modern intra/low-delay codec, but it is the "must come true").
- Colour planes: the page lists R/G/B at 32 bits plus C and Y at 16 (=128) and describes XCD-LED as 5-channel, while NewGen's Puretone/XCD-LED is **six primaries RGBMCY**. A clean reading of "96-bit" is **6 primaries × 16 bits**. Flag for Francis; the product principle (Puretone) should win.

## Scan
| Item | Status |
|---|---|
| PCIe 7.0 | spec released 2025, 128 GT/s; PCIe 8.0 (256 GT/s) announced in development |
| VESA DSC 1.2 / VDC-M | visually lossless display compression ~3:1 (DSC) and higher for VDC-M |
| Multi-primary gamut mapping | real precedent: Sharp Quattron (RGBY), multi-primary projector/OLED research |
| Optical active cables for DP/HDMI/USB | shipping; Lightmatter/Ayar co-packaged optics for chip I/O |

## Speculation loops · Display
**DS1 · Puretone Mapper (S, NewGen core principle).** A hardware stage that converts linear wide-gamut frames (from 2DKR, Druid, Elementalist, BionzXR) into **RGBMCY drive values by the Puretone rule**: each colour uses its closest pure primary or the fewest primaries; neighbours are recruited symmetrically only above the 100% purity budget (CRT-VR Act 4 rule). Doing it once in the display tile guarantees every source obeys Puretone and that 6-primary panels (XCD-LED, CRT-VR) get native drive, with RGB-only panels getting a standard RGB path. Per-pixel cost is a 3D LUT + small rule logic, ~tens of mW at 8K120.

**DS2 · Foveated transport (S).** For VR and CRT-VR, send stage-1 zones at full bits and stage-2/3 zones at their scanned density (06 dossier E2 stage map). Stage 3 is ~1/9–1/16 the pixels, so a typical foveated frame needs ~3–5× less link bandwidth before any codec. Makes 2,400+ Hz motion frames fit iDP without leaning on VRV2 alone.

**DS3 · Bits-to-the-eye budget, VRV2 Display profile (S).** Define VRV2's display-transport profile as a low-delay slice codec (encode latency per slice, not per frame) so beam-raced slice warp (kept) and compression coexist: target ~6:1 at sub-line latency for 16K@1200Hz.

**DS4 · iDP-O optical dock link (S, Lightmatter lineage).** A 48-lane copper PCIe 6.0 cable is impractical. iDP over fibre (a few fibres, WDM) between the package's photonic I/O and the AFFINITY dock / external XCD-LED carries 3+ Tbps over metres. Real precedent: optical DP/HDMI/USB active cables; co-packaged optics.

## Speculation loops · I/O
**IO1 · PCIe 7.0 lanes for storage (G).** PCIe 7.0 (released 2025) doubles to 128 GT/s: ×4 NVMe ≈ 48–60 GB/s, 2–2.5× V1's ~24 GB/s. A 2028 product can carry it for the internal SSD and the dock link; keep PCIe 6.0 for compatibility.

**IO2 · Dock Light Port (S).** One photonic connector to the AFFINITY dock carrying iDP-O, PCIe/CXL and TB tunnels (power stays on copper pins). The 2,000 W dock already supplies cooling and power; this gives it a multi-Tbps data spine too.

**IO3 · CXL memory in the dock (S, grounded protocol).** The dock can add a CXL Type-3 memory tier beyond ZAM + DDR6, managed by the memory controller's hardware tier engine (05 dossier Z5, Intel Flat Memory Mode precedent). Unleashed workstations get extra TB of capacity without changing the package.

**IO4 · Storage-to-ZAM direct path (G).** NVMe DMA straight into ZAM / Kache (peer-to-peer, as in GPUDirect Storage) with the kept GDeflate/Zstd decompression engines in line, so DirectStorage 2.0 never touches DDR6 staging when assets fit ZAM.

**IO5 · Need Technologies on the photonic fabric (S).** Extend V1's 5-tier QoS from the I/O tile to every on-package flow (display, audio, HWTD control first), matching ZAM class-of-service lanes (05 dossier Z7).

## Verdicts (proposals, Francis decides)
| # | Item | Type | Strength |
|---|---|---|---|
| — | Page math (18.1 Tbps, 3.07 Tbps/dir, 6 × 16-bit) | finding | Fix at page time |
| DS1 | Puretone Mapper | S | Strong, core NewGen principle |
| DS2 | Foveated transport | S | Strong |
| DS3 | Slice-latency VRV2 profile | S | Medium |
| DS4 | iDP-O optical | S | Strong |
| IO1 | PCIe 7.0 storage | G | Strong |
| IO2 | Dock Light Port | S | Strong |
| IO3 | CXL dock memory | S (G protocol) | Medium |
| IO4 | Storage-to-ZAM direct | G | Strong |
| IO5 | Fabric-wide Need QoS | S | Medium |
