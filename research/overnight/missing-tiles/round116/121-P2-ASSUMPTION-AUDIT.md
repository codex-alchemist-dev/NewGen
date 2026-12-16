# Round 116: P2 assumption audit (secure biometric mode on LPNPU)

Research only; everything here is proposed. Source: round5/14 (P2). Status **E** (extends V1 PSM Windows Hello hardware root). Confidence 0.8, value 1.60 before this round.

## V1 check first (re-grepped every Intel/Eventide page)
- The PSM tile says: "Windows Hello Hardware Root: Biometric credentials are bound to Pluton hardware. Cloned or VM-based identities cannot forge Hello authentication."
- Only 3 unique biometric hits exist, all on the PSM. **V1 protects the stored credential but names no protected *matching* path.** The face model runs somewhere, but V1 does not say where. P2 fills that gap, so it is an extension and not a re-proposal.
- **Boundary with A9 (r108):** A9 gates every camera frame and the indicator, while P2 isolates the *matching* compute. A9's sealed IR-frame path feeds P2. They are complementary.

## In short
- **All three precedents ship (G):**
  - **Apple:** "A portion of the Secure Neural Engine — protected within the Secure Enclave — transforms this data", and the Secure Enclave "compares that representation to the enrolled facial data". This is the same idea as P2: a protected portion of an NPU.
  - **Microsoft ESS:** "the face algorithm is protected using VBS… an isolated pathway to deliver face data from the camera to the face matching algorithm" (r108 fetch).
  - **Qualcomm Snapdragon 845 SPU:** "a hardware isolated subsystem" for "improved biometrics security used for authentication".
- **One design choice is now explicit.** Apple dedicates a protected *portion* of the NPU. A time-shared LPNPU instead needs a clean secure-mode switch: SRAM and weight-buffer scrub on entry and exit, PSM-keyed weights, and no debug or trace access. DBG1's PSM lock already covers the last point. The scrub is the new requirement (A).
- **ESS limits apply.** ESS face "isn't supported for external camera modules" and needs specific IR cameras and chipsets. So P2 + A9 cover built-in IR cameras only, which matches the ESS model.
- **Re-rank:** confidence goes from 0.8 to 0.85, because Apple's Secure Neural Engine is the same design in shipping form. Value goes from 1.60 to 1.70 (rank_all.out).

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | Matching on a protected NPU partition is practical | **G** | Apple Secure Neural Engine portion inside the Secure Enclave. |
| 2 | OS-isolated face pipeline | **G** | Windows Hello ESS (VBS-isolated algorithm and camera path). |
| 3 | Isolated subsystem for biometrics on a phone SoC | **G** | Qualcomm SPU (Snapdragon 845). |
| 4 | ~0 area | **A** | Mode control, a scrub engine, and PSM key unwrap for weights. Small. |
| 5 | Time-shared LPNPU is safe | **A, new requirement** | Scrub SRAM and buffers on mode switch; deny debug and trace (DBG1 PSM lock). Apple avoids the issue with a dedicated portion. |
| 6 | Only built-in IR cameras | **G-condition** | ESS: "isn't supported for external camera modules". |
| 7 | Templates stay sealed by Pluton | **E (V1)** | V1 Hello hardware root. |

## Changes (proposed)
- P2: add the secure-mode switch rule (scrub plus no debug), or a dedicated LPNPU slice on SKUs where area allows. Which one is Francis's call.

## Sources
- Apple Platform Security, Face ID / Secure Neural Engine (sec067eb0c9e).
- Microsoft Learn, Windows Hello ESS (fetched r108).
- BiometricUpdate (Dec 2017), Snapdragon 845 SPU.

> **Update (round 170):** #5 is grounded by two published attack classes. Whispering Pixels (2024) leaked data through uninitialised GPU registers, so the scrub must cover registers and accumulators. GATEBLEED (MICRO 2025) is a power-gating timing channel in AMX, so P2 must pin LPNPU power and clocks during the match and run in constant time. See round170/175.
