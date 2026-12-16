# Round 263: kept-decision reconciliation, next 5 (XB4, XB1, PW3+PW4, B6=AUD3, P3)

Research only. Read-only check against origin/v2-docs. All items stay "proposed"; Francis decides.

| Item | Kept decision touched | Remains new | Score |
|---|---|---|---|
| XB4 Hexa RAW 6-channel path in IPU 8.2 | Kept move of IPU 8.2 to 06E beside BionzXR (node rule card, Dec 15); V1 IPU page (201 MP, Intel x Sony) | Whole item; the path now sits in the 06E IPU, wording only | none |
| XB1 = tile-tech DS1+DS2 | Merged (r35); kept display tile + overlay planes (Elementalist §7b) | Handled in tile-tech DS1/DS2 | n/a |
| PW3+PW4 charge-aware AFFINITY + bypass charging | Kept per-island regulators, N+1 phases, replaceable regulator edge tiles (FRANCIS-DECISIONS l.77-106) | Whole item. The kept regulators sit downstream of the package rail; the charger path and AFFINITY charge policy are upstream of them. Related to A4+PW2 (r250: narrowed to the 48 V -> <=2.4 V input stage), so PW3+PW4 and A4+PW2 are listed as one platform-power group | none |
| B6=AUD3 audio-haptic waveform engine | None (no haptic hits in v2-docs) | Whole item, extends V1 Klangkerne | none |
| P3 HNPU partitions as HWTD-schedulable cores | Kept HWTD "director cores" (Francis card, Dec 15 21:31: Atom 1, X9 ~8, scales per SKU); Eventide "scalability through cores" principle | Whole item. It applies the kept principle to the HNPU; not a security item, so the zero-cost security rule does not apply | none |

## Result
- No re-scores. Top 10 unchanged.
- New grouping note: PW3+PW4 and A4+PW2 form one platform-power group upstream of the kept regulators.
