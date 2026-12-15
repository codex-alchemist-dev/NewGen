"""±30 % area sensitivity on rounds 15-16 package fits. Scaled: every X9-derived/estimated area.
Held fixed: V1-stated Klangkerne 18 mm2 and the one NewGen ZAM die (13.84 x 12.0 mm, Francis)."""
ZAM=166.1
cases={
 # name: (estimated footprint, fixed footprint, usable, adds)
 'Atom P9-599HF planar':        (145-18, 18, 89, 9.8),
 'Atom P9-599HF 2-level (14A-E base)': (111.6-18-7.8, 18, 89, 7.8),
 'Atom P9-599HF 3-level (a)':    (56-9, 9, 89, 4.0),
 'Core i9':                     (535-18, 18, 952, 15),
 'U9 HX 2 ZAM, Kache 4 tiers':  (957-18-2*ZAM, 18+2*ZAM, 946, 15),
 'U9 HX 1 ZAM, Kache 4 tiers':  (777-18-ZAM, 18+ZAM, 946, 15),
 'U9 HX 1 ZAM, Kache 2 tiers':  (915-18-ZAM, 18+ZAM, 946, 15),
 'X7 worst (2 E1080, 4 ZAM)':   (1642-18-4*ZAM, 18+4*ZAM, 2798, 131),
 'X9 on B6c':                   (2884-18-8*ZAM, 18+8*ZAM, 3933, 140),
}
print(f"{'case':38s} {'-30%':>7s} {'base':>7s} {'+30%':>7s}   (fill incl. all adds; >100% = does not fit)")
for k,(est,fix,u,a) in cases.items():
    r=[(est*f+fix+a*f)/u*100 for f in (0.7,1.0,1.3)]
    print(f"{k:38s} {r[0]:6.0f}% {r[1]:6.0f}% {r[2]:6.0f}%")
