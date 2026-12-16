"""Round 60: the 'Start here' set as one package (B1, A2, C7+MF4, TH2, A3+MF1, AUD1, ST4+ST5) - wake and load interactions.
(A) everywhere unless noted. Phone standby budget PH1 ~10 mW (r7); tile-tech R4-4 keeps only the HWTD root director awake in Supersaver."""
L=["# Round 60 numbers\n"]
E_DIR_WAKE=5e-6   # J per director-core wake incl. return to sleep (A)
# A3 margin agents read every ~1 ms (round 1 card) -> if done in standby by the root director:
L.append(f"A3 agents polled every 1 ms in standby: 1,000 director wakes/s x {E_DIR_WAKE*1e6:.0f} uJ = {1000*E_DIR_WAKE*1e3:.1f} mW = {1000*E_DIR_WAKE*1e3/10*100:.0f} % of PH1 10 mW -> CONFLICT unless agents of power-gated tiles are off")
L.append("Rule: agents read only while their tile is powered; the LP Island's own agents batch into A2's 1 s FIFO wake -> +0 wakes")
# MF1 in-field scan: phone 4 core-s/day (r13)
for w in (0.5,):
    j=4*w
    L.append(f"MF1 on the phone: 4 core-s/day x {w} W = {j:.0f} J/day = {j/3600*1000:.2f} mWh; cheap, but each scan wakes a compute core for up to 200 ms (IFS) -> run on charger or during active use only, never in Supersaver")
# TH2 undocked ping: 20 W step on one idle tile (r31)
L.append("TH2 undocked ping (20 W step on an idle tile, r31): forbidden in standby; run it on the next naturally occurring load step instead (any app launch gives one)")
# C7 save energy per power-cut
for cuts in (10,50):
    L.append(f"C7 flop save at {cuts} power-cuts/s in light use (A) x 4-8 uJ = {cuts*4e-3:.2f}-{cuts*8e-3:.2f} mW (cuts it enables save far more leakage)")
# MF4 + A3 health log signing on the PSM
L.append("PSM signing: MF4 signs once at export; A3's health log signed once a day (ML-DSA-87 sign ~ms, A) -> <1 J/day, no standby wakes")
L.append("B1: tags checked at the MC only on memory accesses; standby traffic is refresh only -> 0 extra wakes. ST4+ST5: only on storage I/O.")
L.append("AUD1 + AEC: only during capture/calls; its reference tap comes from Klangkerne, which is already running then.")
L.append("\nStandby total with the rules: A2 0.05 mW + C7 save energy only when cuts happen + 0 from the rest")
out="\n".join(L); open('round60/package_loop.out','w').write(out+"\n"); print(out)
