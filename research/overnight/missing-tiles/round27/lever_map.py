"""Round 27: one energy-lever map per product, combining rounds 19-26. Wh/day.
'SoC+memory' = all non-display proposals of rounds 19-21 (H2, PH1-Z, CAM1, XB6, C1/C5/H1...).
'Display' = round 24 D1-D4 + C10 (scaled with panel W per round 25). 'Radio' = round 26 R1-R3 (not panel-scaled).
Lever groups act on separate terms, so they are summed (first order; small overlaps noted in the doc)."""
P={ # name: batt, day Wh @ base panel, mem, display(base), radio, panel base W, sweep, display Wh @ base
 'Phone typical':(18.5,12.7,1.09,0.85+0.228,0.47,1.3,[1.0,1.8],6.85),
 'Phone heavy':(18.5,27.7,1.69,1.17+0.228,0.54,1.3,[1.0,1.8],11.57),
 '594H work day':(70,62.7,6.55,2.87+1.35,0.75,3.0,[2.0,4.5],27.75),
 '594H heavy day':(70,87.6,7.65,3.53+1.65,0.88,3.0,[2.0,4.5],33.75),
 'X9 battery day':(70,93.2,19.0,3.04+1.40,0.57,4.0,[3.0,6.0],28.5)}
L=["# Round 27 lever map\n","| Day | V1 Wh | SoC+memory | Display | Radio | All | With all | Pack % (V1 -> all) | Pack % all, low / high panel |","|---|---|---|---|---|---|---|---|---|"]
for n,(b,day,m,d,r,w0,sw,disp) in P.items():
    t=m+d+r; new=day-t
    sens=[]
    for w in sw:
        k=w/w0; dayk=day-disp+disp*k; newk=dayk-(m+d*k+r); sens.append(f"{newk/b*100:.0f}%")
    L.append(f"| {n} | {day:.1f} | {m:.2f} ({m/t*100:.0f}%) | {d:.2f} ({d/t*100:.0f}%) | {r:.2f} ({r/t*100:.0f}%) | {t:.2f} | {new:.1f} | {day/b*100:.0f}% -> {new/b*100:.0f}% | {' / '.join(sens)} |")
L.append("\nX7 docked workstation (round 22): 6.54 kWh/day; C1+C5 -1.81 kWh (-27.7%), all -35.8%. Display and radio are <1% at the wall and not mapped.")
open('lever_map.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
