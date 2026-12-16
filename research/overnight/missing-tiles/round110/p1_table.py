# P1 metadata overhead for a protected region (64 B lines), separate table (not ECC bits)
L=64
def tree(leaf_frac, arity=8):
    # geometric tree above the counter level
    t=0; x=leaf_frac
    while x*1 > 1e-6: x/=arity; t+=x
    return t
for name,mac_b,ctr_b in (("SGX-MEE-like: 56b MAC + 56b counter/line",56,56),("64b MAC + split counters (64b major + 64x7b minor per 4 KB)",64,(64+64*7)/64)):
    mac=mac_b/8/L; ctr=ctr_b/8/L; tr=tree(ctr)
    tot=mac+ctr+tr
    for reg in (16,256):
        print(f"{name:<60} {reg:>4} MB -> MAC {mac*reg:5.1f} + ctr {ctr*reg:5.1f} + tree {tr*reg:4.2f} = {tot*reg:5.1f} MB ({tot*100:4.1f} %)")
print("r33 figure: 2.6 MB per 16 MB = 16.3 %")
