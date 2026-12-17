# 2DKR round 6: strict worst (4 full-screen layers, every tile changing) at V1 16384x9600, 60 Hz, 96-bit, with L2+L5 and MEASURED ratios. No L4.
ZAM,KACHE,LINK=1.8,0.4,0.0097
px=16384*9600; hz=60; L=4; B=12
cases={'worst real frame (NASA, Puretone fewest-tones)':(5.67,0.30),
       'stress: +-32 LSB noise on every lit value, worst page (SKU page)':(2.84,0.30),
       'stress median (14 pages)':(3.30,0.47),
       'real-frame median (14 pages)':(52.7,0.59)}
def run(r,c,kb,l2=True):
    pj=15*(1-c)                       # L5: constant tile-planes cost ~0 per px (blend once per tile); else 2.5 pJ per plane-px
    if l2: pj*=0.91                   # L2 exact narrow datapath on near-zero lit planes (round 5: ~9%)
    rd=px*L*B/r*hz/1e9; rs=px*L*B/r/1e9; fk=min(1,kb/rs)
    mem=rd*8*(fk*KACHE+(1-fk)*ZAM)/1000; lg=px*L*hz*pj*1e-12; lk=px*hz*B*8*LINK*1e-12
    return mem+lg+lk,rd,rs,pj
for n,(r,c) in cases.items():
    for kb in (0.5,1.0,2.0):
        w,rd,rs,pj=run(r,c,kb); print(f"{n}: ratio {r}:1, const {c:.0%}, {pj:.1f} pJ/layer-px, read {rd:.0f} GB/s, read set {rs:.2f} GB, Kache {kb} GB -> {w:.2f} W")
