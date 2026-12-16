"""Round 52: D1's render-side saving in Wh/day, kept separate from round 24's panel savings.
Slow-content share per activity is derived from round 24 itself: D1 panel fraction / 0.22 (Samsung 'up to 22 %' at the
lower refresh, the same basis round 24 used), so both rounds assume the same minutes. Render power during active UI is (A):
phone 0.15 W (D390 + 2DKR; V1 2DKR '<1 W full composition'), laptop 0.40 W. Frame cut when refresh halves: 50 % (A).
E3 (tile-tech) is applied on top only in the 'with E3' column and is tile-tech's saving, not D1's."""
D1={'light':0.05,'office':0.05,'llm':0.06,'nav':0.04,'calls':0.03,'video':0.01,'build':0.04}   # round24 D1 table
DAYS={'Phone typical':(dict(light=3.5,llm=0.6,nav=0.5),0.15,12.7,18.5),
      'Phone heavy':(dict(light=3.5,llm=1.0,nav=1.25),0.15,27.7,18.5),
      '594H work day':(dict(office=5.0,calls=1.5,video=1.5,llm=1.0),0.40,62.7,70)}
R24={'Phone typical':0.31,'Phone heavy':0.41,'594H work day':1.12}
CUT=0.5
L=["# Round 52: D1 render-side saving (Wh/day)\n","| Day | slow-content h | D1 render saving (frame cut only) | + tile-tech E3 (36-64 %, upper bound) | round 24 D1 panel saving | D1 total (panel + render) | % of pack |","|---|---|---|---|---|---|---|"]
for name,(h,pw,day,batt) in DAYS.items():
    slow=sum(hr*D1[a]/0.22 for a,hr in h.items())
    d1=slow*pw*CUT
    lo=slow*pw*(1-(1-CUT)*(1-0.36)); hi=slow*pw*(1-(1-CUT)*(1-0.64))
    tot=R24[name]+d1
    L.append(f"| {name} | {slow:.2f} | {d1:.3f} Wh | {lo:.3f}-{hi:.3f} Wh | {R24[name]:.2f} Wh | {tot:.2f} Wh | {tot/batt*100:.1f} % |")
L.append("\nRender side adds ~24-30 % to D1's round 24 panel saving; in absolute terms it is small (0.08-0.34 Wh/day) because slow content is light SoC work.")
out="\n".join(L); open('round52/d1_render.out','w').write(out+"\n"); print(out)
