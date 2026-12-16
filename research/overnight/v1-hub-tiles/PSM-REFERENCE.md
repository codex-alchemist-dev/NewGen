# PSM (security + platform management): area and power reference (reference only)

This is overnight research, not V2. The naming and compliance fixes stay where they already are: PARTNER-CHECKS has TPM 2.1 (not a real version), Pluton version numbers and FIPS 140 scope, and OPEN-QUESTIONS #39 has them as V2-ruled/open. Nothing here is a decision.

## V1 figures (PSM fact sheet)
- Dual root: "Eventide Guardian Protocol (EGP) + Microsoft Pluton 2.1".
- Also an SSE (Silicon Security Engine, on-tile CA, FW signing), Key Locker, CET, SGX-NG, VT-d and Boot Guard. "FIPS 140-3 Level 2", "EAL 3+", NIST SP800-193.
- The catalog says it also does "platform power management sequencing".
- **No power figure. No stated area.** The `tile-sizes.js` render box is 41.2 mm² (4.2 × 5.0 × 1.96 for 14A-E). The V2 floorplan anchor is 18 mm² N3B + 4 MB, which scales to about **17.7 mm² on 14A-E** with the decided factors.

## Real references (web-checked)
- **Google Titan M2:** RISC-V based, with its own RAM, flash, crypto accelerator and minimal OS ([Android Authority](https://www.androidauthority.com/titan-m2-google-3261547/)). **No public die area, node or power.**
- **Microsoft Pluton and Apple Secure Enclave** ship as IP blocks inside SoCs. Neither vendor publishes area or power. Apple's security guide describes the Secure Enclave's architecture, not its size.
- So **no real security block has a public mm² or watt figure.** That matches the AREA-CROSSCHECK finding that PSM is one of six tiles with no die-shot anchor.

## Findings (reference only)
1. **Real secure elements and enclaves are small.** Titan M2 is a discrete chip with its own flash, and the Secure Enclave is a sub-block of an SoC. Neither is published, but both are a fraction of an SoC. The fp.py anchor (about 17.7 mm² on 14A-E) is closer to that scale than the 41.2 mm² render box. Neither is a V1-stated area. (This is not a decision; it is the same render-box inflation as AREA-AUDIT finding 3.)
2. **The PSM also carries platform power management sequencing** (catalog). That makes it the natural physical home for the TD's power decisions to be enforced (PMIC/PUNIT). IMPLIED-BLOCKS lists PMIC/PUNIT as text-implied but undrawn, so PSM is a candidate owner. This is noted, not decided.
3. **Power:** an always-on root of trust is typically mW-class idle. V1 states nothing, and POWER-BUDGET doesn't count the PSM. That is a small, unbudgeted always-on item on Atom (#49 family). No new question.
