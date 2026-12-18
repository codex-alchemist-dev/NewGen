"""Kache Kore round 7: sourced hit-latency split, GPU toward the CPU figure, 488k context under load.
Sources (S) are files in ./cacti (CACTI 7, HP Labs, built from the Software Heritage archive) or papers named
in ROUND7.md. A = assumption made here. Everything else carries over from ACTIVE.md / ROUND6.md."""
import re, os, math
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cacti")
def cacti(name):
    o = open(os.path.join(D, name)).read()
    A = [float(x) for x in re.findall(r"H-tree input delay \(ns\):\s*([\d.]+)", o)]
    B = [float(x) for x in re.findall(r"H-tree output delay \(ns\):\s*([\d.]+)", o)]
    dec = [float(x) for x in re.findall(r"Decoder \+ wordline delay \(ns\):\s*([\d.]+)", o)]
    bl = [float(x) for x in re.findall(r"Bitline delay \(ns\):\s*([\d.]+)", o)]
    sa = [float(x) for x in re.findall(r"Sense Amplifier delay \(ns\):\s*([\d.]+)", o)]
    cmp_ = float(re.search(r"Comparator delay \(ns\):\s*([\d.]+)", o)[1])
    h, w = map(float, re.search(r"Cache height x width \(mm\):\s*([\d.]+) x ([\d.]+)", o).groups())
    wire = float(re.search(r"Delay Optimal\s+Repeater size - [\d.]+\s+Repeater spacing - [\d.]+ \(mm\)\s+Delay - ([\d.]+)", o)[1])
    return dict(area=h*w, d_core=dec[0]+bl[0]+sa[0], d_tree=A[0]+B[0], t_core=dec[1]+bl[1]+sa[1], t_tree=A[1]+B[1],
                cmp=cmp_, wire=wire, acc=float(re.search(r"Access time \(ns\):\s*([\d.]+)", o)[1]))
b12 = cacti("kache_bank_12MB_22nm_global.out"); b1 = cacti("kache_bank_1MB_22nm_global.out")
for n, b in (("12 MB", b12), ("1 MB", b1)):
    print(f"CACTI 22 nm {n} bank (S): area {b['area']:.2f} mm2, access {b['acc']:.2f} ns | data core {b['d_core']:.3f} + H-tree {b['d_tree']:.3f} | "
          f"tag core {b['t_core']:.3f} + H-tree {b['t_tree']:.3f} + compare {b['cmp']:.3f} | global wire {b['wire']*1000:.0f} ps/mm delay-optimal")
WIRE = (b12['wire'], b12['wire']*1.3)          # S: delay-optimal, and CACTI's own 30% delay-penalty H-tree wire
TL = 0.278/20                                  # S: Chang, Yue, Wong (Stanford), VLSI 2002: 278 ps over 20 mm, all-in
BANK_04A = (553/2)/384                         # A (round 6): mm2 per bank at 04A/06E
s12 = math.sqrt(BANK_04A/b12['area']); s1 = math.sqrt((BANK_04A/12)/b1['area'])
print(f"Wire-length scale to the V2 bank: 12 MB x{s12:.3f}, 1 MB-class near-port bank x{s1:.3f} (A: core delays kept at 22 nm values)")
tag   = b12['t_core'] + b12['cmp'] + b12['t_tree']*s12
bank  = b12['d_core'] + b12['d_tree']*s12
bankF = b1['d_core'] + b1['d_tree']*s1
print(f"V2 bank: tag lookup {tag:.2f} ns, data read {bank:.2f} ns, fast near-port bank {bankF:.2f} ns")
def hit(hop, detect=0.5, tagd=tag, route_mm=16, wire=WIRE, bk=bank, fill=0.3):
    return [detect + hop + tagd + route_mm*w + bk + hop + fill for w in wire]
CPU, GPU_PKT, GPU_CIR = 0.10, 0.0275+0.007*36.6+0.5, 0.0275+0.007*36.6     # FOveros 2.0 V2 hop model; B6c GPU->Kache 36.6 mm
cases = [
 ("round 2 budget (unsourced split)", None),
 ("sourced, no levers", dict()),
 ("H1 Alloyed Tags", dict(tagd=b12['cmp'])),
 ("H1 + H2 Near-Port Banks (2 x 2 mm)", dict(tagd=b12['cmp'], route_mm=4)),
 ("H1 + H2 + H3 Early Probe", dict(tagd=b12['cmp'], route_mm=4, detect=0.25)),
 ("H1-H4 fast near-port bank", dict(tagd=b12['cmp'], route_mm=4, detect=0.25, bk=bankF)),
 ("H1 + H6 Express Lines, any bank (16 mm at TL speed)", dict(tagd=b12['cmp'], wire=(TL, TL))),
]
print("\n| Levers | CPU | GPU packet | GPU circuit (H5) |")
for name, kw in cases:
    if kw is None:
        print(f"| {name} | 4.10 | 5.50 | — |"); continue
    c = hit(CPU, **kw); g = hit(GPU_PKT, **kw); h = hit(GPU_CIR, **kw)
    print(f"| {name} | {c[0]:.2f}–{c[1]:.2f} | {g[0]:.2f}–{g[1]:.2f} | {h[0]:.2f}–{h[1]:.2f} |")
print(f"\nSplit of the sourced no-lever CPU hit (delay-optimal wire): detect 0.50, hops {2*CPU:.2f}, tag {tag:.2f}, "
      f"route {16*WIRE[0]:.2f}, bank {bank:.2f}, fill 0.30")
print(f"GPU-CPU gap with the same levers = photonic flight {2*(GPU_CIR-CPU):.2f} ns (circuit) / {2*(GPU_PKT-CPU):.2f} ns (packet)")

print("\n== 488k context: precision and room under load (X9 16 GB, 8B, FP4 paged KV) ==")
Z, K, W = 42e12, 48e12, 4e9
for ctx, bits in ((488_000, 4), (244_000, 8)):
    kv = 2*32*8*128*bits/8*ctx
    f = min(1, (W+kv)*K/(kv*(K+Z)))
    print(f"  {ctx//1000}k at {'FP4' if bits==4 else 'FP8'}: KV {kv/1e9:.1f} GB; fastest split keeps {f*kv/1e9:.1f} GB in Kache "
          f"-> {1/((W+kv)/(Z+K)) if f<1 else 1/max(W/Z, kv/K):,.0f} tok/s")
pins = {"idle-kept set incl. glyph tier": 0.064, "HNPU 3B pin": 1.6, "LPNPU 1B slice": 0.7}
druid = {"Druid render targets, compressed (A)": 0.25, "Druid L2 parking": 0.016}
used = sum(pins.values())
kv = 2*32*8*128*0.5*488_000; fK = min(1, (W+kv)*K/(kv*(K+Z)))*kv/1e9
for load, extra in (("Druid load", sum(druid.values())), ("Elementalist game, 6 GB working set (A)", 6.0), ("Elementalist game, 10 GB (A)", 10.0)):
    room = 16 - used - extra
    inK = min(fK, room)
    t = max((W + kv - inK*1e9)/Z, inK*1e9/K)
    e = ((W + kv - inK*1e9)*8*1.21e-12 + inK*1e9*8*0.36e-12)*1e3
    print(f"  {load}: KV room {room:.1f} GB, KV in Kache {inK:.1f} GB -> {1/t:,.0f} tok/s, <= {e:.0f} mJ/token "
          f"({'no eviction' if room >= fK else f'{fK-room:.1f} GB demoted to ZAM'})")
