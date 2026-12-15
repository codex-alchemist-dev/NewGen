"""Round 25: sensitivity of the day budgets (rounds 19-21) and round 24 display savings to the assumed panel watts.
Display Wh and the D1/D4 savings scale linearly with panel W; D2/D3 (SoC memory + link) and the memory-lever
proposals do not. Memory-lever savings per day are taken from rounds 19-21 outputs (all non-display proposals).
"""
import importlib.util,sys
spec=importlib.util.spec_from_file_location('dm','../round24/display_model.py'); 
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    dm=importlib.util.module_from_spec(spec); spec.loader.exec_module(dm)
# baseline panel W used in rounds 19-21 (light/office) and sweep ranges (A)
SWEEP={'Phone typical (18.5 Wh)':(1.3,[1.0,1.3,1.8]),'Phone heavy (18.5 Wh)':(1.3,[1.0,1.3,1.8]),
       '594H work day (70 Wh)':(3.0,[2.0,3.0,4.5]),'594H heavy day (70 Wh)':(3.0,[2.0,3.0,4.5]),
       'X9 battery day (70 Wh)':(4.0,[3.0,4.0,6.0])}
# memory-lever (non-display) savings, Wh/day, from rounds 19-21 'all proposals' minus C10's display share (A: read from .out)
# non-display proposal savings, Wh/day = 'all proposals' minus C10 (rounds 19-21 .out); C10 moves to the display column
MEM={'Phone typical (18.5 Wh)':1.32-0.228,'Phone heavy (18.5 Wh)':1.92-0.228,'594H work day (70 Wh)':7.9-1.35,
     '594H heavy day (70 Wh)':9.3-1.65,'X9 battery day (70 Wh)':20.4-1.40}
C10={'Phone typical (18.5 Wh)':0.228,'Phone heavy (18.5 Wh)':0.228,'594H work day (70 Wh)':1.35,'594H heavy day (70 Wh)':1.65,'X9 battery day (70 Wh)':1.40}
L=["# Round 25: panel-watt sensitivity\n","| Day | Panel W | Day Wh | Display share | Fits pack? | Display levers (D1-D4 + C10) Wh | Memory levers Wh | Leader |","|---|---|---|---|---|---|---|---|"]
for name,(w0,ws) in SWEEP.items():
    d=dm.DAYS[name]; disp0,s1,s2,s3,s4,_=dm.rows[name]
    for w in ws:
        k=w/w0; disp=disp0*k; day=d['day']-disp0+disp
        dl=(s1+s4+C10[name])*k+s2+s3; ml=MEM[name]
        L.append(f"| {name} | {w:.1f} | {day:.1f} | {disp/day*100:.0f}% | {'yes' if day<=d['batt'] else 'no'} ({day/d['batt']*100:.0f}%) | {dl:.2f} | {ml:.2f} | {'display' if dl>ml else 'memory'} |")
open('panel_sensitivity.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
