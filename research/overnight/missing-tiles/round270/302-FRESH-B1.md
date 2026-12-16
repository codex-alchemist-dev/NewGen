# Round 270: freshness pass, top-10 item 1, B1 (memory tagging in ECC bits)

Research only. Newest source before this pass: Intel "x86: Simplifying LAM" patch series v6 (Apr 2026, LWN 1059658, r205), which says ChkTag will use 4-bit tags.

## Searches (Dec 16 2026)
- "x86 ChkTag memory tagging Intel AMD specification 2026" (standard) and "ChkTag specification published silicon Nova Lake Zen 6 memory tagging" (extended).
- Hits: the Oct 2025 x86 Ecosystem Advisory Group anniversary posts (AMD blog, Tom's Hardware, Phoronix, Intel Community "ChkTag: x86 Memory Safety"), Phoronix on LAM prep for ChkTag, and Zen 6 / Nova Lake background pages.
- No public ChkTag specification, tag-geometry document or shipping ChkTag silicon was found newer than the April 2026 LAM series.

## Effect
- No change. Tag geometry stays an assumption (A): 4 bits per 16 B granule, now stated in Intel's own LAM patch text. B1 keeps confidence 0.9, rank 1.
- The r152 sensitivity case (an 8-bit tag would push ZAM from chipkill to the SEC-DED fallback) remains the only risk to watch.

Sources: https://community.intel.com/t5/Blogs/Tech-Innovation/open-intel/ChkTag-x86-Memory-Safety/post/1721490 ; https://phoronix.com/news/intel-linux-lam-chktag ; https://www.phoronix.com/news/AMD-Intel-One-Year-x86-Eco
