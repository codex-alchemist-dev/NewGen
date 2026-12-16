# Reconciliation with the sibling overnight folders (this folder's side)

This is research only, not V2. The hub-tiles folder keeps the master reconciliation (`research-overnight/v1-hub-tiles/RECONCILIATION.md`, sections A–D). It found no contradictions between the folders up to its writing. This file covers the passes I added after that (Dec 16, ~01:10–02:30Z) and maps each one to the sibling file that touches the same topic. Nothing here is a decision.

## Same topic, both folders agree

| Topic | This folder | Sibling file | Agreement |
|---|---|---|---|
| X9 176 W can't run cores + GPU + ZAM at full rate together | `cpu/12-st-mt-vs-real.md` SM-2 | hub-tiles `POWER-ROLLUPS.md` §1 | Same reading. Cores get 29–53 W at full load (sibling), so SM-2's ~13×/W MT capacity holds with GPU/NPU/ZAM mostly idle. The dock leaves 460–482 W for cores. SM-2 cites the sibling. |
| 2028 rival field | `skus/launch-landscape-2028.md` (R35) | hub-tiles `COMPETITOR-2028.md` | Same field: Razor/Titan Lake, Zen 7 2028, M7 Ultra 2028, Rubin Ultra 2027, Feynman 2028. The sibling goes lead by lead with solidity grades; mine adds the "counter-bet" reading (5 core classes vs Unified Core; photonics inside vs Feynman CPO between packages). Read the sibling for margins. |
| Atom power | `power/tdp-vs-chassis.md` | hub-tiles `ATOM-POWER.md` | Complementary. Both find the Atom envelopes fit real phones. The sibling shows that V1's laptop-scale tile figures (TD 2–3 W, Druid 3 W floor, IPU 8.5 W) don't fit inside them. TS now cross-references it. |
| Memory capacity lead | `skus/memory-vs-llm.md` | hub-tiles `COMPETITOR-2028.md` lead #7 | Same lead. **Number note (Dec 16, R38):** the M5 Ultra shipped (Aug 2026) with up to **512 GB**, per Newsshooter. The sibling's 768 GB is a pre-launch Bloomberg figure. 2 TB is 3.9× the shipped part, and Rubin Ultra is 1 TB. |
| ZAM energy | `gpu-backing-routes` / RM items | hub-tiles `MEMORY-POWER.md` | Same: V1 "−75% vs GDDR7" ≈ 1.1 pJ/bit ≈ the V2 1.2 pJ/bit input. |
| NPU TOPS | `ai/tops-precision.md`, SS-4 (i500 "NPU" TOPS = GNA only) | hub-tiles `NPU-EFFICIENCY.md` | No overlap in findings: the sibling does TOPS/W by precision; SS-4 is a label issue on i500. I did not redo NPU efficiency (coordinator, Dec 16). |
| Firsts | `FIRSTS-CHECK.md` (12 CPU/GPU/SKU claims) | hub-tiles `FIRSTS-CHECK.md` (tile/TD claims) | Different claim sets with the same marks. AV2 is "first" in both (sibling C). |
| Clock superlative | `cpu/12` SM-1 (ST vs Apple M5) | hub-tiles `COMPETITOR-2028.md` lead #2 (6.0 GHz vs 14900KS 6.2) | Complementary. Clock is thin in V1 and holds in V2 at 6.5. ST by IPC×clock is ~M5 level, and the lead over M5 is V8. |
| I/O | `gpu/12-io-lanes.md` IO-1..4 | hub-tiles `IO-LINK.md` | Different angles: lanes per SKU here, aggregate Tbps there (≈1.47 Tbps = 0.33% of fabric). No conflict. |

## Contradictions between the folders

None found in these passes either.

## Same ID letters, different meanings (read with care)

Both folders use short IDs. The sibling uses file names and section numbers. This folder uses letter prefixes. The prefixes added tonight are TS (power vs chassis), LS (launch landscape), SM (CPU ST/MT) and NC (name consistency). None of them collides with the sibling's IDs. The sibling's `FIRSTS-CHECK.md` and mine share a file name but cover different claims.
