"""Round 53: G1 GNSS + tile-tech W2 Sky Link (NTN) on the phone typical day (18.5 Wh, V1 599HF).
G: NB-IoT NTN over GEO, measured (arXiv 2609.06280): Skylo E2E ~9 s median for <32 B; 10-packet traces 0.0101-0.0262 Wh
   (-> ~3.6-9.4 J per packet incl. access, my division); power model 1679 mW UL TX, 259.4 mW active, 59.8 mW PSM sleep;
   MSG3 retransmissions ~56 % of energy, NAS ~28 %, data ~5 %.
G: GSMA NB-NTN guidelines (Nov 2026): Power Class 3 (23 dBm); SIB19/SIB31 carry ephemeris, common TA, validity; UE uses
   its GNSS location; Rel-19 'Reduced GNSS dependence'.
A: GNSS hot fix 1 s at 15 mW (r9); cold fix 30 s at 30 mW."""
PACK=18.5*3600
L=["# Round 53: NTN on the phone day\n"]
for name,j in (("hot GNSS fix (A2-batched, valid)",1*0.015),("cold GNSS fix",30*0.030)):
    L.append(f"{name}: {j:.3f} J")
for n in (1,10):
    lo,hi=n*3.6,n*9.4
    L.append(f"{n} NTN text(s): {lo:.0f}-{hi:.0f} J = {lo/3600:.4f}-{hi/3600:.4f} Wh = {lo/PACK*100:.2f}-{hi/PACK*100:.2f} % of 18.5 Wh")
sess=20*3.6+600*0.2594, 20*9.4+600*0.2594
L.append(f"Short session (20 texts + 10 min attached at 259 mW): {sess[0]:.0f}-{sess[1]:.0f} J = {sess[0]/PACK*100:.2f}-{sess[1]/PACK*100:.2f} % of pack")
L.append(f"GNSS share of one text: hot {0.015/3.6*100:.1f} % or less; cold {0.9/9.4*100:.0f}-{0.9/3.6*100:.0f} %")
L.append(f"Waiting attached for 1 h with nothing sent: {0.2594*3600:.0f} J = {0.2594/18.5*100:.1f} % of pack per hour; PSM sleep 59.8 mW = {0.0598/18.5*100:.2f} %/h")
out="\n".join(L); open('round53/ntn_day.out','w').write(out+"\n"); print(out)
