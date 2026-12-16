# 352 · Full read of FOveros 2.0 DECISIONS, 14A-E DECISIONS and the four SECURITY.md files (round 316)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

Read in full on origin/v2-docs: foveros-2/DECISIONS.md, nodes/14A-E/DECISIONS.md, nodes/{04A,06E,14A-E}/SECURITY.md, foveros-2/SECURITY.md. Items mapped in r314/r315 are skipped. Proposed only; Francis decides.

## Costed security items already listed as "Proposed, awaiting Francis"
| Doc | Costed item | Overlaps a research row? |
|---|---|---|
| 04A SECURITY | dedicated per-island fault sensors beyond the approved detectors | no |
| 06E SECURITY | dummy-load current masking (hides the summed current at the pins) | no |
| 14A-E SECURITY | independent clock-glitch detector bank; per-island current randomisation | no |
| FOveros SECURITY | tap-detect photodiode per waveguide; continuous LO phase-reference checks | no |
| FOveros SECURITY | **link encryption over the photonic fabric, if V1's TME-MK does not cover it** | **adjacent to P1**, not a duplicate: P1 is integrity + anti-replay for data at rest in memory, checked at the MC. Link encryption protects data in flight between tiles. If both were adopted they would share key handling in the PSM; worth one line in the P1 question |

None of our four area-security rows (P1, P2, ST4+ST5, B5) duplicates a costed item. They stay as they are on Francis's area list (FRANCIS-QUESTIONS group 3).

## Other decisions in these docs
| Decision | Research row | Effect |
|---|---|---|
| FOveros N1: V1's integrated laser per chiplet stands; no external laser module; no gen 1/gen 2 | C3 | none |
| N2: four SoRT dies as two 2-high stacks on the 18 mm² Klangkerne base | AUD1, AUD2, XB6 (Klangkerne items) | resolves the "4 SoRT don't fit 18 mm²" open item; Klangkerne host area for our audio rows is tighter but unchanged in principle. None |
| N3: copper Klangkerne bond is plain copper Foveros; FOveros 2.0 = photonic fabric only | naming in our docs | our docs already write "FOveros 2.0" only for the photonic fabric. None |
| P15: microfluidic cooling inside stacks of three or more tiers (approved Dec 16 02:31) | TH2, TH1=T4 | another thermal path TH2 could measure; none |
| P16/P17: router 0.5 ns packet, 25-30 ps fixed E-O/O-E | DBG1 | the global-timestamp epoch rides this fabric; consistent, none |
| 14A-E: operating range, locks | none | none |

**Result:** no drops or re-scores. One note added to the P1 framing: if Francis also takes FOveros link encryption, P1 and it should share PSM key handling. Top 10 unchanged.
