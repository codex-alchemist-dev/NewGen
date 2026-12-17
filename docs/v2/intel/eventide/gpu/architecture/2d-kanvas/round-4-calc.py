# 2DKR round 4: full redraw at V1 16384x9600, 60 Hz, V1 96-bit (12 B/px) layers. Estimates; see round-4-full-redraw.md.
ZAM,KACHE,LINK=1.8,0.4,0.0097
px=16384*9600; hz=60; L=4; B=12
def comp(z):   # Puretone per-channel lossless: RGB planes 2:1, MCY planes zero-run coded (zero tile-plane ~1% cost)
    rgb=48/2; mcy=48*((1-z)/2+z*0.01); return 96/(rgb+mcy)
for z in (0.5,0.8,0.9,1.0): print(f"MCY zero tile-planes {z:.0%}: {comp(z):.2f}:1")
def logic_pj(active_ch, opaque_copy=False):  # 6 pJ fixed (fetch/decompress/pipe) + 1.5 pJ per active channel blend
    return 4.0 if opaque_copy else 6+1.5*active_ch
def run(name,c,layers_read,pj,kache_budget_GB):
    rd=px*layers_read*B/c*hz/1e9                       # GB/s
    res=px*L*B/c/1e9                                   # GB, all layers
    vis=px*layers_read*B/c/1e9                         # GB that is actually read
    fk=min(1,kache_budget_GB/vis)
    mem=rd*8*(fk*KACHE+(1-fk)*ZAM)/1000
    lg=px*layers_read*hz*pj*1e-12
    lk=px*hz*B*8*LINK*1e-12
    print(f"{name}: comp {c:.2f}:1, read {rd:.0f} GB/s, residency {res:.2f} GB (read set {vis:.2f} GB, {fk:.0%} in Kache), mem {mem:.2f} W, logic {lg:.2f} W, link {lk*1e3:.0f} mW -> TOTAL {mem+lg+lk:.2f} W")
print("-- baseline round 3: 2:1, 15 pJ, all Kache")
run("baseline",2.0,4,15,99)
for kb in (1.0,2.5):
  print(f"-- Kache budget for 2DKR: {kb} GB")
  run("S1 strict worst: 4 translucent full-screen layers, MCY 80% zero",comp(0.8),4,logic_pj(3.6),kb)
  run("S1 with MCY 50% zero (colour-heavy)",comp(0.5),4,logic_pj(4.5),kb)
  # S2: tile classification: per tile, layers under an opaque tile are not fetched; zero-alpha tiles skipped. avg 1.6 layers read, 1 of them opaque copy
  c=comp(0.8); pj=(1*logic_pj(0,True)+0.6*logic_pj(3.6))/1.6
  run("S2 desktop full redraw, opaque/zero-alpha skip (1.6 layers read)",c,1.6,pj,kb)
