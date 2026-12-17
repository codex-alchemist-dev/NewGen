"""Round 5: gains for the adversarial scenes (office clutter, forest with leaf cards, forest with T8 foliage volumes).
Same energy model as round4_gain.py. All runs use the SAH tree (T7)."""
import re, sys
V1 = 210e-3*(128/48000)/6144*1e12
pat = r'scene=(\d) folv=(\d) cfg=(\S+).*nodes/path ([\d.]+) leaves/path ([\d.]+) \| R4 L0 ([\d.]+) S5 ([\d.]+) bLLC ([\d.]+) \| Atom L0 ([\d.]+) store ([\d.]+) DRAM ([\d.]+)'
lab = {('3','0'): 'office clutter', ('4','0'): 'forest, leaf cards', ('4','1'): 'forest, T8 volumes'}
rows = {}
for ln in open(sys.argv[1] if len(sys.argv) > 1 else 'round5_scenes.out'):
    m = re.search(pat, ln)
    if not m: continue
    n, l, a, b, c, d, e, f = map(float, m.groups()[3:])
    pr = (a*.02+b*.05+c*.4)/100; pa = (d*.02+e*.05+f*4)/100
    rows[(m[1], m[2], m[3])] = (n, l, a, b, c, d, e, f, V1/(n*(640*pr+6)+l*320*pr), V1/(n*(640*pa+6)+l*320*pa))
for k, name in lab.items():
    print(f"\n{name}")
    print(f"{'cfg':4s} {'nodes':>6s} {'leaves':>6s} {'R4 L0/S5/bLLC':>18s} {'R4 gain':>8s} {'Atom L0/store/DRAM':>20s} {'Atom gain':>9s}")
    for c in ('U', 'R4', 'I', 'I2', 'K'):
        n, l, a, b, cc, d, e, f, gr, ga = rows[k + (c,)]
        print(f"{c:4s} {n:6.1f} {l:6.1f} {a:6.1f}/{b:4.1f}/{cc:5.2f} {gr:7.0f}x {d:6.1f}/{e:4.1f}/{f:5.2f}   {ga:8.0f}x")
