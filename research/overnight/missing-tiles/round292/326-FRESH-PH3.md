# Round 292: freshness pass, rank 23, PH3+TH3 (skin-temperature limits + predictive skin throttle)

Research only. Last checked in r180 (second pass) and r250 (third pass). Reconciled in r261: die sensing is the kept Island Sense Mesh; PH3+TH3 adds chassis skin sensors and a skin model in HWTD. Open Francis question (r175): accept metal-class touch limits as the cost of the all-sapphire Ceraluminesium skin, or treat grip zones differently (any change must keep the outer skin full doped sapphire, per Ceraluminesium V2 rules).

## Search (Dec 16 2026)
- "laptop skin temperature limit touch surface IEC 62368-1 2026 predictive skin temperature control laptop" (standard).
- Only patents and user-guide pages came back. Not cited before in this research:
  - **US 10,152,099 "Skin material design to reduce touch temperature"**: prior art that skin material choice is itself a touch-temperature lever, which is exactly the trade-off in the Ceraluminesium question (sapphire conducts heat far better than plastic, so it feels hotter at the same temperature).
  - **US 11,360,528 and US 11,966,268 "Thermal management of electronic user devices based on user activity"**: prior art for setting the skin limit from what the user is doing (e.g. on a lap vs on a desk), which fits PH3's predictive throttle using A2's hinge and contact sensors.
  - US 10,528,102 (skin temperature sensors in portable devices) matches the existing picture. Grant dates were not shown in the results.
- Lenovo user guides (Legion, LOQ, IdeaPad) warn users to avoid constant contact with hot sections: shipping laptops still handle hot zones by warning, not by control.
- No 2026 paper or product found.

## Effect
- No re-score (rank 23). The new prior art supports both halves (activity-aware limit; material as a touch lever) and sharpens the Francis question: on a sapphire skin, the activity-aware limit is the main tool, since the material lever is fixed by the Ceraluminesium rules.

Sources: https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10152099 ; https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11966268 ; https://download.lenovo.com/pccbbs/pubs/legion_5_15_7/html_en/EN/avoid_specific_hot_sections.html
