# 2DKR round 7: desktop-day energy budget, Q5 split figures, awake cost. All inputs are estimates unless cited.
ZAM,KACHE,LINK=1.8,0.4,0.0097
B=12
# energy per layer-px (L5 median 5.6 pJ on 14A-E); 06E energy/op factor 0.10/0.22 (floorplan node table)
PJ14=5.6; F06=0.10/0.22
STATIC14=0.08     # W, 2DKR static on 14A-E at static desktop (V1 "<0.1W")
LEAK06=0.39       # V1 hub: 06E "-61% idle leakage vs 14A"
def act(px,layers,hz,damage,ratio,kache=True,pj=PJ14,static=STATIC14,extra_reads=0):
    lp=px*layers*hz*damage
    logic=lp*pj*1e-12
    mem=(px*layers*B/ratio*hz*damage+extra_reads)*8*(KACHE if kache else ZAM)*1e-12
    link=px*hz*damage*B*8*LINK*1e-12       # Panel Replay: only damaged tiles sent
    return logic+mem+link+static
res={'4K':3840*2160,'16K':16384*9600}
# activity: (layers, refresh Hz chosen by K8, damage share per refresh, ratio of damaged content, hours)
day={'browse (scroll via K7 offsets, page loads)':(4,120,0.08,3.3,3),
     'office (typing, cursor, K8 at 40 Hz)':(3,40,0.01,3.3,3),
     'video in a browser window (24 fps cadence, video layer 50% of screen)':(3,48,0.5,3.3,2)}
for rn,px in res.items():
    tot14=tot06=0
    print("==",rn)
    for n,(l,hz,d,r,h) in day.items():
        # video: the video layer itself is a YUV 4:2:0 10-bit surface (1.875 B/px) from MFX in ZAM, read once per decoded frame on half the screen
        extra = px*0.5*1.875*24 if 'video' in n else 0
        w14=act(px,l,hz,d,r,extra_reads=extra)
        w06=act(px,l,hz,d,r,pj=PJ14*F06,static=STATIC14*LEAK06,extra_reads=extra)
        tot14+=w14*h; tot06+=w06*h
        print(f"  {n}: 14A-E {w14*1000:.0f} mW | split (always-on core on 06E) {w06*1000:.0f} mW | {h} h")
    print(f"  8-hour day: 14A-E {tot14:.2f} Wh ; split {tot06:.2f} Wh")
# awake cost (V1 figures)
print("awake: 2DKR static <0.1 W (V1) ; Druid 3 W floor (V1) ; dGPU desktop idle 5-12 W (V1 2DKR page)")
# Q5 split area
logic14=0.9+2.45+0.6+5.6*4/16+0.5+0.6; sram14=1.25+0.2
print("always-on part on 14A-E: logic %.2f + SRAM %.2f mm2 -> on 06E: %.2f mm2 (x1.15 %.2f)"%(logic14,sram14,logic14/(60/14)+sram14/(9.2/4.4),(logic14/(60/14)+sram14/(9.2/4.4))*1.15))
