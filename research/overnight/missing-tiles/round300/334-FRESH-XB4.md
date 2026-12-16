# 334 · Freshness pass, rank 30: XB4 (Hexa RAW 6-channel path in IPU 8.2)

**Item:** a 6-channel (RGBMCY) RAW path in V1's IPU 8.2 so Sony ILCE-0 (alpha0, ~201 MP hexa-spectral) RAW can be processed natively. r14 sizing: Hexa RAW is 6x Bayer (24 MP at 30 fps = 8.6 GB/s; 61 MP at 30 fps = 22 GB/s), beyond V1's USB tunnel, so it pairs with CAM1-class ports. Proposed only; Francis decides.

**Kept-decision check (first):** origin/v2-docs lists IPU 8.2 only as a V1 block ("201 Megapixels. Zero Compromise.", EVENTIDE-INVENTORY.md l.353) and as a 06E floorplan tile (floorplan-x9.md l.9, moved from 14A-E). The _toolbox README names ILCE-0 as a hexa-spectral RGBMCY sensor. Nothing kept adds a 6-channel RAW path. Not covered.

**Freshness:** shipping multispectral imaging is still an **auxiliary** sensor that helps colour on a normal Bayer camera (Huawei Mate 70 Pro+ GalaxyCore multispectral sensor, TechInsights floorplan analysis; reported Apple interest, GSMArena). Research work continues on multispectral demosaicing (arXiv 2503.22026). No phone or laptop ISP handles a full-resolution 6-channel main sensor. That gap is XB4's whole point, and Puretone needs native channels, not a Bayer estimate.

**Verdict:** no re-score. XB4 stays rank 30 (conf 0.7). Its reach depends on CAM1's ports, which is still the node-lock question 4a in FRANCIS-QUESTIONS.md.

Sources: https://techinsights.com/ja/node/59075 ; https://m.gsmarena.com/future_iphone_models_could_get_a_multispectral_sensor_for_improved_imaging-news-71016.php ; https://arxiv.org/html/2503.22026v3 ; origin/v2-docs EVENTIDE-INVENTORY.md l.353, floorplan-x9.md l.9
