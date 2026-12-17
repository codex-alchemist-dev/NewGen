# Eventide families: active-use ledger, browse / video / call (round 4, PROPOSED)

Status: PROPOSED. Round 4, Dec 17 2026. Docs only, product voice, no page plans. `active_ledger.py` (same folder) prints every number here. Tags follow [IDLE-LEDGER.md](IDLE-LEDGER.md): `[source · check]`, with F = Francis, C = coordinator, U = unchecked tile figure, A = estimate made here.

**Headline under test (Francis):** "even the strongest laptops get phone battery life when browsing, watching video or in meetings." HWTD runs the dynamic 0.5–15 W curve, heavily biased to 0.5 W. Nothing here is "envelope gated": HWTD picks every state.

**Machine:** Core Ultra 500 U7 laptop, 4K panel, 4 ZAM stacks, 12 GB Kache, at 40 °C. Druid is off throughout, with no 3D work (Francis ruling). The always-on base is the U7 idle stretch, 26.2 mW (IDLE-LEDGER round 3f). Its 8 mW Wi-Fi idle line is replaced by each case's active Wi-Fi figure, which leaves a base of 18.2 mW.

## 1. Chip power per use

### Browse (4K, 120 Hz, 8% screen damage): about 161 mW

| Part | mW | Source · check |
|---|---|---|
| Arctic Wolf (LPE, V1: Darkmont), page JS and UI | 100 | `A`. It sits inside the coordinator's "light tasks ≤0.15 W per active core" ruling (Arctic Wolf v2-notes). HWTD bursts to turbo for millisecond UI events. |
| Wi-Fi, light page traffic | 20 | `A` |
| Always-on base (stretch, minus Wi-Fi idle) | 18.2 | `IDLE-LEDGER r3f · A` |
| ZAM traffic for page data, about 1 GB/s at 1.2 pJ/bit | 9.6 | 1.2 pJ/bit `F`; rate `A` |
| 2D Kanvas compose | 8.3 | `2DKR r12 · C` browse figure, with the retained part cut to 0.26 mW (`2DKR r13 · U`) |
| Display tile + link, partial updates at 120 Hz | 5 | `A` (Display Hot window: timing core 0.5 mW, link wake ≤100 µs, `Display D11 · U`) |

### 4K60 video in a window, one hour: about 269 mW (248 mW with the Kache ring)

| Part | mW | Source · check |
|---|---|---|
| MFX AV1 decode, 4K60 at 0.25 nJ/px | 124 | `MFX r1 · U` |
| Arctic Wolf, player and buffering | 50 | `A` |
| Wi-Fi, about 25 Mb/s stream | 33 | `A` |
| Always-on base | 18.2 | `IDLE-LEDGER r3f · A` |
| 2D Kanvas compose + source read from ZAM | 17 | `2DKR r14 · U`, 17 mWh per hour. With MFX decoding into a Kache ring this falls to 6.1 mWh/h. |
| MFX frame writes to ZAM | 13.4 | `A` (equal to r14's read; about 3 mW with the Kache ring) |
| Display tile + link, 60 Hz window | 10 | `A` |
| Klangkerne K22 Trickle Playback, headphones | 3.2 | `Klangkerne r10 · U` (speakers: about 16 mW) |

At 1080p the MFX line falls to about 31 mW, and the whole case comes to about 175 mW.

### Video call, 1080p30 sent and received: about 404 mW

| Part | mW | Source · check |
|---|---|---|
| BionzXR encode, 1080p30 at 2.3 nJ/px | 143 | `BionzXR r1 · U` |
| Arctic Wolf, call control | 130 | `A` (the background-sync class, 0.13 W, from the light-task ruling) |
| IPU ISP, 1080p30 at 0.6 nJ/px | 37 | `IPU r3 · U` |
| Wi-Fi, about 4 Mb/s each way, restricted TWT | 30 | `A` |
| Always-on base | 18.2 | `IDLE-LEDGER r3f · A` |
| MFX decode, one 1080p30 stream | 16 | `MFX r1 · U` |
| 2D Kanvas compose, call window | 10 | `A` |
| Display tile + link | 8 | `A` |
| ZAM frame traffic | 5 | `A` |
| Klangkerne Trickle + meeting mics | 4.7 | `Klangkerne r10 · U` (+1–2 mW for 2–4 MEMS mics) |
| GNA echo and noise suppression, under 0.1% duty | 2 | `GNA P2 · U`; duty `A` |

**Read:**
- All three uses sit at or under HWTD's 0.5 W bias point: browse about 0.16 W, video about 0.27 W, call about 0.40 W.
- No GPU runs in any of them. 2D Kanvas, MFX, BionzXR, IPU, Klangkerne and GNA carry the work that the V1 overview gives to the LPE's "sustained operational envelope" ("Video playback, Zoom calls, web browsing, and background tasks").
- The largest single items are fixed-function codecs: MFX for 4K decode and BionzXR for call encode. A call's BionzXR encode is the biggest lever left. The other is the CPU estimate, which needs an Arctic Wolf per-task figure.

## 2. Check against "phone battery life"

**Phone reference (real-world, to verify before any page use).** A current flagship phone has a battery of about 20 Wh and claims about 37–39 h of video playback (Apple iPhone 17 Pro Max class, per [MacRumors](https://www.macrumors.com/2025/09/09/iphone-17-battery-life-comparison/) and [Tom's Guide](https://www.tomsguide.com/phones/iphones/iphone-17-vs-iphone-air-vs-iphone-17-pro-battery-life-heres-how-they-compare)). That is about **0.53 W** average system power. A laptop with a 70 Wh battery matches 38 h at about **1.84 W** of system power.

**Laptop runtime, 70 Wh battery (A), 90% conversion (A), 0.1 W for the rest of the platform (A), and 0.3 W for the camera module in calls (A).** Hours at panel power of 0.5 / 1.0 / 2.0 W:

| Use | Chip | 0.5 W panel | 1.0 W panel | 2.0 W panel |
|---|---|---|---|---|
| Browse | 161 mW | 83 h | 50 h | 28 h |
| 4K video | 269 mW | 73 h | 46 h | 27 h |
| 4K video, Kache ring | 248 mW | 74 h | 47 h | 27 h |
| Video call | 404 mW | 48 h | 35 h | 23 h |

**Read:**
- With a panel at about 1 W or less, the headline holds for browsing and video: 46–50 h against the phone's about 38 h. Calls come to about 35 h, just under it.
- **The panel decides the headline, not the chip.** The chip is 10–20% of system power in every case. Above about 1.3 W of panel power, browsing and video fall below the phone. No V2 doc gives a laptop panel power figure yet. That is the number the headline now depends on.
- The camera module (sensor, about 3–8 nJ/px per the IPU round 3 anchors) sits outside the chip and costs about as much as the whole chip in a call.

## 3. Open

1. Laptop panel power at typical brightness: the deciding figure. It needs an owner, the Display tile or a panel page.
2. Arctic Wolf per-task power for browsing, video and calls. The 50–130 mW here are estimates inside the coordinator's ≤0.15 W ruling.
3. Wi-Fi active power at stream and call rates (Killer S1).
4. Whether calls should encode on MFX (QuickSync Low-Power) instead of BionzXR. V1 gives encode to BionzXR, so this is only a question.
5. Laptop battery capacity per family. 70 Wh is an assumption.
