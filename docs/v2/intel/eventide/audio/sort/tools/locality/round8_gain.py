"""Round 8 (Dec 18 2026): compressed treelet nodes, cheaper box logic, lanes 40/48. Same energy model as rounds 3-7,
with node bytes and per-node logic as parameters: E = nodes*(8*NODEB*pb + logic) + leaves*320*pb.
logic: 6 pJ full-precision 8-wide box test (rounds 2-7); 2.5 pJ for a reduced-precision (QB-bit) test unit.
Input: round8_nodes.out (env NODEB/QB/NL runs of trace3)."""
import re, sys
V1 = 210e-3*(128/48000)/6144*1e12
LOG = {'base': 6, 'cw80q8': 6, 'tr48q6': 2.5, 'tr40q4': 2.5, 'nl40': 6, 'nl48': 6}
names = {(0, '0'): 'rooms', (1, '0'): 'museum', (2, '0'): 'urban', (3, '0'): 'office', (4, '1'): 'forest T8', (4, '0'): 'forest cards'}
rows = []
for ln in open(sys.argv[1] if len(sys.argv) > 1 else 'round8_nodes.out'):
    t = re.match(r'tag=(\S+) scene=(\d) folv=(\d) NODEB=(\d+)', ln)
    m = re.search(r'nodes/path ([\d.]+) leaves/path ([\d.]+) \| R4 L0 ([\d.]+) S5 ([\d.]+) bLLC ([\d.]+) \| Atom L0 ([\d.]+) store ([\d.]+) DRAM ([\d.]+)', ln)
    tag, sc, fv, nb = t[1], int(t[2]), t[3], int(t[4]); n, l, a, b, c, d, e, f = map(float, m.groups())
    pr = (a*.02+b*.05+c*.4)/100; pa = (d*.02+e*.05+f*4)/100
    lg = LOG[tag]
    er = n*(8*nb*pr+lg)+l*320*pr; ea = n*(8*nb*pa+lg)+l*320*pa
    rows.append((names[(sc, fv)], tag, n, l, a, b, c, d, e, f, V1/er, V1/ea, er, ea))
order = ['base', 'cw80q8', 'tr48q6', 'tr40q4', 'nl40', 'nl48']
print(f"V1 {V1/1000:.1f} nJ/path. Config I + T7 SAH + LOD skin, 198k paths x 3 bounces, blocks 2-4.")
print(f"{'scene':13s} {'cfg':7s} {'nodes':>6s} {'leaves':>6s} {'R4 L0/S5/bLLC':>16s} {'Atom L0/st/DRAM':>17s} {'R4 pJ':>6s} {'R4 gain':>8s} {'Atom pJ':>7s} {'Atom gain':>9s}")
for nm in names.values():
    for tg in order:
        for r in rows:
            if r[0] == nm and r[1] == tg:
                print(f"{nm:13s} {tg:7s} {r[2]:6.1f} {r[3]:6.1f} {r[4]:5.1f}/{r[5]:4.1f}/{r[6]:4.2f} {r[7]:5.1f}/{r[8]:4.1f}/{r[9]:5.2f} {r[12]:6.0f} {r[10]:7.0f}x {r[13]:7.0f} {r[11]:8.0f}x")
