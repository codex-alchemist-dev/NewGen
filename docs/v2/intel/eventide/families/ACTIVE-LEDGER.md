> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

# Eventide families: active-use ledger, browse / video / call (round 4, PROPOSED)

Status: PROPOSED. Round 4, Dec 17 2026; round 4b reconciles the CPU lines with the Arctic Wolf 0.15 W target (PR 399); round 4c rebuilds the Wi-Fi lines from the Killer S1 docs and records the search for a measured CPU duty source; round 4d replaces the assumed panel power with the Display tile's own figures (PR 624); round 4e itemises every system line and adds 14" and 99 Wh cases; round 4g uses Media round 8's call path and a sourced camera module (PR 673); round 4f folds in Media round 5 (PR 639: MFX M1/M2/M4, BionzXR B1+B2), adds the missing reference-read line, and uses Display round 10's 4K video panel figure (PR 650). Docs only, product voice, no page plans. `active_ledger.py` (same folder) prints every number here. Tags follow [IDLE-LEDGER.md](IDLE-LEDGER.md): `[source · check]`, with F = Francis, C = coordinator, U = unchecked tile figure, A = estimate made here. Round 4h (Dec 18) rebases on the round 3h deep idle and itemises the whole laptop (section 2c). Round 4i (Dec 18) ties each panel line to its Display V2 row and refresh on demand (section 2d). Round 4j (Dec 18) folds in ZAM M1, adopted by Francis (section 2e).

**Headline under test (Francis):** "even the strongest laptops get phone battery life when browsing, watching video or in meetings." HWTD runs the dynamic 0.5–15 W curve, heavily biased to 0.5 W. Nothing here is "envelope gated": HWTD picks every state.

**Machine:** Core Ultra 500 U7 laptop, 4K panel, 4 ZAM stacks, 12 GB Kache, at 40 °C. Druid is off throughout, with no 3D work (Francis ruling). The always-on base is the U7 idle stretch, 26.2 mW (IDLE-LEDGER round 3f). Its 8 mW Wi-Fi idle line is replaced by each case's active Wi-Fi figure, which leaves a base of 18.2 mW.

## 1. Chip power per use

### Browse (4K, 120 Hz, 8% screen damage): about 73 mW (95 mW on ad-heavy pages)

| Part | mW | Source · check |
|---|---|---|
| Arctic Wolf (LPE, V1: Darkmont), page JS and UI | 22.5 | 0.15 W per running core `Arctic Wolf v2-notes (PR 399) · C`; duty `A`: 10% background JS and scroll handlers, plus one 1.5 s page load a minute with one core near turbo (0.3 W, `A`). Ad-heavy pages (20%, two loads a minute): 45 mW. |
| Wi-Fi: TWT idle 8 + 2 Mb/s + 50 wakes/s | 9.2 | model in section 1a |
| Always-on base (stretch, minus Wi-Fi idle) | 18.2 | `IDLE-LEDGER r3f · A` |
| ZAM traffic for page data, about 1 GB/s at 1.2 pJ/bit | 9.6 | 1.2 pJ/bit `F`; rate `A` |
| 2D Kanvas compose | 8.3 | `2DKR r12 · C` browse figure, with the retained part cut to 0.26 mW (`2DKR r13 · U`) |
| Display tile + link, partial updates at 120 Hz | 5 | `A` (Display Hot window: timing core 0.5 mW, link wake ≤100 µs, `Display D11 · U`) |

### 4K60 video in a window, one hour: about 209 mW (188 mW with the Kache ring), round 4e. Current: 162 mW, see section 2a

