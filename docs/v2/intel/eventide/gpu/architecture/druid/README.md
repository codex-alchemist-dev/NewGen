# Druid V2 (Xe4E · Intel 06E) — design notes

Working notes from the "Design Druid V2" thread (started Dec 17 2026). Document only: technologies, research, decisions, sources. No page plans.

## Brief (Francis, Dec 17, relayed via Lumen and the coordinator)
- Druid is Eventide's power-efficient GPU, with a different purpose from Elementalist.
- "Elementalist to druid is solar eclipse to lunar eclipse basically."
- Every Druid proposal is judged on performance per watt and on snappiness at low power, not on peak performance.
- By the Lunar Eclipse rule (Francis, Dec 17), nothing may slow work or snappiness: no efficiency trick that adds latency.
- Standing rule (Francis, Dec 17): "Just follow through with V1 basically. Remember that V2s job is to be more detailed, and if possible, improve. Never change the entire point of a tile."

Status tags: **Kept** (Francis decided) · **Proposed** (awaiting Francis) · **Open** (still being worked). As of Dec 17, nothing in this folder is Kept.

| File | Topic |
|---|---|
| [v1-framing.md](v1-framing.md) | V1 Druid page, hub, family and SKU text, quoted verbatim |
| [v1-conflicts.md](v1-conflicts.md) | V1-vs-V1 and V1-vs-real-world conflicts, web-checked |
| [inherited.md](inherited.md) | What Druid inherits from the locked nodes, Elementalist V2, CPU rounds and standing rules |
| [round-1-proposals.md](round-1-proposals.md) | Round 1 proposals D1–D9 with precedent, cost and what must come true |
| [open-questions.md](open-questions.md) | Q1–Q10 for the coordinator, each with a recommendation |

Order of work: V1 read → conflicts → round 1 (cache, gating, clocks, binning, RT, AI formats, hybrid GPU, Hush Frames) → polish loops on what Francis keeps → Druid as a whole (lineup, power, headline numbers).
