"""Round 42: dependency graph of the live proposals (after rounds 31-41), and which Francis questions unblock most.
Edges come from earlier rounds (cited). 'needs' = cannot deliver its claimed value without the parent."""
needs={
 "B1":["Q17"],                      # r33/r40 ECC organisation
 "P1":["Q17"],                      # own MAC table, sized next to B1 (r33)
 "R1-R7":["Q17"],                   # chipkill-class ZAM (r40)
 "MF4":["C7","TH2"],                # r13: records in C7 MRAM, includes TH2 path R
 "G1":["A2"],                       # r31: batched fixes via A2
 "A7":["A2"],                       # r41: shared kHz IMU feed (also tile-tech R5-3)
 "PH3+TH3":["A2"],                  # r12: skin inputs ride A2
 "TH4":["A2"],                      # r12: GNA ambient masking fed by A2 mic/ALS batching (A)
 "XB4":["CAM1"],                    # r39: Hexa video needs CAM1 or a TB6-class link
 "PH1-Z":["Q15"], "ST3":["Q9"], "CAM5":["Q7"], "XB2":["Q11"], "ST1b":["Q10"],
 "A5":["Q2"], "A1":["Q3"], "C3":["Q3"], "P4":["Q4"], "PW3+PW4":["Q14"],
 "C1(+H4)":["Q1"], "A4+PW2":["Q18"],
}
from collections import defaultdict
kids=defaultdict(list)
for k,v in needs.items():
    for p in v: kids[p].append(k)
def desc(n,seen=None):
    seen=set() if seen is None else seen
    for c in kids.get(n,[]):
        if c not in seen: seen.add(c); desc(c,seen)
    return seen
L=["# Round 42 dependency graph\n","## Parents ranked by how many live items they unblock (direct + indirect)"]
for n in sorted(kids,key=lambda n:(-len(desc(n)),n)):
    L.append(f"{n:6s} -> {len(desc(n))}: {', '.join(sorted(desc(n)))}")
free=["TH2","A3+MF1","AUD1","ST4+ST5(+B3)","XB6","PW5+PH5","DBG1","A2","A9","AUD2(+XB5)","D1","P2","PH2","H1","H2","C7","CAM1","R1","D4"]
L.append("\n## Free to start (no open question, no parent proposal): "+", ".join(free))
out="\n".join(L); open('round42/dependency_graph.out','w').write(out+"\n"); print(out)
