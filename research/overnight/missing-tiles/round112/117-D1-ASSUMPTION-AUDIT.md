# Round 112: D1 assumption audit (content-adaptive refresh governor)

Research only; everything here is proposed. Source: round24/36 (D1). Status **E** (extends V1 Refresh On Demand + TD display coordination). Druid is context only. Puretone is untouched, since D1 changes timing only and never colour.

## V1 check first (re-grepped every Intel/Eventide page)
- The Thread Director page has Refresh On Demand: "The display pipeline drops below the industry's 1Hz floor — to zero. The panel simply does not refresh until content changes."
- The Display tile has "Full Adaptive Sync … iDP native VRR. No upper refresh cap" and "Each of the six possible displays can operate on its own HDR mode and VRR curve." SKU pages list "Full VRR".
- **V1 covers "nothing changed" (ROD) and VRR as a capability. It names no policy for picking a lower rate while content changes slowly** (typing, token streaming, windowed video). D1 is that policy. It stays an extension, not a re-proposal.

## In short
- **The policy is shipping practice (G).**
  - Windows 11 DRR stays at 60 Hz for "email and writing" and will "seamlessly switch to 120 Hz for tasks such as inking and scrolling", to "conserve battery life". It needs a VRR panel and WDDM 3.0.
  - Android's `setFrameRate()` lets apps declare cadence; a 24 Hz video may move the panel from 60 to 120 Hz to avoid pulldown judder.
  - Apple ProMotion does the same on LTPO.
- **What D1 adds is the signal source.** D1 uses the hardware-known 2DKR layer velocity and update cadence instead of OS input-type heuristics (Windows) or app declarations (Android). This works for apps that never call an API. It also gives finer steps (30-48 Hz for typing or streamed tokens, and cadence-locked 24/25/30 or multiples for video) than Windows' 60/120 pair. That part stays S.
- **Two risks remain A:**
  - judder if the governor is late, handled by the same "instant jump on input" Windows uses;
  - a panel-dependent saving, where Samsung's "up to 22 %" is a vendor maximum.
- **Re-rank:** confidence goes from 0.7 to 0.75. The governor concept and its judder handling ship in Windows and Android; only the hardware signal is new. Value goes from 1.87 to 2.00, and D1 moves above AUD2 (1.90).

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | Lower refresh during light content saves panel power | **G** | Windows DRR's stated purpose is battery. |
| 2 | Instant jump to full rate on input avoids visible lag | **G** | Windows DRR switches seamlessly to 120 Hz for inking and scrolling. |
| 3 | Cadence-locked video rates avoid judder | **G** | Android: FIXED_SOURCE hint; pulldown "will result in judder" otherwise. |
| 4 | 2DKR knows per-layer velocity and cadence in hardware | **S** | It is a compositor, so the data exists. Exposing it to HWTD is the NewGen step. |
| 5 | 30-48 Hz is smooth enough for typing / token streaming | **A** | Caret and text appear in steps anyway. Pointer motion triggers the jump. |
| 6 | Saving size | **A** | Panel-dependent; "up to 22 %" is a vendor maximum (r24). |
| 7 | Mode switches are seamless | **G-condition** | Android warns that some panels black out on mode switches. D1 must use VRR (no mode change), which V1's "Full VRR" provides. |

## Changes (proposed)
- Add the condition: D1 only steps within a VRR range (no mode switches), with the input-jump rule as in Windows DRR.

## Sources
- Microsoft DirectX blog, "Dynamic refresh rate – Get the best of both worlds".
- Android Developers, "Frame rate" guide (setFrameRate).
- V1 Thread Director and Display tile pages (repo).

> **Update (round 167):** #6 now has system-level grounding. LG's 1-120 Hz content-adaptive LCD shipped in 2026 (claimed 48 % battery efficiency), and the XPS 14 ran 43 h of light browsing on 70 Wh. Most of that saving is static content, which is V1 ROD's territory. D1's differentiator is pre-composition lead time. Proposed: D1 hints the panel over eDP/iDP and the panel handles static content. See round167/172.
