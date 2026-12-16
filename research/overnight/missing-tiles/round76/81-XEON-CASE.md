# Round 76: "Start here" set on Core Xeon 500 (X9 SKUs)

This is research only, and everything here is proposed. The script is `xeon_case.py` and its output is in `.out`.

**V1 inputs (SKU pages X9-597HX/598HK/599HKX, family "Core Xeon 500"):**
- 376 physical cores and 400 threads.
- UPI at 24 GT/s with 4 links. FCLGA-Eventide-X socket. 1S-8S (V1 tech notes).
- TDX, SGX, and TME-MK across ZAM and DDR6.

**Correction:** rounds 13-61 used 372 cores for X9. V1 says 376. The MF1 numbers rise 1.1 %, and no verdict changes.

## B1 vs TDX integrity vs chipkill (the key Xeon question)
Round 40's 25 % ECC budget is 128 spare bits per 64 B line. It holds 112 chipkill-class check bits plus 16 tag bits: an exact fit. Round 33 had already put P1's MAC in its own table.

TDX adds two options (enclaive TDX docs):
- **Cryptographic Integrity (CI):** a 28-bit MAC per 64 B line, plus a 1-bit TD-owner flag.
- **Logical Integrity (LI):** the TD-owner bit only.

| Fit | Bits needed | Redundancy | 2 TB ZAM usable |
|---|---|---|---|
| Chipkill + tags (round 40) | 128 | 25.0 % | 1,843 GB (−10 %) |
| + TDX LI owner bit | 129 | 25.2 % | 1,840 GB |
| + TDX CI MAC + owner | 157 | 30.7 % | 1,763 GB (**−13.9 %**) |
| CI MAC in a separate table (round 33 style) | 128 in ECC | 25.0 % | 1,843 GB. Extra traffic: up to 5.7 % without a MAC cache; one MAC line covers 17 data lines, so streaming hits 94 % |

The TD-owner bit is one bit over. Intel has patents on encoding security metadata into ECC without dedicated bits (e.g. US 12,066,888, "Efficient security metadata encoding in ECC memory without dedicated ECC bits"). I know them only by title and have not read them, so this is unverified precedent.

## Proposed (Francis's choice, under Q17)
| Route | Cost | Fits? |
|---|---|---|
| **A. Keep 25 %**: chipkill + tags in ECC, the TD-owner bit folded into the ECC encoding (patent-style, A), and the CI MAC in a cached MAC table | ~1-6 % extra ZAM traffic for CI guests only | Yes |
| B. Raise ZAM redundancy to ~31 % and keep everything inline | ~14 % usable ZAM (or ~16 % more raw bits) | Yes |
| C. TDX with Logical Integrity only on ZAM | Weaker; no MAC | Yes |

I recommend A. It keeps round 40's numbers and charges only confidential-computing guests that ask for CI.

## Other items
| Item | Xeon | Verdict |
|---|---|---|
| MF1 | 1S: 374 scans a day; 8S: 3,008 cores, 2,992 scans (598 core-s) | Fine. Each socket's HWTD scans its own cores |
| DBG1 across UPI | 8 GB/s is ~17 % of one UPI link (A: ~48 GB/s) | **Never stream trace over UPI.** Each socket spills to its own ZAM, and traces are merged afterwards by the FOveros 2.0 timestamp |
| TH2 | Socketed servers use rack cold plates, with no laptop dock. TH2 monitors TIM and cold-plate resistance; the dock ramp gate applies only when X9 is docked in a laptop | Fine |
| A2, A3, AUD1, C7→MF4, ST4+ST5 | Unchanged | — |

## Sources
- enclaive, "Intel TDX: confidentiality and integrity": https://docs.enclaive.cloud/confidential-cloud/technology-in-depth/intel-tdx/technology/fundamentals/memory-encryption/confidentiality-and-integrity (28-bit MAC; TD-owner bit; CI vs LI).
- US 12,066,888: title only, not read (https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12066888).

> **Update (round 94):** Intel's SoC Memory Protection doc gives the MAC as 28 or 29 bits (it says both) and stores it in the ECC bits, at the cost of "reduced space for ECC codes". The owner bit goes in ECC metadata or a separate table. US 12,066,888 folds the TD bit into ECC with an XOR pattern and claims "no impact on the correction capability". The verdict stands; the owner-bit route is now grounded. See round94/99-TDX-INTEGRITY-RECHECK.md.
