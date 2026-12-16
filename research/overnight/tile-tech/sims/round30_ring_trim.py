# Round 30: ring-resonator trim power vs remaining ~3.4 fJ/bit of the decided 10 fJ/bit (proposed, research only)
R=112e9; rings_per_lambda=2   # modulator ring + drop/demux ring
lam={"battery":0.1e15/R,"docked":1e15/R,"unleashed":8e15/R}
FSR_nm=10.0
cases={ # (static tuning efficiency mW per FSR, offset to correct nm) -- typical literature ranges (assumption)
 "heater, plain (25 mW/FSR, 1 nm fab+thermal)":(25,1.0),
 "heater, undercut (3 mW/FSR, 1 nm)":(3,1.0),
 "athermal clad + undercut heater (3 mW/FSR, 0.2 nm residual)":(3,0.2),
 "NV PCM/ferroelectric trim + athermal, EO hold (~1 uW leak)":(None,None),
}
budget_left=3.4e-15; drive=1.0e-15
print(f"Trim must fit in {budget_left*1e15-drive*1e15:.1f} fJ/bit after ~1 fJ ring drive -> per ring <= {(budget_left-drive)*R/rings_per_lambda*1e6:.0f} uW")
for n,(eff,off) in cases.items():
    p_ring = 1e-6 if eff is None else eff*1e-3*off/FSR_nm
    e = p_ring*rings_per_lambda/R
    print(f"\n{n}: {p_ring*1e6:7.1f} uW/ring = {e*1e15:6.2f} fJ/bit")
    for r,l in lam.items():
        print(f"   {r:9s} {l*rings_per_lambda:9.0f} rings  {p_ring*l*rings_per_lambda:8.3f} W")
