# Round 16: V1 "Battery · Supersaver 0.8W · Reading on the train" ledger, V1 printed figures vs with proposals. W. Panel excluded (V1: screen 0 Hz between page turns).
rows=[
("1 LPE Darkmont core active","V1 0.18 (min/core)",0.18,"Whisper NTV E1 x0.48 (C17)",0.09),
("LPNPU","V1 '<0.3W Idle'",0.30,"LPNPU retention; GNA analog FE + spiking lane watch (N5/N7, C61) (A 0.03)",0.03),
("Thread Director","V1 '~2-3W Typical' (2.5)",2.5,"R15-1 root + LP Island director event-driven (C73)",0.08),
("IPU","V1 '0.3 W (standby)'",0.30,"camera off; eSRAM as IGZO (R2-IPU-1, C42) (A 5 mW)",0.005),
("Killer S1 idle","V1 '<50 mW'",0.05,"same",0.05),
("SONAR","V1 '<10 mW'",0.01,"same",0.01),
("Klangkerne","V1 1.8 mW",0.002,"same",0.002),
("GNA","V1 '<1 mW'",0.001,"same",0.001),
("ZAM 2 TB self-refresh","not in V1; floorplan 0.161 W x8",1.29,"06E-M >=10x retention (R4-4, C18/C29)",0.129),
("Kache","not in V1 (A SRAM 4 GB retention 4.1 W)",0.0,"IGZO tiers kept, hot tier flushed (K4, C45)",0.005),
("Fabric","decided LP-only dark mode",0.0,"Ember Link copper control (C52) + comb seed F5 (C64)",0.007),
("Display/2DKR at 0 Hz","~0",0.0,"same",0.0),
]
a=b=0
print(f"{'block':28s} {'V1 / baseline':>10s} {'with proposals':>15s}")
for n,s1,w1,s2,w2 in rows:
    a+=w1;b+=w2; print(f"{n:28s} {w1:10.3f} {w2:15.3f}   [{s1} | {s2}]")
print(f"{'TOTAL (Druid power-cut)':28s} {a:10.2f} {b:15.2f}   vs V1 0.8 W")
print(f"{'TOTAL (hub Druid 3 W floor)':28s} {a+3:10.2f} {b+3:15.2f}")
print("Note: Kache SRAM line excluded from V1 baseline (V1 never budgets it); with SRAM retention baseline would be +4.1 W more.")
