# Round 290: freshness pass, rank 21, P2 (secure biometric mode on the LPNPU)

Research only. Newest source before this pass: Feb 2026 (r248). Precedent: Apple Secure Neural Engine (r116). Under the kept zero-cost security rule P2 needs area, so it is a Francis question (FRANCIS-QUESTIONS.md group 3; r170 leaned to a dedicated LPNPU slice).

## Search (Dec 16 2026)
- "Windows Hello Enhanced Sign-in Security NPU face authentication 2026 Copilot+ PC secure biometrics" (standard).
- Newer: Microsoft "Expand passwordless access with confidence" (Windows IT Pro blog, 17 Nov 2026, updated 23 Nov): a more consistent Windows Hello sign-in flow, PIN shown beside Face/Fingerprint, a screen-brightness assist for Face in low light, better fingerprint unlock on wake, and Hello event logging. It does not mention Enhanced Sign-in Security (ESS) or where matching runs.
- Other hits: Microsoft Learn ESS design page, Thurrott and Windows Central ESS explainers, and coverage of ESS support for external fingerprint readers (PCWorld, PC-Welt, Petri; dates not shown in results). None says Windows runs face matching on an NPU.

## Effect
- No change. P2 keeps confidence 0.85, rank 21. Windows ESS still isolates matching in VBS on the CPU; P2's protected LPNPU mode remains Eventide's own step, with Apple's Secure Neural Engine as the shipping precedent.
- Small fit note: the low-light brightness assist for Face sign-in uses the display as a light source; on Eventide that request would go through the kept display tile, next to A9's secure indicator plane.

Sources: https://techcommunity.microsoft.com/blog/windows-itpro-blog/expand-passwordless-access-with-confidence/4572666 ; https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/windows-hello-enhanced-sign-in-security
