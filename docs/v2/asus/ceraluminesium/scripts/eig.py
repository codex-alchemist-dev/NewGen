import re
def block_nums(text):
    k = text.find('bands (ev):')
    seg = text[k+len('bands (ev):'):]
    end = re.search(r'occupation numbers|the Fermi energy|highest occupied|\n\s*\n\s*\n|k =|\bSPIN\b', seg)
    seg = seg[:end.start()] if end else seg
    return [float(x) for x in re.findall(r'-?\d+\.\d+', seg)]
def parse_spin(path):
    t = open(path, errors='replace').read()
    i = t.rfind('End of self-consistent calculation'); s = t[i:]
    if 'SPIN DOWN' in s:
        up, dn = s.split('SPIN DOWN', 1)
        return {'up': block_nums(up), 'dn': block_nums(dn)}, None
    return {'all': block_nums(s)}, None
if __name__=='__main__':
    import sys
    d,_ = parse_spin(sys.argv[1])
    print({k:len(v) for k,v in d.items()})
