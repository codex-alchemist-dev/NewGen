"""Round 24: what the SoC side can do about display energy (panel tech untouched).
Reuses the day budgets of rounds 19 (Atom Ultra phone), 20 (Core Ultra 9 594H) and 21 (X9 on battery).
V1 already has: Refresh On Demand (down to 0 Hz, panel holds the image), Thread Director 'Display Refresh-On-Demand
Coordination', 2DKR 16-layer overlay compositor with the display controller reading its output buffer directly
(<1 W full composition, <100 mW static desktop), full VRR, DSC 1.2a, iDP 1.0, eDP 1.6 (eDP 1.5+ carries Panel Replay /
selective update), HDR10+ Ultra / Dolby Vision 2 tone-mapping on BionzXR.
Labels: (G) grounded/published, (A) my assumption, (S) speculative.
"""
# ---- day budgets: hours per activity, display W per activity (copied from rounds 19-21) ----
DAYS={
 'Phone typical (18.5 Wh)':dict(batt=18.5,day=12.7,mem_pJ=4.0,mp=5.5,link_mW=40,
     h=dict(light=3.5,camera=0.4,gaming=0.0,llm=0.6,nav=0.5),disp=dict(light=1.3,camera=1.3,gaming=1.5,llm=1.3,nav=2.0)),
 'Phone heavy (18.5 Wh)':dict(batt=18.5,day=27.7,mem_pJ=4.0,mp=5.5,link_mW=40,
     h=dict(light=3.5,camera=0.75,gaming=1.5,llm=1.0,nav=1.25),disp=dict(light=1.3,camera=1.3,gaming=1.5,llm=1.3,nav=2.0)),
 '594H work day (70 Wh)':dict(batt=70,day=62.7,mem_pJ=1.28,mp=5.0,link_mW=80,
     h=dict(office=5.0,calls=1.5,video=1.5,llm=1.0,build=0,game=0),disp=dict(office=3,calls=3,video=3.5,llm=3,build=3,game=3.5)),
 '594H heavy day (70 Wh)':dict(batt=70,day=87.6,mem_pJ=1.28,mp=5.0,link_mW=80,
     h=dict(office=5.0,calls=2.0,video=1.0,llm=1.5,build=1.0,game=0.5),disp=dict(office=3,calls=3,video=3.5,llm=3,build=3,game=3.5)),
 'X9 battery day (70 Wh)':dict(batt=70,day=93.2,mem_pJ=1.28,mp=6.4,link_mW=100,
     h=dict(office=4.0,calls=1.0,video=1.0,llm=1.0),disp=dict(office=4,calls=4,video=4.5,llm=4)),
}
# ---- D1 content-adaptive refresh governor (fraction of display W saved, beyond V1 ROD + VRR) ----
# Basis: Samsung Display Note20 variable refresh 'up to 22%' display power vs fixed 120 Hz (G, vendor).
# V1 ROD already takes static frames to 0 Hz and VRR already follows games/video, so only the 'active but slow'
# remainder is new: typing, cursor, token streaming, slow map pan held at 30-48 Hz instead of 60-120 (A).
D1={'light':0.05,'office':0.05,'llm':0.06,'nav':0.04,'calls':0.03,'video':0.01,'camera':0.0,'gaming':0.0,'game':0.0,'build':0.04}
# ---- D4 luminance-only perceptual budgeting (fraction of display W) ----
# OLED power ~ emitted luminance; literature reports ~10-25% perceptually-lossless dimming (G, PARVAI/ShutPix-class).
# Taken at the low end, luminance-only (no hue moves: Puretone-safe), off for camera viewfinder and creator/reference modes (A,S).
EMIT=0.70  # emission share of OLED panel power at typical APL (A)
CUT={'light':0.10,'office':0.10,'llm':0.10,'nav':0.08,'calls':0.08,'video':0.05,'camera':0.0,'gaming':0.06,'game':0.06,'build':0.10}
C10_TIME=0.05  # C10 already blanks 5% of screen-on time; D4 applied to the remaining 95% only
# ---- D2 compressed layer surfaces (lossless, 2x typical on UI) ----
# 2DKR composes inline and scans out (V1), so no full-frame write-back; the cost left is reading the layers.
# Layer read per changed frame ~1.5 screens x 4 B/px (A). Changed-frame rate per activity (A). Video and game
# surfaces already compressed by MFX / Druid (C25 + render-target compression), so 0 there.
HZ={'light':25,'office':20,'llm':15,'nav':40,'calls':30,'video':0,'camera':0,'gaming':0,'game':0,'build':10}
RATIO=2.0
# ---- D3 damage-region composition + selective update on iDP (link-level SU already in eDP 1.5+/1.6) ----
# Small-update fraction of changed frames (A): reading/typing/token streaming mostly one line or a cursor.
SMALL={'light':0.6,'office':0.6,'llm':0.8,'nav':0.1,'calls':0.0,'video':0,'camera':0,'gaming':0,'game':0,'build':0.5}
LINK_IDLE_SHARE=0.7  # link power avoided while only a small region moves (ALPM between bursts) (A)

LIGHT_W={'Phone typical (18.5 Wh)':2.0,'Phone heavy (18.5 Wh)':2.0,'594H work day (70 Wh)':5.8,'594H heavy day (70 Wh)':5.8,'X9 battery day (70 Wh)':10.0}  # light/office W from rounds 19-21
rows={}
L=["# Round 24 model output\n","| Day | Display Wh | D1 refresh gov. | D2 FB compr. | D3 damage+SU | D4 lum. budget | All 4 | % of day |","|---|---|---|---|---|---|---|---|"]
for name,d in DAYS.items():
    disp=sum(d['h'][a]*d['disp'][a] for a in d['h'])
    s1=sum(d['h'][a]*d['disp'][a]*D1.get(a,0) for a in d['h'])
    s4=sum(d['h'][a]*d['disp'][a]*EMIT*CUT.get(a,0)*(1-C10_TIME) for a in d['h'])
    s2=0;s3=0
    for a,hr in d['h'].items():
        bps=d['mp']*1e6*4*1.5*HZ.get(a,0)
        s2+=hr*bps*(1-1/RATIO)*8*d['mem_pJ']*1e-12
        s3+=hr*(d['link_mW']*1e-3*SMALL.get(a,0)*LINK_IDLE_SHARE*0.5 + bps*SMALL.get(a,0)*0.8*8*d['mem_pJ']*1e-12/RATIO)
    # D3: half the small-update link saving is already taken by V1 eDP 1.6 Panel Replay (A); composition-read part
    # is taken after D2 compression so the two don't double count.
    tot=s1+s2+s3+s4*(1-0)  # D1 and D4 act on different terms (refresh-driven vs emission) -> additive to first order
    rows[name]=(disp,s1,s2,s3,s4,tot)
    L.append(f"| {name} | {disp:.2f} | {s1:.2f} | {s2:.3f} | {s3:.3f} | {s4:.2f} | {tot:.2f} | {tot/d['day']*100:.1f}% |")
L.append("\nWh saved per day. D2/D3 are SoC memory + link only; D1/D4 are panel watts the SoC avoids by what it sends.")
for name,(disp,s1,s2,s3,s4,tot) in rows.items():
    d=DAYS[name]; L.append(f"- {name}: display is {disp/d['day']*100:.0f}% of the day; all four cut display energy {tot/disp*100:.1f}% = {tot/d['day']*100:.1f}% of the day; extra light/office minutes ~{tot/LIGHT_W[name]*60:.0f} (at {LIGHT_W[name]:.1f} W).")
open('display_model.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
