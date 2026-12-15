# Brief-number consistency pass (Dec 16)

Every number in `MORNING-BRIEF.md` checked against the `.out` file that produced it.

| Brief claim | Source | Status |
|---|---|---|
| A4: 2 kW ≈ 2,400 A | deep/power_model.out: 2,512 A at 0.8 V | **Fixed → ~2,500 A at 0.8 V** (brief + appendix) |
| A4: ~84 vs ~5,000 balls | deep/power_model.out: 84 vs 5,025 | OK |
| A4: +2.8 °C | fit/out: base 94.7 → a4only 97.5 °C | OK |
| A4: +2.5-8 % V8 burst | loops/pushes_model.out | OK |
| B1 0.66 mm², C2 0.4 mm² | round3/value_per_mm2.out | OK |
| C1 732 → 1,500 tok/s, 84 → 42 mJ, 70B 1.3× | round18/c1_rerun.out | OK |
| H1 ~6-10 W at V1, ~36 W at 2 kW | round4/h_items_model.out (6.4-9.9 W; 36 W at 20 TB/s) | OK |
| CAM1 ~55 Gbps | round8/phone_flagship_model.out | OK |
| B6c 101 °C / 91 °C | fit/out full vs full_held: 101.1 / 90.7 | OK |
| PH1 ~19 → ~10 mW | round7/atom_phone_model.out: 18.9 → 10.2 | OK |
| Boot 262 → 59 ms | round7/atom_phone_model.out | OK |
| PW1 ~19 W; PW2 ~99 W | round11/power_model.out | OK |
| Yield ~62 % → ~99.5 % (X9) | round13/dft_model.out: 61.6 → 99.52 at 99 % KGD coverage | OK |
| XB2 ~6.9:1 | round14/borrow_model.out | OK |
| Atom adds +7 %, tiles 130-145 mm², 3-level 63 % | round15/atom_fit.out: +6.8-7.6 %, 129.6-144.8, 63 % | OK |
| U9 HX ~82 % | round15/core_fit.out: 82 % base, 84 % with adds | **Clarified → ~82-84 %** |
| X7 ≤63 %, X9 B6c 77 % | round16/xeon_fit.out included C8 (27.5 mm²), withdrawn in r18 | **Re-run without C8 → X7 ≤62 %, X9 76 %** (old output kept as xeon_fit_r16.out) |
| ±30 % sweep: U9 HX 64-103 % | round16/sensitivity.out | OK |
| OX3 0.16 mW; OX4 20 Mbps-class | round17/ox_model.out (0.16 mW; 19.64 Mbps) | OK |
| ST3 83 s, ~0.9 Wh | round18/loop2_model.out | OK |
| C3 8-17× UPI; C5 ~3.2× | round18/loop2_model.out | OK |
| G1/U1/N1 ~3-4 mm² 14A-E | round9/wireless_model.out gives UWB 1.5 + 15.4 0.2; GNSS/NTN areas are from round9 doc estimates (A) | OK, noted as estimate |
| Storage line still said "battery-backed persistence" | round 18 re-scope | **Fixed → guaranteed-hibernate reserve** |

No number in the brief contradicts its source after these fixes.
