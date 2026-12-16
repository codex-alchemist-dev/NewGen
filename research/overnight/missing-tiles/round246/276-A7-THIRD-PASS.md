# Round 246: A7 third pass (vision & XR pose unit: kHz IMU/VIO)

Item: A7, rank 46, value 0.70, conf 0.7. Second pass: round192/203.

## Movable assumption
Reach (r137/r192 open item): "whether a CRT-VR customer (ShallXR, Play For Dream) would use Eventide". Value is limited by reach, not cost, so this is the input that can move the verdict.

## Fresh source (G)
Press release (Press Advantage via FinancialContent, **30 Jun 2026**): "Play For Dream and Qualcomm Advance AI Spatial Computing with Dream X Powered by Snapdragon Reality Elite". Dream X "is built on Snapdragon Reality Elite's heterogeneous AI compute architecture, spanning CPU, GPU, and dedicated NPU". No tracking hardware detail given. Qualcomm announced Reality Elite on 17 Jun 2026 (TechPowerUp, search result, not fetched).

## What it changes
- Play For Dream, a CRT-VR customer, chose Qualcomm's new flagship XR SoC for its 2026 headset. r137's reach caveat is now G: standalone headset makers buy XR SoCs, not Eventide.
- A7's reach is therefore **Eventide's own surfaces**: laptops and handhelds driving tethered or PC-VR headsets (CRT-VR panels over a cable), and any NewGen first-party headset on Atom. On a laptop, A7 tracks a tethered headset's cameras only if their streams reach the SoC (CAM1 ports / USB). A.
- Not a reason to drop A7: kHz pose close to the warp (V1 XeLL Pro+) still cuts motion-to-photon for tethered CRT-VR. But reach stays low; impact unchanged.
- Reliability rule (Francis, 16 Dec): power-gated when unused; no twins. Compliant.
- No re-rank: the reach caveat was already priced into conf 0.7.
