# 2DKR round 3: ZAM-backed power with K1 damage tracking. All inputs are estimates (see round-3-residency.md).
ZAM=1.8; KACHE=0.4; LINK=0.0097   # pJ/bit
OP=15; PASS=2                      # pJ per composed layer-px; pJ per px to pass an unchanged composed tile through
L=4; BPP_LAYER=8; C_ACTIVE=2.0; C_STATIC=3.0; BPP_OUT=12
targets={'16K60 (16384x9600, V1 Display page)':(16384*9600,60),'16K60 (15360x9600, V1 generator)':(15360*9600,60),'16K60 (15360x8640)':(15360*8640,60),'4K1000':(3840*2160,1000)}
def W(gbs,pj): return gbs*8*pj/1000
for name,(px,hz) in targets.items():
  print('==',name)
  print(f"  full residency 8B 2:1 = {px*L*BPP_LAYER/C_ACTIVE/1e9:.2f} GB ; static layers 3:1 = {px*L*BPP_LAYER/C_STATIC/1e9:.2f} GB ; composed frame 3:1 = {px*BPP_OUT/C_STATIC/1e9:.2f} GB")
  for f in (0.05,0.10,1.0):
    rd=px*f*L*BPP_LAYER/C_ACTIVE*hz/1e9          # damaged layer reads, ZAM
    logic=px*f*L*hz*OP*1e-12
    link=px*hz*BPP_OUT*8*LINK*1e-12
    # A: Panel Replay selective update -> unchanged tiles neither read nor sent
    linkA=link*f
    A=W(rd,ZAM)+logic+linkA
    # B: panel needs full scan-out; unchanged composed tiles from last scan-out (compressed 3:1)
    rdB=px*(1-f)*BPP_OUT/C_STATIC*hz/1e9; wrB=px*f*BPP_OUT/C_STATIC*hz/1e9
    passB=px*(1-f)*hz*PASS*1e-12
    BK=A-linkA+link+W(rdB+wrB,KACHE)+passB
    BZ=A-linkA+link+W(rdB+wrB,ZAM)+passB
    print(f"  damage {f*100:.0f}%: layer reads {rd:.1f} GB/s (ZAM {W(rd,ZAM):.2f} W), logic {logic:.2f} W | A PanelReplay {A:.2f} W | B full scan, last-scan-out in Kache {BK:.2f} W (+{rdB+wrB:.0f} GB/s) | B all-ZAM {BZ:.2f} W")

# V1 colour depth check: 96-bit (12 B/px) layers, full redraw from Kache at 2:1, and 10% damage all-ZAM
for name,(px,hz) in targets.items():
  for B in (8,12):
    full=px*L*hz*OP*1e-12 + W(px*L*B/2*hz/1e9,KACHE) + px*hz*BPP_OUT*8*LINK*1e-12
    f=0.10; rd=px*f*L*B/2*hz/1e9
    dz=W(rd,ZAM)+px*f*L*hz*OP*1e-12+px*hz*BPP_OUT*8*LINK*1e-12+W(px*(1-f)*BPP_OUT/3*hz/1e9+px*f*BPP_OUT/3*hz/1e9,ZAM)+px*(1-f)*hz*PASS*1e-12
    print(f"{name} {B}B/px: full redraw Kache 2:1 {full:.2f} W ; 10% damage all-ZAM {dz:.2f} W")
