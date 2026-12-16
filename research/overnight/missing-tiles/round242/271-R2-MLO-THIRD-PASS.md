# Round 242: R2 third pass (MLO link parking at low load; radio R2, not RAS R2)

Item: R2, rank 41, value 0.80, conf 0.8. No separate second-pass doc exists; this works from the r133 audit (round133/138).

## Movable assumption
r133 §3: EMLSR chain switching is sub-ms (A). If switching were slow, a wrong "low load" guess would hurt V1's "sub-30ms gaming latency" and R2's gaming exemption would have to widen.

## Fresh sources (G)
- Linux `include/linux/ieee80211.h` patch (Qualcomm, linux-wireless, v5, 27 Mar 2025), fetched. It decodes the 802.11be EML Capabilities fields:
  - EMLSR **padding delay** 32-256 µs (32 x 2^(n-1));
  - EMLSR **transition delay** 16-256 µs (16 x 2^(n-1));
  - transition timeout in TUs (128 x 2^(n-1)).
- RTINGS, "The Disappointing Truth About Wi-Fi 7" (Feb 2026): only the meta summary loaded ("shallow implementations and marketing that oversells the hardware"). Not used as evidence beyond that line.

## What it changes
- EMLSR switching is bounded by the standard at **<=256 µs + <=256 µs**, so well under 1 ms. A -> G. A wrong low-load guess costs <0.6 ms per burst in EMLSR, ~50x inside the 30 ms gaming budget. Re-adding a fully parked link (ms, A) is the only slower case, so R2 parks to EMLSR first and fully removes links only on long idle.
- Reach caveat (A): if real clients ship shallow MLO (often EMLSR-only), STR is rarely active and R2 has less to park. That was already priced into impact 1.0.
- Reliability rule (Francis, 16 Dec): R2 is a power policy with no derating; the gaming band never parks. Compliant.
- No re-rank. Conf stays 0.8.
