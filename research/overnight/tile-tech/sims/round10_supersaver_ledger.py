# Round 10: Supersaver floor ledger (V1: Supersaver 0.5-5 W; "0.8 W reading on the train"). Sum battery-tagged proposals in their always-on state. mW.
items=[("ZAM 8 stacks self-refresh with 06E-M >=10x retention (R4-4, C18/C29)",340*0+129,"C18: 1.29 W SR today -> ~0.129 W at 10x"),
("Kache IGZO tiers kept, hot tier flushed (K4, C45) incl. periphery (A)",5,"cells ~0.02 mW + periphery A"),
("IPU 1.25 GB eSRAM as IGZO (R2-IPU-1, C42)",1,"~uW cells + periphery A"),
("FOveros rings parked, athermal + NV trim servo (F1, C30/C40)",60,"0.06 W"),
("Comb standby seed laser (F5, C64)",5,"must be <=5 mW"),
("Ember Link copper control (A3', C52)",2,"1-2 mW"),
("LP Island retention SRAM + mailbox (L1/L2, C57)",0.13,""),
("HWTD root director awake (V1 ~2-3 W typical active; standby slice A)",20,"A"),
("Foresight predictor on LPNPU (T1, C57)",0.025,""),
("Always-on sensing: Loihi lane + GNA analog FE + 802.11bf (N5-N7, C61)",1+0.05+3,"upper-mid"),
("Event Overlay / display-direct static panel refresh (R5-1, C25 lower)",22,"display decode path; panel power excluded"),
]
tot=0
for n,mw,_ in items: tot+=mw; print(f"  {mw:8.2f} mW  {n}")
print(f"  total {tot:.0f} mW of the 500 mW Supersaver floor ({tot/5:.0f}%), leaving {500-tot:.0f} mW for CPU cluster, PMIC/VR quiescent, Wi-Fi keepalive")
print("  Without the proposals: ZAM SR 1,290 + rings parked w/ heaters 106,000 (or dark: µs wake lost) + SRAM Kache 4,100-41,000 + IPU SRAM 1,300-12,800 mW")
