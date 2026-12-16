# How the TOP-10 answers depend on each other (research only, no rulings)

Some answers change what other questions even mean. Ruling in this order avoids re-asking.

## Suggested order

1. **#2 Undocked vs docked** first. It decides whether spec sheets list full silicon or per-context numbers. #5 (who gets the dock), #8 (V8 lives in the dock) and DK-1 (4-tile part with no dock) all read off it.
2. **#3 Xeon form factor** next. If Xeon is laptop-only, the dock is its only 2 kW path; if a socketed variant exists, that variant needs its own power story and #2 gains a fourth context (rack).
3. **H1 GPU lineup.** Which tiles exist sets the tile counts that #2's per-context table uses, and whether a Core Ultra HKX (#5) gets an E1080 or a smaller card.
4. **#5 Unleashed + GPU** then **#8 V8 scope**. Both are "which SKUs reach Unleashed"; answering #5 first fixes the set #8 works from.
5. **#4 i500** and **#10 Kache** together. Both are about what "classic" i500 keeps (Kache 1–4 GB, Druid, wake features).
6. **#6 ST lead**, **#7 Atom counts**, **#9 Wi-Fi 8**: independent, any order.

## Links

| If Francis decides… | …it settles or changes |
|---|---|
| #2 = per-context specs | DK-1 needs a call (X9-597HX); #8 option C ("dock-gated V8 on all 46") becomes natural |
| #2 = docked-peak product | #8 option A/B (K-only V8) fits; spec totals stay |
| #3 = mobile only | UPI / 1S–8S rows go; DK-3 "workstation" wording goes; Q2 stays three contexts |
| #3 = adds socketed SKUs | new SKUs; #2 gains a rack context; datacenter accelerators fit |
| H1 = overview canon | U3/U5/U7 tiles shrink; a U HKX (#5) would carry a small card, not an E1080 |
| H1 = SKU canon | overview E770 tag ("rivals RTX 5090") changes; #5 U HKX = one 220-core tile |
| #5 = add Core Ultra HKX | +1–4 SKUs; #8 V8 set grows by the same; R1 Core Ultra can reach 256 TOPS |
| #8 = per-tile octet | X9 has 4 octets; V8 power at dock scales ×4 (feeds #2's dock figures) |
| #4 = keep CPU-less always-on block | #10: i500 Kache stays plausible; NC-7/NC-8 fixed by rewording |
| #4 = truly classic | #10: i500 Kache likely goes too; Druid moves to its own tile |
| #6 = raise UHP clock | #8: V8 multiplier (10 GHz / turbo) shrinks unless V8 also rises |
| #7 = model canon | Atom family pages change; NC-10 (Druid class by name) still open |
| #9 = Wi-Fi 8 | Killer S1 tile changes on 99 SKUs; independent of everything else |
