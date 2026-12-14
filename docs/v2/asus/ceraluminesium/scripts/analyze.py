import re, sys, numpy as np
RY2EV = 13.605693
def eig_blocks(path):
    txt = open(path).read()
    # last occurrence of band energies block
    idx = txt.rfind('End of self-consistent calculation')
    t = txt[idx:]
    spins = {}
    parts = re.split(r'SPIN (UP|DOWN)', t)
    if len(parts) == 1:
        spins['ALL'] = t
    else:
        for i in range(1, len(parts), 2):
            spins[parts[i]] = parts[i+1]
    out = {}
    for k, blk in spins.items():
        m = re.search(r'k =.*?bands \(ev\):\s*\n(.*?)(?=\n\s*\n\s*(occupation|the Fermi|k =|highest|SPIN|\s*$))', blk, re.S)
        if not m: continue
        vals = [float(x) for x in re.findall(r'-?\d+\.\d+', m.group(1))]
        out[k] = np.array(vals)
    fermi = re.findall(r'the Fermi energy is\s+(-?\d+\.\d+)', txt)
    mag = re.findall(r'total magnetization\s+=\s+(-?\d+\.\d+)', txt)
    return out, (float(fermi[-1]) if fermi else None), (float(mag[-1]) if mag else None)
if __name__ == '__main__':
    for p in sys.argv[1:]:
        eig, ef, mag = eig_blocks(p)
        print(p, 'Ef=', ef, 'mag=', mag)
        for k, v in eig.items():
            print('  ', k, 'n=', len(v), 'first 3:', v[:3])
