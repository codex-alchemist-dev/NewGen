# Round 267: kept-decision reconciliation, next 5 (A4+PW2, XB2, P4, DSP1, ST2)

Research only. Read-only check against origin/v2-docs. All items stay "proposed"; Francis decides.

| Item | Kept decision touched | Remains new | Score |
|---|---|---|---|
| A4+PW2 on-package 48 V input stage | Kept per-island regulators fed from a <=2.4 V rail, N+1 phases, replaceable regulator edge tiles | Already narrowed in r250 to the 48 V -> <=2.4 V input stage. Heads the platform-power group (A4+PW2, PW1, PW3+PW4), all upstream of the kept regulators | none (r250 stands) |
| XB2 display-stream AV2 encoder for XCD-LED | No V2 media decision in v2-docs; V1 Francis note: Zoom/Netflix run on LP-E standard QuickSync MFX, UHE only at start | Whole item; it is a display-link encoder, not a media-playback engine, so the MFX note does not cover it | none |
| P4 UCIe partner-chiplet port on the photonic base | Approved 14A-E roster: UCIe 1.1 at 48G (Klangkerne + PSM to photonic base, l.80) | Opening the same approved PHY to partner chiplets (manageability, secure attach). The PHY itself is covered | none (already scored as reuse, r18) |
| DSP1 MIPI DSI-2 v2.2 TX on Atom | V1 eDP 1.6 on every SKU; approved 14A-E PHY roster P8 (no MIPI C-PHY/D-PHY) | DSI-2 TX sharing the CAM1 C-PHY. Same node-lock question as CAM1: a 14A-E PHY addition needs Francis | none |
| ST2 inline near-storage filter | None | Whole item (host-side filter in the I/O-tile NVMe path) | none |

## Result
- No re-scores. Top 10 unchanged.
- DSP1 and CAM1 now share one Francis question: add a MIPI C-PHY to the approved 14A-E PHY roster.
