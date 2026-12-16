# r325 — Freshness pass, rank 47: C7 (MRAM state retention for non-06E tiles)

**Status:** extension. Ferroelectric NV flops and Vault Ferro are decided for **06E only** (06E RELIABILITY.md l.75-77, TECH-PROPOSALS.md #1; 04A RELIABILITY.md l.82 says "not used on 04A"). Nothing in v2-docs gives 04A or 14A-E tiles a non-volatile retention path, so C7 still fills that gap. Proposed, Francis decides. No re-score (value 0.54).

## Trade-off first
MRAM needs extra back-end magnetic layers (MTJ stack) on the node that holds it. On 04A that adds process steps to the node Francis has locked, so C7 must not change 04A itself. The fit that keeps the nodes locked: put MRAM state vaults on the 14A-E side (or a small stacked MRAM die reached over FOveros 2.0) and spill 04A tile state there before power-off. That costs a save/restore time on each deep sleep and some FOveros traffic, but no 04A process change. Write energy per bit is also higher than ferroelectric, so it suits rare deep-sleep saves, not frequent ones.

## What is new (2026)
- **Samsung:** reported a 5 nm MRAM cell in June 2026, about four months after its 8 nm one; SEMIFIVE + ICY Tech taped out an 8 nm eMRAM SoC at Samsung Foundry. eMRAM is moving down to logic-class nodes.
- **Renesas + TSMC fast embedded MRAM** and Synopsys's eMRAM-for-low-power-SoC material show eMRAM as the standard NVM for advanced-node low-power parts.
- **Semiconductor Engineering, "MRAM getting more attention at smallest nodes":** same trend.

## Effect on C7
Unchanged score. Better grounding for a 14A-E-class MRAM vault (14A-E is a mature 1.4 nm-class node, and eMRAM is now proven around 5-8 nm). Keep 04A untouched.

Sources: https://borecraft.com/2026/06/16/samsung-secures-a-5nm-mram-cell-barely-four-months-after-its-8nm-first/ ; https://www.pulse.bot/semiconductors/news/semifive-and-icy-tech-announce-8-nm-emram-soc-tape-out-at-samsung-foundry-e6697f1d-2e79-4c25-9e4c-1d308a5a5a13/ ; https://www.techinsights.com/ja/node/56787 ; https://www.synopsys.com/articles/emram-low-power-advanced-nodes.html ; https://semiengineering.com/mram-getting-more-attention-at-smallest-nodes ; origin/v2-docs nodes/06E/RELIABILITY.md l.75-77, nodes/04A/RELIABILITY.md l.82.
