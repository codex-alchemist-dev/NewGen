"""Round 7: dynamic geometry. Gains (same energy model as rounds 3-5) for crowds and doors under refit / rebuild /
motion-quantum refit, and after 10 s / 60 s of refit-only motion (stale tree quality). Input: round7_dynamic.out."""
import re, sys
V1 = 210e-3*(128/48000)/6144*1e12
names = {0: 'rooms', 1: 'museum', 2: 'urban'}; pols = {0: 'refit', 1: 'rebuild', 2: 'refit, 1 cm quantum'}
print(f"{'scene':7s} {'movers':14s} {'policy':20s} {'age':>4s} {'dyn steps':>9s} {'nodes':>6s} {'L0/S5/bLLC':>16s} {'upd/blk':>7s} {'R4 gain':>8s} {'Atom gain':>9s}")
for ln in open(sys.argv[1] if len(sys.argv) > 1 else 'round7_dynamic.out'):
    h = re.match(r'scene=(\d) dyn=(\d) n=(\d+) pol=(\d) age=(\d+)', ln)
    m = re.search(r'nodes/path ([\d.]+) leaves/path ([\d.]+) \| R4 L0 ([\d.]+) S5 ([\d.]+) bLLC ([\d.]+) \| Atom L0 ([\d.]+) store ([\d.]+) DRAM ([\d.]+)', ln)
    sc, dy, n, pol, age = map(int, h.groups()); nn, l, a, b, c, d, e, f = map(float, m.groups())
    ds = re.search(r'dyn steps/path ([\d.]+)', ln); up = re.search(r'updates/block ([\d.]+)', ln)
    pr = (a*.02+b*.05+c*.4)/100; pa = (d*.02+e*.05+f*4)/100
    gr = V1/(nn*(640*pr+6)+l*320*pr); ga = V1/(nn*(640*pa+6)+l*320*pa)
    mv = 'none' if dy == 0 else (f'{n} people' if dy == 1 else f'{n} doors')
    print(f"{names[sc]:7s} {mv:14s} {('-' if dy == 0 else pols[pol]):20s} {age:4d} {(float(ds[1]) if ds else 0):9.2f} {nn:6.1f} {a:5.1f}/{b:4.1f}/{c:4.2f} {(float(up[1]) if up else 0):7.2f} {gr:7.0f}x {ga:8.0f}x")
