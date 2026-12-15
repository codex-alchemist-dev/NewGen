"""Round 26: radio energy from the SoC side (Killer S1 RF/baseband untouched).
V1 (Killer S1 tile + SKU pages): Wi-Fi 7 quad-band per chip, Full MLO, BT 6.2 LE Audio, 5G Sub-6 + mmWave Rel-16+
(firmware-upgradable), AI LinkBoost + Killer Prioritization Engine, SONAR <10 mW, S1 idle <50 mW, Supersaver gates radio
blocks. Rounds 9/14 already proposed W1 Wi-Fi 8, N1/W2 NTN, G1 GNSS, U1 UWB (features, not energy).
Radio watts per activity are the rounds 19-21 assumptions (A).
"""
DAYS={
 'Phone typical':dict(day=12.7,h=dict(light=3.5,llm=0.6,nav=0.5,gaming=0.0,camera=0.4),
     wifi=dict(light=0.4*0.7,llm=0.2*0.7,nav=0,gaming=0.3,camera=0),cell=dict(light=0.4*0.3,llm=0.2*0.3,nav=0.6,gaming=0,camera=0)),
 'Phone heavy':dict(day=27.7,h=dict(light=3.5,llm=1.0,nav=1.25,gaming=1.5,camera=0.75),
     wifi=dict(light=0.4*0.7,llm=0.2*0.7,nav=0,gaming=0.3,camera=0),cell=dict(light=0.4*0.3,llm=0.2*0.3,nav=0.6,gaming=0,camera=0)),
 '594H work day':dict(day=62.7,h=dict(office=5,calls=1.5,video=1.5,llm=1.0,build=0,game=0),
     wifi=dict(office=0.3,calls=0.5,video=0.3,llm=0.1,build=0.3,game=0.3),cell={}),
 '594H heavy day':dict(day=87.6,h=dict(office=5,calls=2,video=1,llm=1.5,build=1,game=0.5),
     wifi=dict(office=0.3,calls=0.5,video=0.3,llm=0.1,build=0.3,game=0.3),cell={}),
 'X9 battery day':dict(day=93.2,h=dict(office=4,calls=1,video=1,llm=1),
     wifi=dict(office=0.3,calls=0.5,video=0.3,llm=0.1),cell={}),
}
# R1 tail-aware batching: HWTD/LP Island defer background transfers into windows when the radio is already awake.
# Basis: cellular RRC tail energy is a large share of background-traffic energy (TailEnder-class studies, G);
# fractions of radio energy saved per activity (A). Wi-Fi tail is short, so Wi-Fi gets a smaller cut.
R1_CELL={'light':0.25,'llm':0.15,'nav':0.10}
R1_WIFI={'light':0.08,'office':0.08,'llm':0.08,'build':0.05}
# R2 MLO link parking: at low offered load keep one link (Wi-Fi 7 EMLSR-style), wake the others on demand
# or for Killer low-latency gaming. Fraction of Wi-Fi watts saved (A).
R2={'light':0.25,'office':0.25,'llm':0.25,'video':0.15,'calls':0.10,'build':0.20,'gaming':0.0,'game':0.0}
# R3 uplink-aware call encoding: BionzXR/MFX encoder picks the most efficient codec the far end accepts (AV1-class)
# and trims bitrate; uplink radio energy ~ partly bitrate-linear. Fraction of call Wi-Fi watts (A).
R3={'calls':0.15}
L=["# Round 26 model output\n","| Day | Radio Wh | R1 batching | R2 link parking | R3 call uplink | All 3 | % of day |","|---|---|---|---|---|---|---|"]
for n,d in DAYS.items():
    rad=sum(d['h'][a]*(d['wifi'].get(a,0)+d['cell'].get(a,0)) for a in d['h'])
    r1=sum(d['h'][a]*(d['cell'].get(a,0)*R1_CELL.get(a,0)+d['wifi'].get(a,0)*R1_WIFI.get(a,0)) for a in d['h'])
    r2=sum(d['h'][a]*d['wifi'].get(a,0)*(1-R1_WIFI.get(a,0))*R2.get(a,0) for a in d['h'])
    r3=sum(d['h'][a]*d['wifi'].get(a,0)*R3.get(a,0) for a in d['h'])
    t=r1+r2+r3
    L.append(f"| {n} | {rad:.2f} | {r1:.3f} | {r2:.3f} | {r3:.3f} | {t:.2f} | {t/d['day']*100:.1f}% |")
L.append("\nStandby is not in this table: the round 7 floor (18.9 mW) already holds modem DRX and Wi-Fi beacon listening.")
L.append("Sensitivity, not counted: phone standby background sync at 12 cellular wakes/h, each ~2 s RRC tail at ~0.6 W (A) = 4.0 mW avg;")
L.append(f"batching to 3 wakes/h saves 3.0 mW = {3.0e-3*17:.3f} Wh over 17 h typical standby ({3.0e-3*17/12.7*100:.1f}% of the day).")
open('radio_model.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
