GHz=1.25; ppc=8; core=ppc*GHz  # G layer-px/s per core
def mp(w,h): return w*h/1e6
R={'16K':(15360,8640),'8K':(7680,4320),'4K':(3840,2160)}
cases=[('16K',60),('8K',240),('4K',1000),('8K',60)]
L=4
print("core G/s",core)
for r,hz in cases:
  px=mp(*R[r])*1e6; ops=px*L*hz/1e9
  line_us=1e6/hz/R[r][1]
  print(f"{r}{hz}: layer-px {ops:.1f} G/s -> cores {ops/core:.2f}; 8c load {ops/(8*core)*100:.0f}% ; 16 lines lead {16*line_us:.1f}us; ahead-of-time full frame 8c {px*L/(8*core*1e9)*1e3:.2f} ms 16c {px*L/(16*core*1e9)*1e3:.2f} ms")
# energy
pj_zam=1.8; pj_kache=0.4; pj_link=0.0097; pj_op_3=10; pj_op_6=15
for r,hz in [('16K',60),('4K',1000)]:
  px=mp(*R[r])*1e6
  logic=px*L*hz*pj_op_6*1e-12
  link=px*hz*12*8*pj_link*1e-12
  print(f"--- {r}{hz}: logic {logic:.2f} W, link {link*1e3:.1f} mW")
  for Bpp in (12,8,4):
    for comp in (1,2,2.5):
      gbs=px*L*hz*Bpp/comp/1e9
      for name,pj in (('ZAM',pj_zam),('Kache',pj_kache)):
        mem=gbs*8*pj*1e-3
        print(f"  {Bpp}B/px comp{comp} {name}: read {gbs:.0f} GB/s mem {mem:.2f} W total {mem+logic+link:.2f} W")
  # writeback if not inline
  wb=px*hz*12/1e9; print(f"  write-back avoided {wb:.1f} GB/s = {wb*8*pj_zam*1e-3:.2f} W at ZAM")
  for Bpp,comp in ((8,2),(8,2.5),(12,1)):
    print(f"  residency {Bpp}B comp{comp}: {px*L*Bpp/comp/1e6:.0f} MB")
