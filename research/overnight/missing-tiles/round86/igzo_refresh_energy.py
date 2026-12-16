# Round 86: first-principles IGZO 2T0C refresh energy per bit (in-array row refresh).
# Labels: G = grounded source, A = assumption, S = speculative.
# Refresh of a 2T0C row = read (RBL precharge + partial discharge) + local sense
# + write-back on WBL with a boosted write wordline (WWL), amortised over the row.
# Anchor (G, Ha 2018 Stanford DRAM-energy thesis): bitline charge dominates row/refresh
# energy; tool defaults BLSA 40 fF, cell 10 fF.
import itertools
GB_BITS = 2**30*8
cases = {
  #           C_RBL fF, Vdd, dV_read, C_WBL fF, V_W, alpha_write, E_SA fJ, C_WWL fF/row, V_WWL, pump eff, bits/row
  "low":     (20, 0.7, 0.3, 20, 1.0, 0.5,  3, 150, 2.0, 0.5, 1024),
  "central": (35, 0.8, 0.5, 35, 1.2, 0.5,  6, 250, 2.5, 0.4, 1024),
  "high":    (50, 1.0, 1.0, 50, 1.5, 1.0, 10, 400, 3.0, 0.3,  512),
}
res = {}
for k,(crbl,vdd,dv,cwbl,vw,a,esa,cwwl,vwwl,eff,bits) in cases.items():
    e_read = crbl*vdd*dv              # fJ
    e_write = a*cwbl*vw**2            # fJ (toggle fraction a; 1.0 = full restore every bit)
    e_wl = cwwl*vwwl**2/eff/bits      # fJ per bit, pump loss included
    e_rwl = cwwl*vdd**2/bits
    tot = e_read+e_write+esa+e_wl+e_rwl
    res[k]=tot/1000
    print(f"{k:8s} read {e_read:5.1f} write {e_write:5.1f} SA {esa:4.1f} WWL {e_wl:4.2f} RWL {e_rwl:4.2f} fJ -> {tot/1000:.3f} pJ/bit")
print()
def mw(gb,pj,t=0.2): return gb*GB_BITS*pj*1e-12/t*1e3
for k,pj in res.items():
    p12=mw(12,pj); p4=mw(4,pj); p1=mw(1,pj)
    print(f"{k:8s} 12 GB {p12:6.1f} mW (U9 {p12/25:.2f} %, i500 {p12/18:.2f} %) | 4 GB {p4:5.1f} mW | 1 GB live in Supersaver {p1:5.2f} mW = {p1/5:.2f} %")
print("\nGlobal-path variant (S): refresh routed through the line ECC engine adds ~0.1-0.2 pJ/bit of wire+decoder,")
print("which is the tile-tech R18-3 0.1-0.3 range. Only needed for scrub passes, not every tREF.")
