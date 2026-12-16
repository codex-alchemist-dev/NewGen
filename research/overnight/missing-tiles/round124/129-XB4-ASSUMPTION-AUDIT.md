# Round 124: XB4 assumption audit (Hexa RAW 6-channel path in IPU 8.2, for the α0)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: XB4 (round14/24, line 52), rank 31: a spectral mode in IPU 8.2 that takes the α0's 6-channel Hexa RAW (R, G, B, M, C, Y) and keeps it 6-in / 6-out to RGBMCY displays (XCD-LED, CRT-VR).
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- **Eventide IPU tile (V1):** "Direct Bayer CFA readout from Sony α imaging array; up to 201 MP"; 8 stages "(demosaic, HDR, denoise, distortion, AI, grading, encode, output)". No 6-channel path. G.
- **Eventide BionzXR tile (V1):** no 6-channel or hexa mention. G.
- **Sony α0 page (V1, NewGen):** "The world's first hexa-spectral medium format sensor"; "6-layer Hexa BSI CMOS"; "captures six discrete spectral channels — Red, Green, Blue, Magenta, Cyan, Yellow — simultaneously in a single exposure"; 16,384 x 12,288, "16-bit per channel"; "30 fps Lossless RAW"; and in-camera "BIONZ-XR ... 6-CH SPECTRAL DEMOSAIC RGBMCY → unified image space", "ADAPTIVE NR ENGINE per-channel". G (verbatim).
- Consequence: the gap is real on the Eventide side (IPU is Bayer-only). Not a re-proposal. G.

## 2. Corrections to round 14
- Round 14 said the IPU mode "skips demosaic, because every site has all 6 channels". The α0 page itself names a **"6-CH SPECTRAL DEMOSAIC"** stage in its own BIONZ-XR, even with stacked layers. So XB4 keeps a 6-channel **registration/demosaic** stage as an option rather than asserting none is needed. G (V1 wording outranks the round-14 inference).
- Frame size re-checked: 16,384 x 12,288 x 6 x 16 bit = **2.42 GB/frame**, 72.5 GB/s at 30 fps. G (arithmetic). The TB6 tether limits in round 14 stand.

## 3. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| Stacked multi-layer colour sensors (every site records several channels, no mosaic) exist: Sigma Foveon X3, 3 layers | G | PetaPixel Mar 2026 |
| Even 3 layers is hard: Sigma's full-frame Foveon is still in prototype Stage 2 in Mar 2026, with noise as the main problem | G | PetaPixel Mar 2026 |
| Phone makers add spectral/extra-channel sensing for colour accuracy (Huawei RYYB; "Red Maple" spectral sensor on Mate 70 for colour/skin tones; no channel count published) | G | GSMArena |
| Host ISPs already accept non-Bayer CFAs (RYYB) with a custom colour matrix | A (not fetched) | Huawei RYYB coverage |

Precedent supports the **host-side** path (a wider colour matrix and per-channel denoise). The 6-layer sensor itself is α0's (Sony page) claim and is not Eventide's to ground.

## 4. Puretone check (hard rule)
- A dense 6 x 6 colour matrix mixes every channel into every output, which can light tones a pure colour does not need. Under Puretone (closest pure tone, fewest tones; recruit neighbours only above the brightness budget), the camera->display map must be **sparse and Puretone-aware**: a pure captured M drives display M only. The 6 x 6 MAC array is kept as hardware, but its default coefficients follow Puretone. G (rule) / S (coefficient design).
- No hue moves anywhere in the path. G.

## 5. Trade-offs (up front)
- The α0 already does 6-channel processing in-camera (BIONZ-XR). Eventide's value is the **tethered edit + 6-primary display** leg, not capture. A.
- Reach is narrow: only α0 owners with RGBMCY displays. Cost is mostly wider datapaths in IPU 8.2 (S); or it could sit in the 8-core BionzXR tile instead, which is Francis's call.
- 72.5 GB/s at 30 fps exceeds V1 TB6 tethering; full rate is card-only. G.

## 6. Ranking
Kept at **1.17** (rank 31). The correction (keep a demosaic/registration stage) and the Puretone-sparse matrix add design work but not much area. No change to rank_all.py.

## 7. What would have to come true
1. Francis places the path in IPU 8.2 or the BionzXR tile. Open.
2. A Puretone-sparse camera->display mapping exists that keeps colour accuracy. S.
3. α0 Hexa RAW format exposes per-layer data to the host. A.

> **Update (round 181):** The DNG SDK already has R/G/B/C/M/Y colour keys (0-5), so a 6-primary raw needs no new vocabulary. The plane cap is unverified (A). V1 α0 names "Hexa RAW" as a Log/tone curve, so the path carries curve metadata. No re-rank. See round181/188-XB4-SECOND-PASS.md.
