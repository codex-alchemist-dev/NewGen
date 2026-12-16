"""Round 40: chipkill-class ZAM ECC + B1 tags, using the AmpereOne SymbolECC-64-14+2 organisation (arXiv 2511.17773, verified r6):
per 64 data bits: 14 check bits + 2 tag bits = 16 extra bits (25 % redundancy). Round 33 assumed 64 spare bits per 64 B line (12.5 %)."""
L=["# Round 40 ECC budget\n"]
line_data=512
for name,extra_per_word in (("12.5 % (DDR5-like, r33 assumption)",8),("25 % (SymbolECC-64-14+2 organisation)",16)):
    spare=extra_per_word*line_data//64
    L.append(f"{name}: {spare} spare bits per 64 B line")
L.append("SymbolECC-64-14+2 per line: 8 x 14 = 112 check bits (chipkill-class symbol code) + 8 x 2 = 16 tag bits = 128 -> fits exactly; P1 MAC (28) stays in its own table (r33).")
for raw in (2048,):
    usable=raw*1.125/1.25
    L.append(f"Capacity cost at fixed raw dies: usable falls by 1 - 1.125/1.25 = 10 % ({raw} GB -> {usable:.0f} GB), or keep 2 TB usable with ~11 % more raw bits per stack.")
open('round40/ecc_budget.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
