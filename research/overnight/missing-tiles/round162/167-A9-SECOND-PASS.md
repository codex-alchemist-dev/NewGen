# Round 162: A9 second pass (camera privacy engine)

> **Update (round 217):** Third pass: Schneier post (30 Mar 2026) now fetched; endorses Apple's design, warns simple on-screen indicators can be overdrawn. Requirement added: PSM plane blended last, above all OS planes. Rank 13 unchanged (round217/237).

Research only; everything here is proposed. Francis decides. A9 is rank 13 (value 2.16, confidence 0.9, status N). First audit: r108 (round108/113), which swapped the Lunar Lake PSE precedent for Apple's MacBook Neo indicator + Windows Hello ESS. Numbers re-checked across r1, r3, r5, r15, r33, r38, r49, r108, r116 (P2 boundary).

## V1 check (first)
- Re-grepped Intel/Eventide/** (style/script stripped) for kill switch, privacy shutter, camera indicator, Studio Effects, overlay plane, secure overlay: **0 hits**. r108's finding stands: V1's privacy-by-design line is SONAR's ("no camera"), and the IPU hits are only capture metadata. A9 is new; P2 (face-match isolation) remains its complementary partner.

## A/S numbers still open
| # | Number / claim | Label after r108 | Status |
|---|---|---|---|
| 3 | Intel PSE as isolated-engine pattern only | A | Kept |
| 4 | Gate on IPU 8.2 (06E), 0.08 mm², PSM-keyed | A (design) | Kept; tiny |
| 6 | **Indicator drawn by a PSM-owned secure overlay plane in the display path (2DKR/Druid)** | S/A | **Weakest: checked this round** |

## Weakest item: is the secure overlay the right design?
- **Why a discrete LED is not enough (grounded):** a 2024 study of the ThinkPad X230 webcam showed the LED is on "a GPIO pin, separate from the camera sensor power". Reflashed webcam firmware (via USB vendor requests) kept the camera running with the LED off. The researchers recommend "hardware-level connections between camera power and LED indicators" plus signed firmware.
- **The 2026 shipping answer is the overlay route:** Apple's MacBook Neo draws the indicator from a secure exclave straight to the display hardware, so even root/kernel code cannot run the camera without it (Apple Platform Security; Daring Fireball, Mar 2026; Schneier, Mar 2026 commentary).
- **The hard-cut route also ships:** Purism Librem 16 (2026) has a physical switch that electrically disconnects camera + microphone.
- **Result:** #6 moves from S/A to **G-pattern / A (Eventide-specific)**. The remaining assumption is only that Eventide's display pipeline grants the PSM one small always-on-top overlay plane. That is a requirement on the display block, not new physics.
- **Proposed design rules (layered, all cheap):**
  1. **Indicator from the PSM-owned overlay plane** (primary, Apple pattern). Any frame leaving the A9 gate forces the plane on; the OS cannot clear it.
  2. **Camera firmware signed and measured by the PSM** (closes the X230 class of attack; extends V1 PSM Boot Guard-style verified + measured boot to the camera module).
  3. **Optional hard-cut**: on business/privacy SKUs, a switch that drops sensor power, wired so that the LED/indicator rail follows the sensor rail. Francis's call; noted as an option only.
- **Trade-off up front:** the overlay costs a few pixels of always-visible UI and one display-plane slot. It also needs the display pipeline thread's agreement. A hard switch adds a mechanical part to the Ceraluminesium chassis (sealing/IP rating impact).

## Verdict
- Confidence stays 0.9 and value 2.16, rank 13. #6 is upgraded to a grounded pattern. Firmware signing was added as rule 2, and the hard-cut was added as an option.
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- CybersecurityNews, ThinkPad X230 webcam LED bypass (29 Nov 2024): https://cybersecuritynews.com/hackers-can-access-laptop-webcams/ (fetched).
- Yanko Design, Purism Librem 16 kill switches (8 Aug 2026): https://www.yankodesign.com/2026/08/08/most-laptops-mute-your-camera-in-software-this-one-cuts-the-wire/ (fetched).
- Schneier, "Apple's Camera Indicator Lights" (Mar 2026): https://www.schneier.com/blog/archives/2026/03/apples-camera-indicator-lights.html (fetched in r217).
- Apple Platform Security, Daring Fireball (via r108).
