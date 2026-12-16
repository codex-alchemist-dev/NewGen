# 339 · Freshness pass, rank 31: XB1 = tile-tech DS1+DS2 (Puretone + Skip-Scan feeder)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel. Nothing to re-check.

**Item:** the Eventide display tile feeds CRT-VR natively: a per-pipe Puretone mapper (DS1) and a foveated, skip-scan-aware transport (DS2), so "Intel Eventide brings the link and the scan silicon" (CRT-VR page). Status E: extends the kept beam-raced slice late-warp on the display tile (elementalist/api-feature-audit.md l.54-56). Proposed only; Francis decides.

**Kept-decision check (first):** origin/v2-docs has the display engine as its own tile shared by Elementalist, Druid and the third graphics unit (l.54), the kept late-warp before scan-out (l.56) and end-to-end latency stamps (l.76). 2DKR's 16 overlay layer pipes and scanline rasteriser are sized in floorplan-x9.md l.221. No skip-scan, Puretone mapping or foveated link appears in kept files. Not covered; still an extension.

**Freshness:** foveated transport has precedent but no shipping standard: DisplayLink's foveated compression demo for wireless VR (Road to VR), Google's foveation pipeline, and patents for multi-stream foveal display transport (US 11,307,655) and fixed foveated compression for HMD streaming (US 11,474,768). None carries 6-primary (RGBMCY) data or a skip-scan raster, which is XB1's new part, and Puretone needs native primaries rather than an RGB conversion.

**Trade-off (up front):** XB1's reach depends on CRT-VR headsets (ShallXR, Play For Dream) tethering to Eventide; standalone headsets with their own SoC don't use it.

**Verdict:** no re-score. XB1 stays rank 31.

Sources: origin/v2-docs elementalist/api-feature-audit.md l.54-76, floorplan-x9.md l.221; https://roadtovr.com/displaylink-xr-foveated-compression-better-wireless-vr/ ; https://research.google/blog/introducing-a-new-foveation-pipeline-for-virtualmixed-reality/?m=1 ; https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11307655 ; https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11474768
