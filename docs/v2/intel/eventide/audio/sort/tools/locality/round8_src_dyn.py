"""Round 8 (Dec 18 2026): source-count worst case and crowds-only gain, baseline nodes vs compressed treelets.
Same pricing as round5_sources.py / round7_dynamic.py with node bytes and node logic as parameters:
base = 80 B node + 6 pJ; tr48q6 = 48 B node (6-bit child planes) + 2.5 pJ reduced-precision box test.
Source leaves stay 64 B + 6 pJ (4 float sphere tests) in both. Input: round8_src_dyn.out."""
import re, sys
V1 = 210e-3*(128/48000)/6144*1e12
NB = {'base': (80, 6.0), 'tr48q6': (48, 2.5)}
names = {(0, '0'): 'rooms', (1, '0'): 'museum', (2, '0'): 'urban', (3, '0'): 'office', (4, '1'): 'forest T8'}
pat = (r'tag=(\S+) scene=(\d) folv=(\d) NSRC=(-?\d+) srcnodes/path ([\d.]+) srcleaves/path ([\d.]+) srchits/path ([\d.]+) \| '
       r'scene R4 ([\d.]+)/([\d.]+)/([\d.]+) Atom ([\d.]+)/([\d.]+)/([\d.]+) \| src R4 ([\d.]+)/([\d.]+)/([\d.]+) Atom ([\d.]+)/([\d.]+)/([\d.]+) .*nodes/path ([\d.]+) leaves/path ([\d.]+)')
def pb(a, b, c, far): return (a*.02 + b*.05 + c*far)/100
src, dyn = {}, {}
for ln in open(sys.argv[1] if len(sys.argv) > 1 else 'round8_src_dyn.out'):
    m = re.search(pat, ln)
    if m:
        tg = m[1]; sc, fv, n = int(m[2]), m[3], int(m[4]); g = [float(x) for x in m.groups()[4:]]
        sn, sl, sh = g[0:3]; sr, sa, rr, ra = pb(*g[3:6], .4), pb(*g[6:9], 4), pb(*g[9:12], .4), pb(*g[12:15], 4); nn, nl = g[15], g[16]
        B, L = NB[tg]
        escR = nn*(8*B*sr+L) + nl*320*sr; escA = nn*(8*B*sa+L) + nl*320*sa
        esR = sn*(8*B*rr+L) + sl*(512*rr+6); esA = sn*(8*B*ra+L) + sl*(512*ra+6)
        src[(tg, names[(sc, fv)], n)] = (escR, esR, escA, esA); continue
    t = re.match(r'tag=(\S+) scene=(\d) folv=(\d) ', ln)
    m = re.search(r'nodes/path ([\d.]+) leaves/path ([\d.]+) \| R4 L0 ([\d.]+) S5 ([\d.]+) bLLC ([\d.]+) \| Atom L0 ([\d.]+) store ([\d.]+) DRAM ([\d.]+)', ln)
    d = re.search(r'paths touching a mover ([\d.]+)', ln)
    if t and m and 'DYN=' in ln:
        tg = t[1]; B, L = NB[tg]; nn, l, a, b, c, e, f, h = map(float, m.groups())
        pr, pa = pb(a, b, c, .4), pb(e, f, h, 4)
        dyn[(tg, names[(int(t[2]), t[3])])] = (V1/(nn*(8*B*pr+L)+l*320*pr), V1/(nn*(8*B*pa+L)+l*320*pa), nn)
print(f"V1 {V1/1000:.1f} nJ/path. Config I + T7 SAH + LOD skin, listener-out paths, source spheres r = 0.5 m.\n")
print(f"{'scene':10s} {'sources':>7s} | {'base R4':>8s} {'base Atom':>9s} | {'treelet R4':>10s} {'treelet Atom':>12s} | src share R4 (base / treelet)")
for nm in names.values():
    for n in (-1, 256, 1024):
        o = []
        for tg in ('base', 'tr48q6'):
            a, b, c, d = src[(tg, nm, n)]; o.append((V1/(a+b), V1/(c+d), 100*b/a))
        print(f"{nm:10s} {('none' if n < 0 else n):>7} | {o[0][0]:7.0f}x {o[0][1]:8.0f}x | {o[1][0]:9.0f}x {o[1][1]:11.0f}x | +{o[0][2]:.0f}% / +{o[1][2]:.0f}%")
print("\nCrowds only (1,024 walking people, refit every block, no doors, no portals), forward paths:")
print(f"{'scene':10s} | {'base R4':>8s} {'base Atom':>9s} | {'treelet R4':>10s} {'treelet Atom':>12s}")
for nm in ('rooms', 'museum', 'urban'):
    a, b = dyn[('base', nm)], dyn[('tr48q6', nm)]
    print(f"{nm:10s} | {a[0]:7.0f}x {a[1]:8.0f}x | {b[0]:9.0f}x {b[1]:11.0f}x")
