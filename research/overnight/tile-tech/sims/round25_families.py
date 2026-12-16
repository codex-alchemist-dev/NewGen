# Round 25: top-10 cross-sized on the missing-tiles per-family cases (r70-r76). V1 SKU power figures; ZAM stack counts from the kept ladder (X9 8, X7/U9 6, C 2), I9-594HX DDR6 (V1), P9-599HF LPDDR6X (V1). Per stack: idle 0.80, SR 0.161, fast PD 0.155 W (C66). A where marked.
sku={ # name: (stacks, supersaver, efficiency, balanced, performance, unleashed, v8)
"X9-599HKX":(8,0.5,5.7,55,176,2000,True),
"X7-579HKX":(6,0.5,4.1,45,116,1100,True),
"U9-594H (Core Ultra 500)":(6,0.5,2.5,14,25,None,False),
"C9-594H (Core 500)":(2,0.5,1.7,9,15,None,False),
"I9-594HX (Core i500, DDR6)":(0,0.5,1.8,64,115,None,False),
"P9-599HF (Atom phone, LPDDR6X)":(0,0.05,0.3,None,None,None,False),
}
print(f"{'SKU':32s} {'ZAM SR std / 10x':>18s} {'% of Supersaver':>16s} {'ZAM idle / R10-1':>18s} {'% of Efficiency':>16s}")
for n,(st,ss,ef,ba,pe,un,v8) in sku.items():
    if st:
        sr=st*0.161; sr10=sr/10; idle=st*0.8; pd=st*(0.8*0.1+0.155*0.9)
        print(f"{n:32s} {sr:7.2f} / {sr10:5.3f} W {sr/ss*100:6.0f}% -> {sr10/ss*100:3.0f}% {idle:7.2f} / {pd:5.2f} W {idle/ef*100:6.0f}% -> {pd/ef*100:3.0f}%")
    else:
        print(f"{n:32s} {'n/a (not ZAM)':>18s}")
print("\nretention needed for Supersaver 0.5 W if other lines = 0.28 W (C81): ZAM SR <= 0.22 W")
for n,(st,ss,*_) in sku.items():
    if st: print(f"  {n:32s} needs >= {st*0.161/0.22:.1f}x JEDEC retention")
