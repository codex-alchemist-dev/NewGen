"""Round 4: turn trace3 hit rates (round4.out) into energy per path and gain x V1, per scene.
Same model as round 3: 80 B BVH8 node + 6 pJ logic per node visit, 40 B compressed leaf block per leaf visit,
L0 0.02 / S5 (or Atom 1 MB store) 0.05 / bLLC 0.4 / DRAM 4 pJ/bit. V1 = 210 mW TE for 6,144 paths per 2.67 ms block."""
import re, sys
V1 = 210e-3 * (128/48000) / 6144 * 1e12  # pJ per path, ~91,000
rows = {}
for ln in open(sys.argv[1] if len(sys.argv) > 1 else 'round4.out'):
    m = re.search(r'scene=(\d) cfg=(\S+).*nodes/path ([\d.]+) leaves/path ([\d.]+) \| R4 L0 ([\d.]+) S5 ([\d.]+) bLLC ([\d.]+) \| Atom L0 ([\d.]+) store ([\d.]+) DRAM ([\d.]+)', ln)
    if not m: continue
    s, c = int(m[1]), m[2]; n, l, a, b, cc, d, e, f = map(float, m.groups()[2:])
    pb_r = (a*0.02 + b*0.05 + cc*0.4) / 100; pb_a = (d*0.02 + e*0.05 + f*4) / 100
    er = n*(640*pb_r + 6) + l*320*pb_r; ea = n*(640*pb_a + 6) + l*320*pb_a
    gr, ga = V1/er, V1/ea
    rows[(s, c)] = (n, l, a, b, cc, gr, ga, n*gr*6144/(128/48000)/1e9, n*ga*6144/(128/48000)/1e9)
names = {0: '192 rooms', 1: 'vaulted museum', 2: 'urban streets'}
print(f"V1 energy per path: {V1/1000:.1f} nJ")
for s in (0, 1, 2):
    print(f"\nScene {s}: {names[s]}")
    print(f"{'cfg':7s} {'nodes':>6s} {'leaves':>6s} {'L0%':>5s} {'S5%':>5s} {'bLLC%':>6s} {'R4 gain':>8s} {'Atom gain':>9s} {'G st/s R4':>9s} {'lanes':>5s} {'G st/s At':>9s} {'lanes':>5s}")
    for c in ('U', 'R4', 'Inolod', 'I', 'I2', 'K', 'K2'):
        n, l, a, b, cc, gr, ga, sr, sa = rows[(s, c)]
        print(f"{c:7s} {n:6.1f} {l:6.1f} {a:5.1f} {b:5.1f} {cc:6.2f} {gr:7.0f}x {ga:8.0f}x {sr:9.1f} {sr/0.26:5.0f} {sa:9.1f} {sa/0.26:5.0f}")
