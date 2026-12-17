# 2DKR round 5: colour-heavy case (MCY 50% zero -> 2.65:1) at V1 16384x9600, 60 Hz, 96-bit. Estimates; see round-5-colour-heavy.md.
import itertools
ZAM,KACHE,LINK=1.8,0.4,0.0097
px=16384*9600; hz=60; B=12; C=2.65; L=4
def watts(changing,static,t,lev,kache_GB=2.5):
    l1,l2,l3='1' in lev,'2' in lev,'3' in lev
    layers = changing+(1 if (l3 and static>0) else static)       # layers read per recomposed tile
    tt = t if l1 else 1.0                                         # share of tiles recomposed
    pj = 6+1.5*4.5 - (1.5*0.5*1.5 if l2 else 0)                    # 12.75 pJ; L2: 1.5 near-zero channels at half blend energy
    rd = px*tt*layers*B/C*hz/1e9
    readset = px*layers*B/C/1e9
    fk = min(1,kache_GB/readset)
    mem = rd*8*(fk*KACHE+(1-fk)*ZAM)/1000
    lg = px*tt*layers*hz*pj*1e-12
    # unchanged tiles (L1): streamed from last-scan-out copy in Kache (full-scan panel; 0 with Panel Replay)
    reuse = px*(1-tt)*B/C*hz/1e9*8*KACHE/1000 + px*(1-tt)*hz*2e-12
    link = px*hz*B*8*LINK*1e-12
    return mem+lg+reuse+link, readset
scen={'Strict worst: 4 layers all changing, every tile':(4,0,1.0),
      'Full-screen animation: 2 changing + 2 static layers, every tile':(2,2,1.0),
      'Heavy desktop: 4 layers changing on 50% of tiles':(4,0,0.5),
      'Heavy desktop: 2 changing + 2 static, 50% of tiles':(2,2,0.5)}
sets=['none','1','2','3','12','13','23','123']
print('| Scenario | '+' | '.join('L'+s if s!='none' else 'none' for s in sets)+' |')
for n,(c,s,t) in scen.items():
    print('| '+n+' | '+' | '.join(f"{watts(c,s,t,'' if x=='none' else x)[0]:.2f}" for x in sets)+' |')
for kb in (2.85,4.0):
    w,_=watts(4,0,1.0,'2',kb); print(f"strict worst, L2, Kache {kb} GB: {w:.2f} W")
