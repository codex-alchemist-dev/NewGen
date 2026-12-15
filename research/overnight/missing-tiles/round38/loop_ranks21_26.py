"""Round 38 numbers (A = assumption)."""
L=["# Round 38 numbers\n"]
sr_a=0.161*8/10   # X9 2 TB self-refresh with PH1-Z(a), W (r21)
for pct in (5,10):
    wh=70*pct/100
    L.append(f"ST3 X9: with PH1-Z(a) ({sr_a*1e3:.0f} mW), {pct}% of 70 Wh = {wh:.1f} Wh holds suspend for {wh/sr_a:.0f} h before hibernate is needed; hibernate itself ~0.9 Wh / 83 s (r18).")
L.append(f"ST3 X9 without PH1-Z(a) (1.29 W): 5% holds only {3.5/1.29:.1f} h.")
open('round38/loop_ranks21_26.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
