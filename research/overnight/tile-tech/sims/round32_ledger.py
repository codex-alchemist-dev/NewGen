# Round 32: full per-bit fabric ledger vs decided ~10 fJ/bit (proposed, research only). Values = assumptions from R29-R31 + typical literature ranges.
E_rx=0.5; loss=5.5; wpe=0.30
rows=[
 ("laser (QD comb 30%, 5.5 dB path; R29/R31)", E_rx*10**(loss/10)/wpe, None),
 ("ring trim F1 (1 uW/ring, 2 rings; R30)", 2e-6/112e9*1e15, 2e-6/32e9*1e15),
 ("ring modulator drive (C 10 fF, 0.5 V, CV^2/4, driver x2)", 2*10e-15*0.25/4*1e15, None),
 ("serialiser/deserialiser in 04A (wide-slow: light mux)", 1.0, 0.4),
 ("receiverless front end (PD -> latch, no TIA)", 0.4, None),
 ("forwarded clock + phase align (no full CDR)", 0.5, 0.3),
]
t112=t32=0
print(f"{'item':60s} {'112G':>6s} {'32G':>6s}")
for n,a,b in rows:
    b=a if b is None else b
    t112+=a; t32+=b
    print(f"{n:60s} {a:6.2f} {b:6.2f}")
print(f"{'TOTAL fJ/bit':60s} {t112:6.2f} {t32:6.2f}   (decided ~10)")
for r,bps in (("battery",0.1e15),("docked",1e15),("unleashed",8e15)):
    print(f"  {r:9s} {bps*t32*1e-15:6.2f} W at 32G lanes  vs {bps*10e-15:5.1f} W")
