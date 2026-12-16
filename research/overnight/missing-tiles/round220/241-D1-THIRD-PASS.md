# Round 220: D1 third pass (content-adaptive refresh governor)

Rank 16 before this round, now **14**. Research only, proposed; Francis decides. Puretone untouched (timing only, never colour).

## The assumption that could move
r167 #4 (S): a per-layer policy, where 2DKR tells HWTD each layer's velocity/cadence so different content can run at different effective rates. r167 found panel-side detection (LG 1-120 Hz) shipping, but no source-side, per-region precedent.

## New evidence
- BOE "Winning Display 1Hz" with Intel Intelligent Display Technology (IIDT) 2.0 (Yahoo Tech; unveiled at BOE's partner conference 2024): the refresh rate "can be dynamically adjusted on different parts of the panel, separately", e.g. a video at a smooth rate beside notes at a much lower rate; rate adjusted "using AI"; up to 65 % display power reduction (at a single 1 Hz rate); IIDT 1 ran on Meteor Lake, v2 "claimed to be coming" to Lunar Lake (not officially confirmed in the article). Intel's Core Series 3 datasheet lists SDRRS, LRR, PSR2 + Panel Replay, DPST 8.0 and OPST 1.1, but its TOC doesn't show a per-region rate feature.
- So a per-region refresh policy has an Intel + panel-vendor precedent (G for the concept, A for shipping status). Who decides (SoC vs panel) isn't stated.

## What changes
- D1's per-layer idea is no longer only NewGen speculation: Intel itself has shown per-region rates. D1's remaining S part narrows to the pre-composition hint from 2DKR (lead time, cadence lock).
- Rule kept from r167: D1 cooperates with panel-side detection; the hint rides the eDP/iDP side channel.

## Re-rank (documented)
- Confidence **0.75 -> 0.8** (reason above, rank_all.py comment). Value 2.00 -> 2.13. Rank **16 -> 14** (passes TH4 and P1, both 2.12). Top 10 unchanged, so MORNING-BRIEF and HANDOFF are untouched.
