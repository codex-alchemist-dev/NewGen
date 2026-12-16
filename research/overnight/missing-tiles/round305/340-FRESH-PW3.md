# 340 · Freshness pass, rank 32: PW3+PW4 (charge-aware AFFINITY + bypass charging)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

**Item:** HWTD/AFFINITY forecasts load and picks bypass charging (power straight from the adapter, battery idle) before a heavy task, and shares one skin-temperature budget between charger heat and the tiles. Proposed only; Francis decides. Platform-power owner is open question 5 in FRANCIS-QUESTIONS.md (with A4+PW2 and PW1, all upstream of the kept per-island regulators).

**Kept-decision check (first):** no bypass-charging, charge-aware or battery-bypass text in origin/v2-docs docs. Not covered.

**Freshness since r234 (OnePlus load-reactive bypass, Jan 2026):** laptop bypass is still a scattered, user-requested OEM feature. The search returned only HP and ASUS community threads and a Framework forum thread asking for it or for charge limits. No laptop product found that forecasts load or shares a skin budget with charging.

**Verdict:** no re-score. PW3+PW4 stays rank 32. The surviving novelty is still the load forecast and the shared thermal budget.

Sources: r234 (Android Authority, 30 Jan 2026); https://zentalk.asus.com/t5/others/battery-bypass-option-on-asus-tuf-laptops/m-p/132097 ; https://community.frame.work/t/bypass-charging/32198 ; https://h30434.www3.hp.com/t5/Gaming-Notebooks/Bypass-charging-support/m-p/9695639
