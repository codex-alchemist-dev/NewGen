# PSM certification wording vs the real standards (Round 52, reference only)

Research only, not V2. Covers OPEN-QUESTIONS #39 (certification wording). The composition question in #39 already has a V2 ruling (Pluton 2.1 + EGP dual root), and this file does not touch it. Real-world facts are web-checked. Nothing is ruled; Francis decides. V1 quotes come from [dossier 08](dossiers/08-PSM.md); size and power are in [PSM-REFERENCE](PSM-REFERENCE.md).

## What V1 says (verbatim)
- Stats: "Dual Root of Trust" · "TPM 2.1 Microsoft Pluton" · "CSME 2.0 Intel Management Engine" · "vPro® Platform Certified".
- Pluton: "Pluton 2.1 · Hardware TPM 2.1"; "FIPS 140-3 Level 2 … for classified".
- Compliance row: "vPro, FIPS 140-3, NIST SP800-193, EAL 3+".

## The real standards (web-checked)

| Item | Real status | Source |
|---|---|---|
| TPM version | TCG has one **TPM 2.0 Library** spec with numbered revisions. Revision **v1.85** adds post-quantum **ML-KEM** (including Endorsement Keys) and **ML-DSA** (including Attestation Keys). There is no "TPM 2.1". | TCG press release; Wikipedia (dossier 08) |
| PC TPM profile | TCG PC Client Platform TPM Profile v1.07 rc1 (Dec 2025) is the current PC profile draft. | TCG |
| FIPS 140 scope | FIPS 140 validation is required by the US government for **unclassified** uses of cryptography. Level 2 adds tamper evidence and role-based authentication. Classified systems go through NSA programs instead. | Wikipedia: FIPS 140 (dossier 08) |
| FIPS 140-2 sunset | Remaining FIPS 140-2 certificates move to historical on **21 September 2026**. From then, 140-3 is the only live standard. | postquantum.com (May 2026) |
| CNSA 2.0 (NSA, for National Security Systems) | From **1 January 2027**, every new National Security System acquisition must support CNSA 2.0 (ML-KEM-1024, ML-DSA-87). Exclusive use comes by **2030** for some categories, and NSM-10 sets the full federal migration for **2035**. | postquantum.com CNSA 2.0 guide |
| Real RoT peer | **Caliptra 2.0** (CHIPS Alliance / OCP) is an open-source silicon root-of-trust spec used in data-centre SoCs. It is a real precedent for EGP-style in-house roots. | OCP, CHIPS Alliance |

## What it shows

1. **"TPM 2.1" is not a real version.** The real, grounded form is "TPM 2.0 (library rev 1.85+, post-quantum ML-KEM / ML-DSA)". Rev 1.85 is a stronger story than "2.1": real post-quantum attestation. "TPM 2.1" can also stand as a forward-looking NewGen name for 2028; that is Francis's call.
2. **"FIPS 140-3 Level 2 … for classified" mixes two systems.** FIPS 140-3 covers unclassified government use. For the classified/national-security story the real hook is **CNSA 2.0**: from January 2027, new NSS acquisitions must support it. A 2028 PSM with ML-KEM-1024 and ML-DSA-87 in hardware would be **CNSA 2.0-ready**, a real and timely claim.
3. **FIPS 140-3 itself is right on time.** 140-2 sunsets in September 2026, so a 2028 part listing 140-3 is the correct standard.
4. **"EAL 3+".** Common Criteria EAL is real. Discrete TPMs usually certify higher (EAL4+ is common). That was not fetched tonight, so treat it as a lead, not a source. EAL 3+ is modest for a flagship security tile.
5. **NIST SP 800-193 (Platform Firmware Resiliency)** is real and fits the PSM's anti-rollback and recovery role, so it can stay.
6. **EGP has a real peer.** Caliptra shows that in-house or open silicon roots of trust ship next to vendor roots. That supports V1's dual-root framing as a strength.

## Options for Francis (none chosen)
- **TPM name:** A keep "TPM 2.1" as a NewGen forward name; B "TPM 2.0 (rev 1.85+, post-quantum)"; C both: "TPM 2.0 rev 1.85+ (NewGen calls it TPM 2.1)".
- **Classified line:** A drop "for classified"; B replace it with "CNSA 2.0-ready (ML-KEM-1024, ML-DSA-87)"; C B plus "FIPS 140-3 Level 3" if a stronger FIPS claim is wanted.
- **Common Criteria:** keep EAL 3+, or raise it to EAL4+ (typical for TPMs; verify before use).

## Sources
- [TCG: TPM 2.0 Library v1.85 adds ML-KEM and ML-DSA](https://trustedcomputinggroup.org/new-computing-specification-implements-pqc-measures-to-protect-users-from-quantum-attacks/)
- [TCG: PC Client Platform TPM Profile v1.07 rc1 (Dec 2025)](https://trustedcomputinggroup.org/wp-content/uploads/PC-Client-Specific-Platform-TPM-Profile-for-TPM-2p0-v1p07_rc1_12Dec2025.pdf)
- [Wikipedia: FIPS 140](https://en.wikipedia.org/wiki/FIPS-140)
- [postquantum.com: the 2027 CNSA 2.0 procurement gate and the FIPS 140-2 sunset](https://postquantum.com/cnsa-2-0/2027-procurement-gate/)
- [postquantum.com: CNSA 2.0 complete guide](https://postquantum.com/cnsa-2-0/complete-guide/)
- [OCP: Caliptra 2.0](https://www.opencompute.org/documents/caliptra-2-0-pdf)
