# Round 285: freshness pass, rank 16, P1 (PSM memory integrity + anti-replay)

Research only. Newest source before this pass: Oct 2025 (r240). Precedent: Apple SEP Memory Protection Engine (replay protection from A11, r110). r164: area ~0.01-0.05 mm². Under the kept zero-cost security rule P1 needs area, so it is a Francis question (FRANCIS-QUESTIONS.md group 3).

## Search (Dec 16 2026)
- "Caliptra 2.1 release 2026 memory integrity replay protection root of trust" (standard).
- Not cited before in this research: **Caliptra 2.1 RTL release (CHIPS Alliance, 15 Oct 2025)**. It adds ML-DSA and ML-KEM (Adams Bridge 2.0, side-channel hardened), owner-endorsed code integrity with ownership transfer, streaming boot recovery, and **OCP L.O.C.K.** (key management for self-encrypting storage: hardware key isolation, layered key hierarchy, attested secure erase; Microsoft with Google, Samsung, Kioxia, Solidigm). The release page does not mention memory encryption or integrity.
- Nothing newer than Oct 2025 on root-of-trust memory integrity or replay engines.

## Effect
- P1: no change (confidence 0.85, rank 16). Caliptra 2.1 does not cover memory integrity, so P1 still rests on the Apple SEP precedent.
- Cross-item finding (no re-score): OCP L.O.C.K. matches **ST4+ST5** closely (storage keys isolated in a root of trust, attested secure erase = ST5's one-command crypto-erase). It is an open, multi-vendor precedent alongside the shipping hardware-accelerated BitLocker found in r275. Noted for ST4+ST5's "based on" lines.
- Caliptra's ML-KEM/ML-DSA matches the approved 14A-E roster's TPM 2.0 v1.85 PQC direction (r261).

Sources: https://www.chipsalliance.org/news/caliptra2-1/ ; https://chipsalliance.github.io/caliptra-web/docs/2.1/index.html
