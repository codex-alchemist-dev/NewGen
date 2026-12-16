# Round 108: A9 assumption audit (camera privacy engine)

Research only; everything here is proposed. Source: 01-CATEGORY-A §A9 (round 1), card 08 (06E, IPU, 0.08 mm², per-frame gate). Status N; no kept v2 decision (24-V2-CROSSCHECK).

## V1 check first (re-grepped every Intel/Eventide page)
- V1's privacy line belongs to SONAR, not the camera. The Killer S1 page says "Privacy by Design: No thermal imaging, no camera, no audio. Only WiFi signal analysis". The LPNPU page says presence sensing works "without … external cameras, or privacy intrusions".
- Camera hits are only IPU metadata ("ISO, shutter, f-stop").
- **No V1 camera privacy gate, indicator or secure camera path exists. A9 is not a re-proposal.** It extends V1's privacy-by-design stance to the camera.
- Boundary with **P2** (secure biometric mode on LPNPU, E: V1 Windows Hello hardware root): P2 protects face *matching*, while A9 gates *every* camera frame plus the indicator. They are complementary, with no overlap.

## In short
- **The pattern is well grounded on two fronts:**
  - Apple MacBook Neo (A18 Pro) is designed so that no software, "even with root or kernel privileges", can use the camera without the on-screen indicator lighting. Reports say the indicator runs in a secure exclave that "blits the light directly onto the screen hardware".
  - Windows Hello ESS gives the face camera "an isolated pathway" into VBS-protected memory.
- **One precedent was overstated.** Round 1 cited Lunar Lake's Partner Security Engine as "camera/ISP security". The sources found describe PSE only as an isolated engine on Core Ultra Series 2 and do not mention cameras. It is reworded to "isolated partner engine (G); camera use not confirmed (A)".
- **Verdict:** holds. Confidence 0.9 is kept because the Apple and Microsoft precedents replace the PSE claim. No re-rank.

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | Hardware-enforced camera indicator that kernel code can't bypass | **G** | Apple Platform Security (MacBook Neo): "designed to prevent any untrusted software — even with root or kernel privileges in macOS — from engaging the camera without also visibly lighting the on-screen camera indicator light". |
| 2 | Isolated camera → algorithm path the OS can't read | **G** | Microsoft ESS: "The hypervisor allows the face camera to write to these memory regions providing an isolated pathway to deliver face data from the camera to the face matching algorithm." |
| 3 | Lunar Lake PSE is a camera/ISP security precedent | **A (downgraded from G)** | Sources found: PSE adds "an extra layer of physical protection for Intel Core Ultra Series 2", with hardware isolation. Cameras are not mentioned. |
| 4 | Gate lives on IPU 8.2 (06E), keyed by PSM | **A (design)** | Card 08: 0.08 mm², per-frame gate. Fits under the node rule (always-on or mid-load logic goes on 06E). |
| 5 | On-sensor / attention processing stays inside | **E** | It reuses the V1 LPNPU always-on path. The A9 gate decides what leaves. |
| 6 | Indicator drawn by a secure path on Eventide | **S/A** | Eventide's display pipeline (2DKR / Druid) would need a PSM-owned overlay plane, like Apple's exclave. That is small, but it is a display-path dependency to note. |
| 7 | Every SKU | **G (V1)** | IPU is on every SKU (09-PER-FAMILY-FIT). |

## Changes (proposed)
- Precedent line: "Lunar Lake PSE (camera/ISP security)" becomes "Apple MacBook Neo secure camera indicator, Windows Hello ESS isolated camera path; Intel PSE as the isolated-engine pattern".
- Add the dependency: a PSM-owned indicator overlay plane in the display pipeline.

## Sources
- Apple Platform Security, "Mac on-screen camera indicator light" (support.apple.com/guide/security/sec75a2d237d).
- Daring Fireball, "Apple Exclaves and the Secure Design of the MacBook Neo's On-Screen Camera Indicator" (Mar 2026), quoting Guilherme Rambo.
- Microsoft Learn, "Windows Hello Enhanced Sign-in Security".
- LinuxSecurity, "Intel Partner Security Engine" (Core Ultra Series 2, isolation; no camera mention). The Intel community blog redirected and was not read.

> **Update (round 162):** #6 upgraded to G-pattern / A. The ThinkPad X230 webcam LED bypass (2024) shows a GPIO LED is not enough; Apple's secure-exclave overlay (2026) is the shipping fix. Rules added (proposed): PSM-signed camera firmware; optional hard-cut switch with the indicator rail on the sensor rail. See round162/167.
