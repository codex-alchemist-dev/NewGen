"""Round 45: combined cost of the suggested morning set (round 42 order): B1, A2, C7+MF4, TH2, A3+MF1, AUD1, ST4+ST5.
Sources: X9 areas from 08-ALL-26-CARDS (fit/cards.py), Atom areas from round15/atom_fit.py adds, MF4 store r44, A2 load r43.
Atom silicon 144.8 mm2 (r15). X9 logic silicon ~2,500 mm2 (A, for the per-tile agent overhead only)."""
# item: (host tiles, Atom mm2, X9 mm2, standby mW phone, active W @176 W laptop/X9)
items={
 "B1 tags in ECC bits":("all cores, Kache, MC",0.30,0.66,0.0,1.0),          # Atom 0.30 (A, fewer cores)
 "A2 sensor front end":("LP Island (06E)",0.75,0.75,0.05,0.0003),
 "C7 flop retention (04A/14A-E)":("compute, GPU, I/O tiles",0.5,2.7,0.0,0.0),  # Atom 0.5 (A); retention costs 0 W
 "MF4 store (256 KB MRAM)":("PSM",0.19,0.19,0.0,0.0),
 "TH2 thermal-path R":("HWTD firmware + V1 DTS",0.0,0.0,0.0,0.0),
 "A3+MF1 controller":("PSM",0.8,0.8,0.0,0.05),
 "A3 agents (0.35 % per tile, A)":("every tile",144.8*0.0035,2500*0.0035,0.0,0.0),
 "AUD1 capture path":("Klangkerne + V1 GNA (routing)",0.0,0.0,0.0,0.0),
 "ST4+ST5 inline crypto":("I/O + PSM",0.3,0.5,0.0,0.4),
}
L=["# Round 45: morning set, combined cost\n","| Item | Hosts | Atom mm2 | X9 mm2 | Phone standby mW | Active W |","|---|---|---|---|---|---|"]
ta=tx=ts=tw=0
for k,(h,a,x,s,w) in items.items():
    L.append(f"| {k} | {h} | {a:.2f} | {x:.2f} | {s:.2f} | {w:.2f} |"); ta+=a;tx+=x;ts+=s;tw+=w
L.append(f"| **Total** | | **{ta:.2f}** | **{tx:.2f}** | **{ts:.2f}** | **{tw:.2f}** |")
L.append(f"\nAtom: {ta:.1f} mm2 = {ta/144.8*100:.1f} % of V1 Atom silicon; round 15's all-adds figure was 9.8 mm2, so this set is {ta/9.8*100:.0f} % of it")
L.append(f"X9: {tx:.1f} mm2 vs B6c package 58.4 x 71.3 = {58.4*71.3:.0f} mm2 ({tx/(58.4*71.3)*100:.2f} %)")
L.append(f"Phone standby: +{ts:.2f} mW = {ts/10*100:.1f} % of PH1 10 mW (C7 lowers standby elsewhere; not credited here)")
L.append(f"Active: ~{tw:.2f} W at 176 W = {tw/176*100:.2f} % (B1 tag checks and ST4 crypto at full storage rate are most of it)")
out="\n".join(L); open('round45/morning_set.out','w').write(out+"\n"); print(out)
