# Round 31: laser-to-detector loss budget for the decided 10 fJ/bit fabric (proposed, research only)
# Per-element losses in dB = typical silicon-photonics literature ranges (ASSUMPTION; best / typical / poor)
items=[
 ("comb -> bus transition (hybrid QD on Si/SiN)",      0.5,1.0,2.0),
 ("comb sharing tree excess (1:8, 3 stages x)",        0.3,0.6,1.2),
 ("on-tile waveguide (~2 cm, SiN 0.1-0.5 dB/cm)",     0.2,0.4,1.0),
 ("bus pass-by: N off-resonant rings x 0.02-0.08 dB", 0.3,1.3,3.0),   # 16-38 rings
 ("modulator on-resonance IL + OMA penalty",           1.0,1.5,2.5),
 ("tile -> FOveros 2.0 coupler (out)",                 0.3,0.8,1.5),
 ("package waveguide (up to ~6 cm B6c, 0.05-0.3 dB/cm)",0.3,1.0,1.8),
 ("FOveros 2.0 -> tile coupler (in)",                  0.3,0.8,1.5),
 ("receiver drop ring + pass-by",                      0.4,0.8,1.5),
 ("crosstalk / margin penalty",                        0.5,1.0,1.5),
]
tot=[0,0,0]
for n,*v in items:
    for i in range(3): tot[i]+=v[i]
    print(f"{n:55s} {v[0]:4.1f} {v[1]:4.1f} {v[2]:4.1f}")
print(f"{'TOTAL dB':55s} {tot[0]:4.1f} {tot[1]:4.1f} {tot[2]:4.1f}")
E=0.5e-15
for label,t in zip(("best","typical","poor"),tot):
    for w in (0.30,0.20):
        e=E*10**(t/10)/w
        print(f"  {label:8s} WPE {int(w*100)}%: laser {e*1e15:6.1f} fJ/bit -> Unleashed {e*8e15:6.0f} W (budget 80 W total)")
# what must change to hit 6 dB from typical
print("\nTypical -> 6 dB needs", round(tot[1]-6,1),"dB removed")
cuts=[("short buses: <=8 rings/bus (pass-by 1.3->0.3)",1.0),
      ("direct tile-to-tile: one evanescent FOveros coupler pair 0.3+0.3",1.0),
      ("comb on the sending tile (no transition to package laser)",0.5),
      ("low-loss SiN package waveguide 0.05 dB/cm",0.7),
      ("receiverless margin trim (penalty 1.0->0.5)",0.5)]
r=tot[1]
for n,c in cuts:
    r-=c; print(f"  {n:65s} -{c:.1f} -> {r:.1f} dB")
