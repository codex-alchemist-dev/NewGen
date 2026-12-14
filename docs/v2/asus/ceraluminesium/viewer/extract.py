import json,re
B='/mnt/project-files/ceraluminesium/'
def xyz(p):
    L=open(p).read().splitlines(); n=int(L[0])
    lat=[float(x) for x in re.search(r'Lattice="([^"]+)"',L[1]).group(1).split()]
    at=[[l.split()[0]]+[round(float(v),5) for v in l.split()[1:4]] for l in L[2:2+n]]
    return dict(cell=[lat[0:3],lat[3:6],lat[6:9]],atoms=at)
def pwin(p):
    L=open(p).read().splitlines(); i=[k for k,l in enumerate(L) if l.startswith('CELL_PARAMETERS')][0]
    cell=[[float(v) for v in L[i+j].split()] for j in (1,2,3)]
    k=[k for k,l in enumerate(L) if l.startswith('ATOMIC_POSITIONS')][0]
    at=[]
    for l in L[k+1:]:
        s=l.split()
        if len(s)<4 or not re.match(r'^[A-Z][a-z]?$',s[0]): break
        at.append([s[0]]+[round(float(v),5) for v in s[1:4]])
    return dict(cell=cell,atoms=at)
def mom(p):
    T=open(p).read(); blk=T.split('Magnetic moment per site:')[-1]
    return [round(float(m),4) for m in re.findall(r'atom:\s+\d+\s+charge:\s+[-\d.]+\s+magn:\s+([-\d.]+)',blk)][:120]
out={}
out['host_hex']=xyz(B+'structures/hex30_relaxed80.xyz')
out['host_prim']=xyz(B+'structures/host_relaxed80.xyz')
out['sc_undoped']=pwin(B+'inputs/sc_undoped.in')
for n in ['sc_Fe3_site','sc_TiFe_pair','sc_NiTi_pair']:
    d=pwin(B+'inputs/'+n+'.in'); d['mag']=mom(B+'outputs/'+n+'.out'); assert len(d['mag'])==len(d['atoms']); out[n]=d
for k,v in out.items(): print(k,len(v['atoms']),{s:sum(1 for a in v['atoms'] if a[0]==s) for s in set(a[0] for a in v['atoms'])}, sum(v.get('mag',[0])))
json.dump(out,open('/tmp/v/site/data.json','w'),separators=(',',':'))