| Part | mW | Source · check |
|---|---|---|
| MFX AV1 decode, 4K60 at 0.25 nJ/px | 124 | `MFX r1 · U` |
| Arctic Wolf, player, DRM and chunk fetch | 12 | 0.15 W `C`; 8% duty `A` |
| Wi-Fi: TWT idle 8 + 25 Mb/s + 10 wakes/s | 10.9 | model in section 1a |
| Always-on base | 18.2 | `IDLE-LEDGER r3f · A` |
| 2D Kanvas compose + source read from ZAM | 17 | `2DKR r14 · U`, 17 mWh per hour. With MFX decoding into a Kache ring this falls to 6.1 mWh/h. |
| MFX frame writes to ZAM | 13.4 | `A` (equal to r14's read; about 3 mW with the Kache ring) |
| Display tile + link, 60 Hz window | 10 | `A` |
| Klangkerne K22 Trickle Playback, headphones | 3.2 | `Klangkerne r10 · U` (speakers: about 16 mW) |

At 1080p the MFX line falls to about 31 mW, and the whole case comes to about 116 mW.

### Video call, 1080p30 sent and received: about 315 mW, round 4e. Current: 199 mW, see section 2a

| Part | mW | Source · check |
|---|---|---|
| BionzXR encode, 1080p30 at 2.3 nJ/px | 143 | `BionzXR r1 · U` |
| Arctic Wolf, WebRTC (jitter buffer, packetisation, congestion control) | 60 | 0.15 W `C`; 40% duty `A` |
| IPU ISP, 1080p30 at 0.6 nJ/px | 37 | `IPU r3 · U` |
| Wi-Fi: TWT idle 8 + 8 Mb/s + 100 wakes/s, restricted TWT | 10.9 | model in section 1a |
| Always-on base | 18.2 | `IDLE-LEDGER r3f · A` |
| MFX decode, one 1080p30 stream | 16 | `MFX r1 · U` |
| 2D Kanvas compose, call window | 10 | `A` |
| Display tile + link | 8 | `A` |
| ZAM frame traffic | 5 | `A` |
| Klangkerne Trickle + meeting mics | 4.7 | `Klangkerne r10 · U` (+1–2 mW for 2–4 MEMS mics) |
| GNA echo and noise suppression, under 0.1% duty | 2 | `GNA P2 · U`; duty `A` |

**Read:**
- All three uses sit under HWTD's 0.5 W bias point: browse about 0.07 W, video about 0.21 W, call about 0.32 W.
- No GPU runs in any of them. 2D Kanvas, MFX, BionzXR, IPU, Klangkerne and GNA carry the work that the V1 overview gives to the LPE's "sustained operational envelope" ("Video playback, Zoom calls, web browsing, and background tasks").
- The largest single items are fixed-function codecs: MFX for 4K decode and BionzXR for call encode. A call's BionzXR encode is the biggest lever left.
- **CPU reconciliation (round 4b).** Round 4 booked the browse CPU at 100 mW, as if one Arctic Wolf core ran most of the time. But 0.15 W is the per-core figure *while running*. HWTD gates the cluster between bursts, and Arctic Wolf idles at sub-µW per cluster with a <1 ns gate (V1). So the CPU line is duty × 0.15 W plus page-load bursts: 22.5 mW for browsing, against 100 mW before. Video falls 50 → 12 mW, and the call 130 → 60 mW. The duty figures are estimates and need a measured trace. The 0.15 W running point itself sits inside the coordinator's ruling.

## 1a. Radio and CPU sources (round 4c)

**Wi-Fi line, rebuilt from the Killer S1 docs.** Wi-Fi = TWT idle (8 mW, the idle stretch line) + traffic × energy per bit + service-period wakes × energy per wake.

| Input | Value | Source · check |
|---|---|---|
| Energy per bit | 0.11 nJ/bit, from "5 Gbps upload ~0.55 W". RX is assumed to cost no more than TX. | `Killer r3 §6` (decided T2 simulation) · `C`; RX `A` |
| Energy per TWT wake | 20 µJ. Older phone chips (2013–15) were measured at 40–220 µJ per frame ([WoWMoM 2016](https://cse.buffalo.edu/faculty/dimitrio/publications/wowmom16.pdf)). | `A` |
| Traffic and wakes | Browse 2 Mb/s, 50 wakes/s (20 ms for responsiveness). Video 25 Mb/s, 10 wakes/s (buffered). Call 8 Mb/s, 100 wakes/s (10 ms, restricted TWT). | `A` |
| V1 anchor | Full dual-chip Wi-Fi 7 "~800–1200 mW". It applies only at multi-Gb/s rates. These uses run at under 0.5% airtime. | `V1` |

Result: browse 9.2, video 10.9 and call 10.9 mW, against 20 / 33 / 30 mW in round 4. At 100 µJ per wake: 13.2 / 11.8 / 18.9 mW. Wake energy matters most for the call, because of its 100 wakes a second.

The phone-era measurements show why TWT matters. Those chips held a 200 ms power-save tail after each burst, at hundreds of milliwatts (same WoWMoM 2016 paper). TWT schedules the wake instead of idling through a tail. Wi-Fi TWT is real Wi-Fi 6 and later; Killer r3 already uses restricted TWT for latency traffic.

**CPU duty: no public measured trace found.** I searched twice for a per-workload measured CPU duty or power trace (browse, video, call) and found nothing usable. The closest source is Intel telemetry over 1 million PCs ([arXiv 2602.22339](https://arxiv.org/html/2602.22339v1)), which gives only daily average package power (6.4 W, US mean), not per-workload duty. The duty figures here (10% browse, 8% video, 40% call) therefore stay `A`. Two ways to get a real source:
- Ask the Arctic Wolf thread to run its workload model against V1's workload map. V1's overview lists these uses as the LPE envelope.
- Take a published Windows ETW or Chrome trace, if Francis wants a real-world anchor.

## 2. Check against "phone battery life"

**Phone reference (real-world, to verify before any page use).** A current flagship phone has a battery of about 20 Wh and claims about 37–39 h of video playback (Apple iPhone 17 Pro Max class, per [MacRumors](https://www.macrumors.com/2025/09/09/iphone-17-battery-life-comparison/) and [Tom's Guide](https://www.tomsguide.com/phones/iphones/iphone-17-vs-iphone-air-vs-iphone-17-pro-battery-life-heres-how-they-compare)). That is about **0.53 W** average system power. A laptop with a 70 Wh battery matches 38 h at about **1.84 W** of system power.

**Headline hours per use (round 4e), with every system line itemised.**

System power = chip + panel + the lines below, divided by the PMIC and battery-path efficiency.

| System line (non-chip, non-panel) | Browse | 4K video | Call | Source · check |
|---|---|---|---|---|
| Panel, 16" (14" is about 20% lower) | 0.47 W | 0.43 W | 0.47 W | `Display PR 624 · C`. The video figure is the 8K value; no 4K video figure is given. |
| SSD, NVMe low-power state with occasional reads | 10 mW | 10 mW | 10 mW | `A` |
| Embedded controller, touchpad, keyboard scan | 15 mW | 15 mW | 15 mW | `A` |
| Sensors: lid, accelerometer, ambient light | 2 mW | 2 mW | 2 mW | `A` |
| USB-PD controller, board leakage, clocks | 10 mW | 10 mW | 10 mW | `A` |
| Camera module (image sensor) | — | — | 300 mW | `A` (IPU round 3 anchors: 3–8 nJ/px for the sensor) |
| Speakers | in chip line (headphones 3.2 mW) | same | same | `Klangkerne r10 · U`. Speakers add 12.8 mW (16 mW total). |
| Keyboard backlight | off | off | off | `A`. On adds about 150 mW. |
| Fan | off (fanless at these powers) | off | off | `A` |
| PMIC and battery-path loss, 90% efficiency | 64 mW | 75 mW | 125 mW | `A` (16" figures) |

The round 4 lump of 0.1 W for "rest of platform" is replaced by these lines, which sum to 37 mW before conversion loss.

Round 4e table. Section 2a supersedes its video and call rows (Media round 5 cuts, reference reads, 0.40 W 4K video panel).

| Use | Chip | System load 16" / 14" | **16", 70 Wh** | **14", 70 Wh** | **16", 99 Wh** | **14", 99 Wh** | vs phone (~38 h) |
|---|---|---|---|---|---|---|---|
| Browse | 73 mW | 0.58 / 0.49 W | **109 h** | **130 h** | **154 h** | **183 h** | 2.9–4.8× |
| 4K video | 209 mW | 0.68 / 0.59 W | **93 h** | **107 h** | **132 h** | **151 h** | 2.4–4.0× |
| 4K video, Kache ring | 188 mW | 0.65 / 0.57 W | **96 h** | **111 h** | **136 h** | **157 h** | 2.5–4.1× |
| Video call | 315 mW | 1.12 / 1.03 W | **56 h** | **61 h** | **79 h** | **87 h** | 1.5–2.3× |

Variants, 16" with 70 Wh:
- Keyboard backlight on: browse 86 h, video 76 h, call 50 h.
- Speakers instead of headphones: video 91 h, call 56 h.

The 99 Wh case is the common airline-carry ceiling for laptop batteries (under 100 Wh). The battery sizes themselves are `A`, because no V2 doc sets a per-family battery.

The table below keeps the round 4 panel sensitivity. It still uses the old 0.1 W "rest of platform" lump and is kept only to show how runtime moves with panel power. The headline tables above and in section 2a do not contain the lump, and the PMIC loss line is shown for information only: it is already inside the 90% division, not added on top.

**Laptop runtime, 70 Wh battery (A), 90% conversion (A), 0.1 W for the rest of the platform (A), and 0.3 W for the camera module in calls (A).** Hours at panel power of 0.5 / 1.0 / 2.0 W:

| Use | Chip | 0.5 W panel | 1.0 W panel | 2.0 W panel |
|---|---|---|---|---|
| Browse | 73 mW | 94 h | 54 h | 29 h |
| 4K video | 209 mW | 78 h | 48 h | 27 h |
| 4K video, Kache ring | 188 mW | 80 h | 49 h | 28 h |
| Video call | 315 mW | 52 h | 37 h | 23 h |

**Read:**
- **Against a flagship phone:** With the Display tile's own panel figures and every system line itemised, a 16" laptop on 70 Wh gets about 109 h of browsing, 105 h of 4K video (section 2a) and 86 h of video calls (section 2b), all with no V1 change, against about 38 h of video on a flagship phone. That is 2.3–2.9× the phone on 16"/70 Wh, and up to 4.8× on 14"/99 Wh. Narrow mode (0.27–0.41 W, Display PR 624) adds more.
- **The panel is still the largest item**, at 0.40–0.47 W (Display rounds 8–10), against a chip of 0.07–0.20 W (section 2a). The camera module is next in calls. The panel comes in under half the 1 W the round 4 check assumed, so the earlier 1 W rows were pessimistic. Browsing stays above the phone up to about 1.5 W of panel power, and video up to about 1.3 W. The headline now depends on the shipped panels matching Display's figures, and on brightness: Display D44 gives 0.74 W at 350 nits for 16" office documents.
- The camera module (sensor, about 3–8 nJ/px per the IPU round 3 anchors) sits outside the chip and costs about as much as the whole chip in a call.

## 2a. Media round 5 cuts and the 4K video panel (round 4f)

Two columns. **A is the default: no V1 change.** B adds the options that change a V1 figure, which are Francis's to rule on.

| Line | A: no V1 change (default) | B: Francis options | Source |
|---|---|---|---|
| MFX 4K60 AV1 decode | **93 mW** (M1: decode lanes at 0.65 V) | **45 mW** (M2: lanes built to the 2021 precedent, 0.12 nJ/px, plus M1) | MFX ROUND5-4K60-CUT `[U]`. M2 is a V1 change: the AV1 8K120 peak becomes about 0.48 W in place of 1.0 W. |
| MFX reference-frame reads (new line; it was missing) | **29 mW** from ZAM (3.0 GB/s at 1.2 pJ/bit) | same | MFX ROUND5-4K60-CUT `[U]` |
| Reference reads with the Kache ring | **5.7 mW** (M4: references held in Kache, lossless compression −40% `A`) | same | M4 is not a V1 change. It is data placement. |
| MFX 1080p30 decode in a call | 11.7 mW (M1 ratio applied, `A`) | 5.6 mW (M2 ratio, `A`) | scaled from the 4K60 cut |
| BionzXR 1080p30 call encode | **31 mW** (B1: one core at 0.25 V, plus B2: call preset) | same | BionzXR ROUND5-CALL-ENCODE-CUT `[U]`. B2's quality loss per bit is still to be measured (BX-8). |
| Panel, 4K video, 16" | 0.40 W (Display round 10, routes) | same | Display README round 10 (PR 650) `[U]`. Replaces the 8K 0.43 W stand-in. |

**Chip power:**

| Use | Round 4e | **A: no V1 change** | B: Francis options |
|---|---|---|---|
| Browse | 73 mW | 73 mW | 73 mW |
| 4K video, frames in ZAM | 209 mW (no reference reads counted) | **207 mW** | 159 mW |
| 4K video, Kache ring + M4 references | 188 mW (no reference reads counted) | **162 mW** | 114 mW |
| Video call | 315 mW | **199 mW** | 193 mW |

The video line barely moves in column A because the cut (124 to 93 mW) is offset by the 29 mW of reference reads that the ledger had left out. The Kache ring now carries both the frame writes and the references, so it is the better default: 162 mW.

How these match Media's own figures: Media quotes about 231 mW falling to about 152 mW (158 mW with reference reads), and the call falling from about 334 to about 222 mW. Those start from older totals. The cuts are the same size here: video B with frames in ZAM is 159 mW, and the call drops by 116 mW (112 from the encode, 4 from the decode).

**Runtime, itemised system lines, 90% conversion (`A`), batteries `A`:**

| Use | 16", 70 Wh (A / B) | 14", 70 Wh | 16", 99 Wh | 14", 99 Wh |
|---|---|---|---|---|
| Browse | **109 h** | **130 h** | **154 h** | **183 h** |
| 4K video, frames in ZAM | **98** / 106 h | **112** / 122 h | **138** / 150 h | **158** / 173 h |
| 4K video, Kache ring + M4 | **105** / 114 h | **121** / 134 h | **149** / 162 h | **172** / 189 h |
| Video call | **63** / 63 h | **69** / 70 h | **89** / 89 h | **98** / 98 h |

In a call, the chip (about 0.2 W) is now smaller than the camera module (0.3 W `A`) and the panel (0.47 W). Section 2b supersedes the call row. The phone check now reads 1.7–2.9× a flagship phone's ~38 h on 16"/70 Wh (call to browse) and up to 4.8× on 14"/99 Wh, all in column A.

## 2b. Call path under 30 mW and a sourced camera module (round 4g)

Media round 8 (IPU ROUND8-CALL-PATH-30MW, PR 673) replaces two call lines. None of these routes changes a V1 figure.
- **Call path, 19.8 mW at 0.25 V (14.1 mW at 0.20 V).** It contains:
  - the camera link receiver, 3.9 mW, a line that was missing before;
  - the call-mode ISP;
  - LPNPU person segmentation;
  - BionzXR ROI encode.

  It replaces IPU 37.3 + BionzXR 31 mW. `[Media r8 · U]`
- **Same-die handoff (C5):** IPU to BionzXR on 06E. ZAM frame traffic falls from 5 to about 1 mW. `[Media r8 · U]`
- **Camera module: 82.2 mW, OmniVision OV02C, active** ([product brief](https://www.ovt.com/wp-content/uploads/2022/01/OV02C-PB-v1.0-WEB.pdf)). It replaces the 300 mW assumption. The brief states no mode; the sensor's top mode is 1080p60, so this is an upper bound for 1080p30. `[real part · U]`

| Call case (16" panel 0.47 W, system lines 37 mW, 90% conversion) | Chip | Camera | 16", 70 Wh | 14", 70 Wh | 16", 99 Wh | 14", 99 Wh |
|---|---|---|---|---|---|---|
| Round 4f, column A | 199 mW | 300 mW (A) | 63 h | 69 h | 89 h | 98 h |
| Round 8 path at 0.25 V, old camera | 146 mW | 300 mW (A) | 66 h | 73 h | 93 h | 104 h |
| **Round 8 path at 0.25 V, OV02C** | **146 mW** | **82 mW** | **86 h** | **98 h** | **121 h** | **139 h** |
| Round 8 path at 0.20 V, OV02C | 141 mW | 82 mW | 86 h | 99 h | 122 h | 140 h |

- **Check against Media's figures.** Media gets 151 mW and 85 h / 120 h. Media started from the round 4e call, which has no round 5 M1 cut on the 1080p30 decode. That cut removes about 4 mW, which accounts for the difference.
- **The camera decided the gain.** With the 300 mW assumption, even a 0 mW media path stops near 67 h. With the sourced sensor, the call reaches 86 h on 16"/70 Wh, about 2.3× the phone's ~38 h.
- **The 0.20 V point adds little.** It gains under 1 h, so 0.25 V is the default.

## 2c. The whole laptop, itemised (round 4h)

The review asked what the headline hours mean in watts. Round 4h also moves the active base onto the round 3h deep idle. It takes the Killer wake energy from Killer round 4 (about 60 µJ per wake, `U`; the old 20 µJ was `A`) and Klangkerne's round 11 Trickle (about 1.25 mW; the old figure was 3.2). Every row below has no V1 change.

**Hours (whole laptop, panel figures from Display round 10, batteries `A`):**

| Use | Chip | 16", 70 Wh | 14", 70 Wh | 16", 99 Wh | **14", 99 Wh** |
|---|---|---|---|---|---|
| Browse | 57 mW | 112 h | 134 h | 158 h | **190 h** |
| 4K video, Kache ring | 143 mW | 109 h | 126 h | 154 h | **178 h** |
| Video call | 131 mW | 88 h | 101 h | 124 h | **142 h** |

**Where the watts go.** Each figure is drawn from the battery, so it includes the 10% conversion loss.

| Line | Browse, 14" 99 Wh | Call, 14" 99 Wh | Browse, 16" 70 Wh | Video, 16" 70 Wh | Call, 16" 70 Wh |
|---|---|---|---|---|---|
| **Battery draw** | **522 mW → 190 h** | **695 mW → 142 h** | **627 mW → 112 h** | **644 mW → 109 h** | **800 mW → 88 h** |
| Panel (Display round 10) | 376 (72%) | 376 (54%) | 470 (75%) | 400 (62%) | 470 (59%) |
| Chip | 57 (11%) | 131 (19%) | 57 (9%) | 143 (22%) | 131 (16%) |
| Camera module (OV02C) | — | 82 (12%) | — | — | 82 (10%) |
| SSD, low-power state `A` | 10 | 10 | 10 | 10 | 10 |
| EC, touchpad, keyboard scan `A` | 15 | 15 | 15 | 15 | 15 |
| Sensors `A` | 2 | 2 | 2 | 2 | 2 |
| USB-PD, board, clocks `A` | 10 | 10 | 10 | 10 | 10 |
| PMIC and battery path, 10% `A` | 52 | 70 | 63 | 64 | 80 |

**Chip lines (mW):**

| Line | Browse | 4K video | Call |
|---|---|---|---|
| Always-on base (deep idle 8.6 less Killer idle 1.5, which moves to the Wi-Fi line) | 7.1 | 7.1 | 7.1 |
| Arctic Wolf LPE (duty × 0.15 W, PR 399) | 22.5 | 12.0 | 60.0 |
| Wi-Fi (idle 1.5 + 0.11 nJ/bit + 60 µJ per wake) | 4.7 | 4.8 | 8.4 |
| ZAM traffic | 9.6 | — (Kache ring) | 1.0 |
| 2D Kanvas compose | 8.3 | 6.1 | 10.0 |
| Display tile + link | 5.0 | 10.0 | 8.0 |
| MFX decode (M1) | — | 93.0 | 11.6 |
| MFX references (Kache, M4) + frame writes | — | 5.7 + 3.0 | — |
| Call path (camera link receiver, ISP, segmentation, ROI encode) | — | — | 19.8 |
| Klangkerne (Trickle, plus mics in calls) | — | 1.25 | 2.75 |
| GNA (echo, noise) | — | — | 2.0 |
| **Total** | **57.2** | **143.0** | **130.7** |

**Read:**
- **The panel is the battery life.** It takes 54–75% of the draw in every case. The chip takes 9–22%, and the rest of the board, all assumed, takes about 6%.
- **What would make it miss.** The figures depend on four things holding:
  - the shipped panels hitting Display's figures (at 350 nits, 16" office work is 0.74 W per D44, which costs about a third of the hours);
  - a 90% conversion path at half a watt, which is hard (`A`);
  - the board lines at 37 mW (`A`);
  - the batteries (`A`).
- **The whole laptop draws 0.52–0.80 W.** That is a phone's average system power (~0.53 W, section 2) on a 14" laptop browsing, and about 1.5× it on a 16" laptop in a call.

## 2d. Panel lines tied to Display V2 (round 4i)

The review asked which panel figure the hours use, and how it ties to refresh on demand. Every panel line now names its row in the Display tile's own table: README round 10, routes, PR 650 `[U]`.
- **Which row.** Each use takes a 4K panel row:
  - Browse and call use "4K, office, light documents, 200 nits": 0.47 W on 16", 0.37 W on 14".
  - Video uses "4K, full-screen video, 24 fps, 300 nits": 0.40 W on 16", 0.32 W on 14".
- **Refresh on demand.** Each Display row carries its own refresh assumption: about 3 full frames a second for office (P1, refresh on demand), and 24 fps for video. A full 4K SDR frame costs 373 µJ (15 pJ × 3 writes). Here that refresh part is swapped for each use's own damage rate. Light and the 0.05 W electronics stay as Display gives them.

| Use | Display row | Refresh in the row | This use's refresh | **Panel, 16"** | Panel, 14" |
|---|---|---|---|---|---|
| Browse, 4K at 120 Hz, 8% damage | office, 200 nits | 1.1 mW | 3.6 mW (9.6 frames/s) | **472 mW** | 372 mW |
| 4K60 video | video 24 fps, 300 nits | 9.0 mW | 22.4 mW (60 fps, full screen: an upper bound for a window) | **413 mW** | 333 mW |
| Video call | office, 200 nits | 1.1 mW | 2.8 mW (30 fps on a quarter of the screen) | **472 mW** | 372 mW |

- **The panel is light.** Refresh is 1–5% of it, because refresh on demand writes only what changes. A still page at 0 Hz drops refresh to the Display tile's ≈41 µW hold, but the 0.47 W of light stays. 0 Hz removes refresh, not light (Display round 10).

**Hours, round 4i (replaces 2c's hours; chip lines unchanged):**

| Use | 16", 70 Wh | 14", 70 Wh | 16", 99 Wh | **14", 99 Wh** |
|---|---|---|---|---|
| Browse | 111 h | 135 h | 157 h | **191 h** |
| 4K video, Kache ring | 106 h | 123 h | 150 h | **174 h** |
| Video call | 87 h | 101 h | 123 h | **143 h** |

**Brightness decides it** (Display D44, 16" office documents, routes; light plus 0.05 W electronics). Browsing on 16"/70 Wh gives:
- 100 nits: **178 h**
- 200 nits: **112 h**
- 350 nits: **71 h**

The headline assumes 200 nits for office work and 300 nits for video (Display's rows).

## 2e. ZAM M1 adopted (round 4j)

Francis adopted ZAM M1 (the IGZO access cell). In active use it changes only the always-on base: ZAM idle on U7 goes from 3.4 to 3.3 mW, so the base goes from 8.6 to 8.5 mW (IDLE-LEDGER round 3j; ZAM PR 715). M1 leaves ZAM's timings and access energy as they were (ZAM round 8 §4), so the page and frame traffic lines stay.

| Use (U7) | Chip | 16" / 70 Wh | 14" / 70 Wh | 16" / 99 Wh | 14" / 99 Wh |
|---|---|---|---|---|---|
| Browse | 57.1 mW | 111 h | 135 h | 157 h | 191 h |
| 4K video, Kache ring | 142.9 mW | 106 h | 123 h | 150 h | 174 h |
| Video call | 130.6 mW | 87 h | 101 h | 123 h | 143 h |

`[this doc · A; active_ledger.py round 4j]`. The hours are those of round 4i to the hour; each gains under 0.1 h. The battery story is set by the panel, not by ZAM. M1's gain is in hot idle: a laptop left asleep in a hot car or bag.

## 2f. V1 SKU-page audit (round 3k, Dec 18)

The battery cases use the Core Ultra U7, which V1 builds on ZAM with an LPNPU (88 TOPS per the V1 family text, which wins over the SKU page's 28: Francis, Dec 18; the Sentinel figure used here does not depend on TOPS). The audit changes none of its lines. No Atom, Atom Ultra or Core i500 battery case is modelled yet. Atom's commodity LPDDR6X adds about 14–15 mW at room temperature; Core i500's conventional DDR6 (family page) adds about 0.2 W for 32 GB (IDLE-LEDGER rounds 3k–3l).

## 3. Open

1. Panel power: Display owns it (PRs 624, 650). The 4K video figure (0.40 W) is in from round 10. Still open: panel power at higher brightness (Display D44 gives 0.74 W at 350 nits for 16" office documents).
2. Arctic Wolf duty per use (10% browse, 8% video, 40% call here). These are estimates. The 0.15 W per running core is the PR 399 target.
3. Wi-Fi: E_wake per TWT service period (20 µJ assumed) and RX energy per bit. These need Killer S1 figures. The model is in section 1a.
4. Whether calls should encode on MFX (QuickSync Low-Power) instead of BionzXR. V1 gives encode to BionzXR, so this is only a question.
5. Laptop battery capacity per family. 70 Wh is an assumption.

## 4. V1 restored (Dec 18 audit)

Restored from the V1 audit (Dec 18, [V1-AUDIT.md](V1-AUDIT.md) §5); coordinator-approved. V1 facts, not proposals.

### 4a. V1's own battery hours beside V2 (audit M2)

V1's hours are **package power only**, with the screen dimmed or excluded. The V2 hours in section 2c are the **whole laptop with the panel**. The two are not like for like. Both are kept so the gap is visible.

| Source | Case | V1 package W | V1 hours |
|---|---|---|---|
| V1 SKU AFFINITY, Supersaver | Laptops, 70 Wh, screen dimmed | 0.5 W | ~140 h |
| V1 SKU, Efficiency | C9 | 1.7 W | ~41.2 h |
| V1 SKU, Efficiency | I9-594HX | 1.8 W | ~38.9 h |
| V1 SKU, Efficiency | U7-574H | 2.4 W | ~29.2 h |
| V1 SKU, Efficiency | U9-595HX | 3.1 W | ~22.6 h |
| V1 SKU, Efficiency | X9-599HKX | 5.7 W | ~12.3 h |
| V1 SKU, phones | 18.5 Wh | 0.05 W / 0.3 W | ~370 h / ~61.7 h |

V2 (rejected round 4j, U7, whole laptop): 16" / 70 Wh gives 111 / 106 / 87 h and 14" / 99 Wh gives 191 / 174 / 143 h, for browse / video / call. Compared with V1:

- V1 Supersaver at 0.5 W package gives 140 h, which falls between the V2 browse figures: 111 h for the 70 Wh laptop and 191 h for the 99 Wh one.
- The V2 whole-laptop figures beat V1's U7 Efficiency hours (~29 h) by 3 to 6.5 times.

### 4b. Arctic Wolf ~0.15 W vs V1 Darkmont 0.18 W (audit M3): quoted clash, Francis decision stands

- **V1:** Darkmont "Min operating power 0.18W / core" and "System draw (LPE only) 1–5W active" (hub L359-369).
- **V2, decided by Francis** (Dec 17, PR 397): Arctic Wolf runs at about **0.15 W per running core**. This supersedes the V1 Darkmont figure, and the CPU lines in section 1 stay at 0.15 W.
- Francis (Dec 18): "Anything I, Francis, decided on or locked, still stands."
- The V1 0.18 W is kept here only as a quoted clash. The earlier note that "V1's 0.18 W stands until he rules" is withdrawn.

### 4c. 5G modem (audit M1)

- V1's integrated 5G modem (hub L1370) is now a line in every use case on every family except Core i500, which has "Not present".
- The use cases assume Wi-Fi is connected and the modem is idle and registered.
- V1 gives no power figure, so the line is **open** (Killer S1 thread), and the hours above leave it out.
