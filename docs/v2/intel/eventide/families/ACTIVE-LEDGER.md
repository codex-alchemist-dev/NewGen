# Eventide families: active-use ledger, browse / video / call (round 4, PROPOSED)

Status: PROPOSED. Round 4, Dec 17 2026; round 4b reconciles the CPU lines with the Arctic Wolf 0.15 W target (PR 399). Docs only, product voice, no page plans. `active_ledger.py` (same folder) prints every number here. Tags follow [IDLE-LEDGER.md](IDLE-LEDGER.md): `[source · check]`, with F = Francis, C = coordinator, U = unchecked tile figure, A = estimate made here.

**Headline under test (Francis):** "even the strongest laptops get phone battery life when browsing, watching video or in meetings." HWTD runs the dynamic 0.5–15 W curve, heavily biased to 0.5 W. Nothing here is "envelope gated": HWTD picks every state.

**Machine:** Core Ultra 500 U7 laptop, 4K panel, 4 ZAM stacks, 12 GB Kache, at 40 °C. Druid is off throughout, with no 3D work (Francis ruling). The always-on base is the U7 idle stretch, 26.2 mW (IDLE-LEDGER round 3f). Its 8 mW Wi-Fi idle line is replaced by each case's active Wi-Fi figure, which leaves a base of 18.2 mW.

## 1. Chip power per use

### Browse (4K, 120 Hz, 8% screen damage): about 84 mW (106 mW on ad-heavy pages)

| Part | mW | Source · check |
|---|---|---|
| Arctic Wolf (LPE, V1: Darkmont), page JS and UI | 22.5 | 0.15 W per running core `Arctic Wolf v2-notes (PR 399) · C`; duty `A`: 10% background JS and scroll handlers, plus one 1.5 s page load a minute with one core near turbo (0.3 W, `A`). Ad-heavy pages (20%, two loads a minute): 45 mW. |
| Wi-Fi, light page traffic | 20 | `A` |
| Always-on base (stretch, minus Wi-Fi idle) | 18.2 | `IDLE-LEDGER r3f · A` |
| ZAM traffic for page data, about 1 GB/s at 1.2 pJ/bit | 9.6 | 1.2 pJ/bit `F`; rate `A` |
| 2D Kanvas compose | 8.3 | `2DKR r12 · C` browse figure, with the retained part cut to 0.26 mW (`2DKR r13 · U`) |
| Display tile + link, partial updates at 120 Hz | 5 | `A` (Display Hot window: timing core 0.5 mW, link wake ≤100 µs, `Display D11 · U`) |

### 4K60 video in a window, one hour: about 231 mW (210 mW with the Kache ring)

| Part | mW | Source · check |
|---|---|---|
| MFX AV1 decode, 4K60 at 0.25 nJ/px | 124 | `MFX r1 · U` |
| Arctic Wolf, player, DRM and chunk fetch | 12 | 0.15 W `C`; 8% duty `A` |
| Wi-Fi, about 25 Mb/s stream | 33 | `A` |
| Always-on base | 18.2 | `IDLE-LEDGER r3f · A` |
| 2D Kanvas compose + source read from ZAM | 17 | `2DKR r14 · U`, 17 mWh per hour. With MFX decoding into a Kache ring this falls to 6.1 mWh/h. |
| MFX frame writes to ZAM | 13.4 | `A` (equal to r14's read; about 3 mW with the Kache ring) |
| Display tile + link, 60 Hz window | 10 | `A` |
| Klangkerne K22 Trickle Playback, headphones | 3.2 | `Klangkerne r10 · U` (speakers: about 16 mW) |

At 1080p the MFX line falls to about 31 mW, and the whole case comes to about 138 mW.

### Video call, 1080p30 sent and received: about 334 mW

| Part | mW | Source · check |
|---|---|---|
| BionzXR encode, 1080p30 at 2.3 nJ/px | 143 | `BionzXR r1 · U` |
| Arctic Wolf, WebRTC (jitter buffer, packetisation, congestion control) | 60 | 0.15 W `C`; 40% duty `A` |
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
- All three uses sit under HWTD's 0.5 W bias point: browse about 0.08 W, video about 0.23 W, call about 0.33 W.
- No GPU runs in any of them. 2D Kanvas, MFX, BionzXR, IPU, Klangkerne and GNA carry the work that the V1 overview gives to the LPE's "sustained operational envelope" ("Video playback, Zoom calls, web browsing, and background tasks").
- The largest single items are fixed-function codecs: MFX for 4K decode and BionzXR for call encode. A call's BionzXR encode is the biggest lever left.
- **CPU reconciliation (round 4b).** Round 4 booked the browse CPU at 100 mW, as if one Arctic Wolf core ran most of the time. But 0.15 W is the per-core figure *while running*. HWTD gates the cluster between bursts, and Arctic Wolf idles at sub-µW per cluster with a <1 ns gate (V1). So the CPU line is duty × 0.15 W plus page-load bursts: 22.5 mW for browsing, against 100 mW before. Video falls 50 → 12 mW, and the call 130 → 60 mW. The duty figures are estimates and need a measured trace. The 0.15 W running point itself sits inside the coordinator's ruling.

## 2. Check against "phone battery life"

**Phone reference (real-world, to verify before any page use).** A current flagship phone has a battery of about 20 Wh and claims about 37–39 h of video playback (Apple iPhone 17 Pro Max class, per [MacRumors](https://www.macrumors.com/2025/09/09/iphone-17-battery-life-comparison/) and [Tom's Guide](https://www.tomsguide.com/phones/iphones/iphone-17-vs-iphone-air-vs-iphone-17-pro-battery-life-heres-how-they-compare)). That is about **0.53 W** average system power. A laptop with a 70 Wh battery matches 38 h at about **1.84 W** of system power.

**Laptop runtime, 70 Wh battery (A), 90% conversion (A), 0.1 W for the rest of the platform (A), and 0.3 W for the camera module in calls (A).** Hours at panel power of 0.5 / 1.0 / 2.0 W:

| Use | Chip | 0.5 W panel | 1.0 W panel | 2.0 W panel |
|---|---|---|---|---|
| Browse | 84 mW | 92 h | 53 h | 29 h |
| 4K video | 231 mW | 76 h | 47 h | 27 h |
| 4K video, Kache ring | 210 mW | 78 h | 48 h | 27 h |
| Video call | 334 mW | 51 h | 36 h | 23 h |

**Read:**
- With a panel at about 1 W or less, the headline holds for browsing and video: 47–53 h against the phone's about 38 h. Calls come to about 36 h, just under it.
- **The panel decides the headline, not the chip.** After the CPU reconciliation the chip is about 6–17% of system power. The coordinator has asked Display to own the panel figure. Browsing stays above the phone up to about 1.5 W of panel power, and video up to about 1.3 W. No V2 doc gives a laptop panel power figure yet. That is the number the headline now depends on.
- The camera module (sensor, about 3–8 nJ/px per the IPU round 3 anchors) sits outside the chip and costs about as much as the whole chip in a call.

## 3. Open

1. Laptop panel power at typical brightness: the deciding figure. The coordinator has asked the Display tile to own it.
2. Arctic Wolf duty per use (10% browse, 8% video, 40% call here). These are estimates. The 0.15 W per running core is the PR 399 target.
3. Wi-Fi active power at stream and call rates (Killer S1).
4. Whether calls should encode on MFX (QuickSync Low-Power) instead of BionzXR. V1 gives encode to BionzXR, so this is only a question.
5. Laptop battery capacity per family. 70 Wh is an assumption.
