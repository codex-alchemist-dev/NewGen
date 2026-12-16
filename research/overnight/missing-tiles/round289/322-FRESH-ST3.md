# Round 289: freshness pass, rank 20, ST3 (guaranteed-hibernate battery reserve, TB-memory SKUs)

Research only. Newest source before this pass: Windows Latest (8 Aug 2026) on the Insider adaptive hibernate policy (r246). r246: the OS hibernates at ~10 %; ST3's reserve (0.1-1.3 Wh, ~0.1-2 % of a 70 Wh pack) sits below it, so the two layer cleanly.

## Search (Dec 16 2026)
- "Windows 11 2026 hibernate change Modern Standby battery drain critical battery action hibernate default" (standard).
- New since r246: **Microsoft's own post "A dynamic approach to sleep" (Windows OS Platform blog, 11 Nov 2026, updated 17 Nov)**. Adaptive hibernate is now shipping, not Insider-only: it began with the October 2026 preview update and reaches eligible PCs with the November 2026 security update (KB5127936 per Windows Report). At high charge Windows stays in Modern Standby longer (up to 30 % more instant-on resumes in Microsoft's tests); at very low charge it hibernates sooner. Standby drain was 6 % or less in 70 % of sleep sessions. The **Standby Budget and Standby Reserve power settings are retired** on 24H2 and later. A hibernate timeout set by the user or the PC maker **is still honoured**.

## Effect
- No re-score (rank 20). The OS half of ST3's layering is now shipping on every eligible Windows 11 PC.
- Two wording notes:
  1. ST3's "reserve" is a hardware energy reserve that guarantees the hibernate image write completes. It is not Windows' retired "Standby Reserve" setting; docs should say "hibernate energy reserve" to avoid the clash.
  2. Because an OEM hibernate timeout is still honoured, the ST3 timer question for Francis (r173: standby-to-hibernate timer on TB SKUs) can be set by the PC maker without fighting the OS policy.

Sources: https://techcommunity.microsoft.com/blog/windowsosplatform/a-dynamic-approach-to-sleep/4572688 ; https://windowsreport.com/windows-11-kb5127936-fixes-modern-standby-battery-drain-with-smarter-hibernation/
