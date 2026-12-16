# Round 7: Atom / Atom Ultra lens: standby, verified boot, throttling, RAS (all proposed)

> **Correction (round 8 pre-pass).** V1 *does* define a screen-off state. Darkmont page: "🌙 Connected Standby — Modern standby with full network connectivity at sub-2W system draw. Instant wake, fresh notifications, zero boot delay." Thread Director page: "Thread Director keeps LPE alive through standby for wake-on-voice and background upkeep — without ever waking a compute tile." GNA: "continuous, microwatt-class signal classification — telemetry, audio events, sensor streams", idle "<1 mW (always-on standby)". So "Doze" is withdrawn as a new state. PH1 is renamed **"Connected Standby, phone-tier budget"**: a proposed per-rail milliwatt budget for Atom/Atom Ultra *inside* V1's Connected Standby (V1 states only the laptop-level "sub-2W" system figure). A2 is re-scoped to sensor I/O, batching and fusion feeding V1's GNA (no new micro-NPU). PH2 now targets cold and OS-update boots only, because Connected Standby already promises "zero boot delay".


Research only, not V2. Model: `round7/atom_phone_model.py`. V1 facts come from the Atom 500 / Atom Ultra 500 family and SKU pages (A9-598VXL, P9-599HF). Labels: **A** = my assumption, **G** = source.

**What V1 says (verbatim facts):**
- Supersaver 0.05 W is "the assured minimum running power while on battery **with the display active**; it is not a full system-off state", giving ~370 h on an 18.5 Wh pack.
- Efficiency 0.3 W gives ~61.7 h.
- Balanced 6 W runs on charger in a passive phone chassis. Performance 10 W runs on charger with a "Phone vapor chamber, throttles under sustained load".
- Unleashed is not exposed. Tj max is 105 °C; the package is 12 × 10 mm.
- LPDDR6X has in-band ECC. Security: Boot Guard, Pluton 2.1, TXT, CET, TME-MK, Key Locker, AMT.
- V1 names Connected Standby (Darkmont page, "sub-2W system draw", laptop framing) but gives no phone-tier milliwatt budget; it never mentions a boot time, a skin-temperature limit, brownout or peak-current handling, or a charger / fuel gauge.

## Findings

| Area | Loop result | Proposed |
|---|---|---|
| **Connected Standby on a phone** | V1 defines Connected Standby at "sub-2W system draw" (Darkmont page). My phone-tier budget estimate is ~19 mW: LPDDR6X self-refresh 8.4, modem DRX 6, Wi-Fi beacons 2, LP Island + PSM 2, hub 0.5 (all A). That is **~41 days** on 18.5 Wh. Adding partial-array self-refresh (4 GB live) and C7 MRAM retention brings it to **~10 mW, ~76 days**. The modem then dominates. | **PH1. Connected Standby, phone-tier budget (extends V1's Connected Standby):** ~10 mW target on Atom/Atom Ultra via PASR on LPDDR6X and LP Island state held in MRAM (C7); V1's LPE (kept alive by Thread Director), GNA and modem DRX stay as V1 describes, and the A2 sensor front-end batches samples into GNA. Every Atom / Atom Ultra SKU. |
| **Correction to round 3** | A2's "+20-54 % standby" treated V1's 0.05 W display-on floor as screen-off standby. | Restate A2's value against V1's Connected Standby: the front-end batches raw sensor samples so GNA and LPE see fewer wake-ups. The gain is real, but the old percentage is withdrawn. |
| **Verified boot time** | Done serially, the chain takes ~262 ms: 96 MB image from UFS 5.0 in 14 ms, SHA-384 in 48 ms, 6 PQ verifies in 0.6 ms, LPDDR training in 200 ms (all A). Crypto is never the bottleneck; memory training is. | **PH2. Instant verified cold/update boot** (round 10: hash-on-read uses UFS 5.0's standard "inline hashing", JEDEC) (Connected Standby already gives "zero boot delay" for ordinary wakes): hash-on-read in the UFS host path (overlapped with the load), C2 PQ verify, and LPDDR6X training values kept in C7 MRAM. Result: **~59 ms** to a verified kernel. Every family, biggest effect on phones. |
| **Thermal throttling** | Lumped phone model (A: 150 g, 4 K/W skin-to-ambient, 45 °C skin limit): sustainable ~5 W. Performance 10 W reaches the skin limit in **~6 min** from cold; 8 W in ~9 min; 6 W in ~16 min. The package is not the limit (8.3 W/cm²). | **PH3. Predictive skin-temperature throttle in the HWTD:** an RC skin model (τ ≈ 9 min) fed by tile DTS and board thermistors, ramping 10 → 5 W smoothly over the last ~60 s instead of a step drop. Every Atom SKU. |
| **Holding V1's Balanced 6 W in a passive phone** | Under my assumed 4 K/W, 6 W sustained would exceed 45 °C skin. V1 says Balanced runs on charger in a passive chassis; it holds if the chassis reaches ≤3.3 K/W. | **PH4. Design requirement** (not a V1 correction): spreading chassis ≤3.3 K/W. A NewGen lineage route is a Ceraluminesium (doped sapphire, k ~35 W/mK vs glass ~1, G-ish) back to spread heat. Francis's call. |
| **Peak-current / brownout** | Not in V1. Phones see battery sag at low charge and in the cold. A 10 W burst at a 3.0 V cutoff is ~3.3 A plus radio peaks. | **PH5. Fast current-limit loop in the HWTD** (µs-class), clipping UHE turbo bursts, radio peaks and Druid / LPNPU peaks before the battery browns out (V8 HyperBOOST itself is auto-disabled on battery in V1, so PH5 never touches it; r54 wording fix). Pairs with D2 (charger / fuel gauge, file 07). |
| **RAS on phones** | V1: in-band ECC on LPDDR6X. Of round 6's list, only scrub (R3, trivial power) and Kache ECC are irrelevant (no Kache here). | Carry **R2 poison** and **R3 patrol scrub** to Atom (in-band ECC makes scrub cheap). No lockstep. Phone-specific: anti-rollback is already in V1. |

## Every-SKU lens
All 49 Atom / Atom Ultra SKUs share the same 0.05 W floor, the same 12 × 10 mm package and the same LPDDR6X-9800, so PH1-PH5 apply uniformly. Per-SKU tuning:
- **PH3 ceiling:** Atom 2-3 W turbo SKUs never reach the skin limit.
- **PH1 PASR size:** scales with LPDDR6X capacity, 28-48 GB.
- **PH5:** matters most on the P9 flagships (UHE up to 5.0 GHz).

> **Update (round 115):** PH2's LPDDR training cache can live in boot flash (the coreboot MRC-cache pattern), MAC'd by the PSM, so PH2 no longer depends on C7 MRAM. dm-verity is the hash-on-read precedent. What UFS 5.0 "inline hashing" does in detail is still unknown (A). See round115/120.
