# Round 275: freshness pass, top-10 item 6, ST4+ST5(+B3) (inline storage crypto keyed from the PSM)

Research only. Newest source before this pass: Microsoft's hardware-accelerated BitLocker announcement (Nov 2025; Windows Central, 18 Nov 2025), which r155/r227 made ST4's OS precedent. r227 flagged one risk: if that feature stalled, ST4 would lose its OS path.

## Search (Dec 16 2026)
- "BitLocker hardware accelerated crypto offload NVMe storage controller Windows 11 2026" (standard).
- New since r227: the feature **shipped** rather than stalled. Betanews (27 Dec 2025) and TechPowerUp (25 Dec 2025) report hardware-accelerated BitLocker released with Windows 11 25H2; Thurrott says it was "quietly released" with 25H2; Petri covers Windows 11 and Windows Server 2025. Microsoft's wording (Windows Central): "Cryptographic operations are now offloaded from the main processor to dedicated hardware" and keys are "wrapped and isolated at the silicon level". No performance figures in the pages read.
- Microsoft's Tech Community post (4474609) returned only metadata, so it is not used for details.

## Effect
- The r227 risk is closed: the OS path exists in a shipping Windows release. ST4 already sits at confidence 0.9, so no re-score.
- ST4+ST5 stays rank 6. It is still on the "needs area, Francis question" list under the kept zero-cost security rule (FRANCIS-QUESTIONS.md, group 3).

Sources: https://www.windowscentral.com/microsoft/windows-11/microsoft-is-making-a-major-change-to-bitlocker-encryption-in-2026-heres-what-you-need-to-know ; https://betanews.com/2025/12/27/microsoft-makes-securing-files-faster-with-hardware-accelerated-bitlocker/ ; https://www.techpowerup.com/344418/microsofts-hardware-accelerated-bitlocker-brings-massive-performance-gains ; https://petri.com/hardware-accelerated-bitlocker-windows-11/
