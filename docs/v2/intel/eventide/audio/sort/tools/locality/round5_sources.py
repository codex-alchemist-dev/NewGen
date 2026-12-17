"""Round 5: measured cost of listener-out source tests (trace3 NSRC runs, round5_sources.out).
Scene fetches and source fetches are priced with their own hit mixes. Scene: 80 B node + 6 pJ per node visit,
40 B leaf per leaf visit (as rounds 3-4). Sources: 80 B node + 6 pJ per node visit, 64 B leaf (4 float spheres)
+ 6 pJ (4 sphere tests) per leaf visit. Per-bit: L0 0.02 / S5 or Atom store 0.05 / bLLC 0.4 / DRAM 4 pJ."""
import re, sys
V1 = 210e-3*(128/48000)/6144*1e12
pat = (r'scene=(\d) NSRC=(-?\d+) srcnodes/path ([\d.]+) srcleaves/path ([\d.]+) srchits/path ([\d.]+) \| '
       r'scene R4 ([\d.]+)/([\d.]+)/([\d.]+) Atom ([\d.]+)/([\d.]+)/([\d.]+) \| src R4 ([\d.]+)/([\d.]+)/([\d.]+) Atom ([\d.]+)/([\d.]+)/([\d.]+) .*nodes/path ([\d.]+) leaves/path ([\d.]+)')
def pb(a, b, c, far): return (a*.02 + b*.05 + c*far)/100
rows = {}
for ln in open(sys.argv[1] if len(sys.argv) > 1 else 'round5_sources.out'):
    m = re.search(pat, ln)
    if not m: continue
    g = [float(x) for x in m.groups()]; sc, n = int(g[0]), int(g[1]); sn, sl, sh = g[2:5]
    sr, sa, rr, ra = pb(*g[5:8], .4), pb(*g[8:11], 4), pb(*g[11:14], .4), pb(*g[14:17], 4); nn, nl = g[17], g[18]
    escR = nn*(640*sr+6) + nl*320*sr; escA = nn*(640*sa+6) + nl*320*sa
    esR = sn*(640*rr+6) + sl*(512*rr+6); esA = sn*(640*ra+6) + sl*(512*ra+6)
    rows[(sc, n)] = (sn, sl, sh, escR, esR, escA, esA)
names = {0: 'rooms', 1: 'museum', 2: 'urban'}
print(f"V1 {V1/1000:.1f} nJ/path. Config I + T7 (SAH), listener-out paths, source spheres r = 0.5 m.\n")
print(f"{'scene':7s} {'sources':>7s} {'src nodes':>9s} {'src leaves':>10s} {'hits/path':>9s} {'scene pJ':>8s} {'src pJ':>7s} {'+%':>5s} {'R4 gain':>8s} {'Atom +%':>7s} {'Atom gain':>9s}")
for sc in (0, 1, 2):
    for n in (-1, 64, 256, 1024, 4096):
        sn, sl, sh, a, b, c, d = rows[(sc, n)]
        print(f"{names[sc]:7s} {('none' if n < 0 else n):>7} {sn:9.2f} {sl:10.2f} {sh:9.3f} {a:8.0f} {b:7.0f} {100*b/a:5.0f} {V1/(a+b):7.0f}x {100*d/c:7.0f} {V1/(c+d):8.0f}x")
