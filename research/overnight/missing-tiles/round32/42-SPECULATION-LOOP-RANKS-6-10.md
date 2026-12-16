# Round 32: speculation loop on ranks 6-10

> **Update (round 209):** TH1 third pass: Blackwell RTX 5070 Ti hotspot 107 °C vs ~67-68 °C reported (Igor's Lab), estimated from power + temperature in the field. The 3-6 K between-sensor assumption is conservative. No re-rank (round209/225).

Research only, not V2. Everything is **proposed**; Francis decides. Numbers: `loop_ranks6_10.py` / `.out` ((A) = assumption).
Items: TH1, ST4+ST5(+B3), XB6, PW5+PH5, DBG1. Before pushing each one, I checked it against V1, the kept v2-docs, and the tile-tech, v1-hub-tiles and v1-cpu-gpu-sku research.

## Overlap check
| Item | What already exists | Status |
|---|---|---|
| TH1 virtual hotspot sensors | V1 (SKU pages): "Per-core and per-tile digital thermal sensors feeding Thread Director's burst and throttle decisions" | **E** (extends V1 DTS); already marked E |
| ST4+ST5 inline storage crypto + crypto-erase | V1 PSM: "BitLocker Key Isolation: Windows disk encryption keys are stored in Pluton" | **E** (extends V1 BitLocker key isolation); was N |
| XB6 Killer S1 ↔ Klangkerne direct audio + head pose | tile-tech R5-3 adds the sub-block rotation on top of XB6 (C44: ~5.2 ms motion-to-ear) and names missing-tiles as XB6's owner | Stays N, paired with R5-3 |
| PW5+PH5 fuel gauge + brownout limit | No hits in V1, v2-docs or other research | Stays N |
| DBG1 cross-tile trace hub | tile-tech 20 (FOveros 2.0 fabric): "one global timestamp domain for the kept end-to-end latency timestamps" | **E**: the timestamp half belongs to tile-tech/kept items; DBG1 keeps only the trace hub |

**Correction to round 31:** TH2's "thermal ping" is not new. Round 12 already measured R = ΔT/ΔP with a 50 W step (LM TIM to ~10 %) and a 500 W ramp for dock contact. Round 31's only addition is running a smaller step (~20 W) on one idle tile so it also works undocked. TH2's value is unchanged, and the round 31 doc now says so.

## Loop results

### TH1 virtual hotspot sensors
- **Push:** the HWTD already reads per-tile activity counters. Turning them into a power map and convolving it with a stored thermal impulse response (calibrated once per SKU from the floorplan model) estimates the peak *between* the V1 sensors every few ms. With stacking, add one sensor per tier.
- **Number:** round 12 estimated a 3-6 K between-sensor miss. Recovering that guard band is worth ~8-16 W on a 119 W CPU block (7-13 %), roughly 2-7 % clock (A).
- **Verdict:** stays E, confidence up a little.

### ST4+ST5 inline storage crypto + crypto-erase
- **Push:** the PSM already holds the BitLocker keys (V1), so the next step is to move the AES-XTS itself inline in the storage path, with per-namespace keys that never leave Pluton.
- **Numbers:**
  - Inline: ~0.07 W at X9's ~24 GB/s and ~0.014 W at phone UFS rates.
  - CPU AES-NI for the same traffic: ~1.4 W and ~0.28 W (A).
  - Crypto-erase drops one key in <1 ms, against ~2.8 min to overwrite 4 TB.
- **Pairing:** with MF4 (RMA black box), crypto-erase proves a device was wiped before service.
- **Verdict:** re-labelled **E** (extends V1 BitLocker key isolation). Value unchanged.

### XB6 Killer S1 ↔ Klangkerne direct audio
- **Push:** the tile-tech C44 chain (~5.2 ms motion-to-ear, below V1's wired 6.4 ms) is the reason to keep it. On the phone it also saves ~0.4-0.5 Wh a day by letting the LP cores stay gated (round 19, S).
- **Verdict:** stays N. It is linked to tile-tech R5-3 so the two are read together.

### PW5+PH5 fuel gauge + brownout limit
- **Push:** the gauge's impedance estimate becomes a live current limit that the HWTD reads before every turbo burst (V8 HyperBOOST is PSU-only and auto-disabled on battery in V1; r55 wording fix). This avoids phone brownouts at cold, low charge (round 11: ~19 W limit at 10 % / 0 °C).
- **Verdict:** stays N. No new number.

### DBG1 trace hub
- **Push:** the trace hub itself captures cross-tile events, compresses them and exports them over CSME out-of-band. It should run on the global timestamp domain that tile-tech already takes from the FOveros 2.0 fabric, rather than define its own.
- **Verdict:** re-labelled **E**, and narrowed to the hub.

## Net effect
- Two items move from N to E (ST4+ST5, DBG1) because V1 or tile-tech already holds half of each.
- One correction to round 31 (TH2 ping).
- No withdrawals.
