# E2 Gaze-Stage Render Map on CRT-VR canon. Shared model (CRT-VR page, main): refresh = 120 Hz x 3,024 grid dots / dots scanned (72x42, illustrative)
G=3024
cases=[("Still, mild foveation (page 227 Hz)",227),("Still, page demo (637 Hz)",637),("Still, scan-stage demo 836 Hz (core 156 + mid 240 + edge 38 = 434)",836),
       ("Slowing: fovea full, rest stage 3 (1,423 Hz)",1423),("Motion, all stage 3, min aggressiveness (2,400 Hz)",2400),("Motion, max (3,000 Hz)",3000),("Whip demo (3,456 Hz)",3456)]
MP=24000*24000/1e6  # A: ~24K x 24K per eye
print(f"Full res per eye (A): {MP:.0f} MP; full-field 120 Hz = {MP*120/1e3:.1f} Gpx/s per eye")
for n,hz in cases:
    f=120/hz
    print(f"  {n}: dots/pass {f*100:5.1f}% of full ({f*G:.0f}/{G}); render every pass -> {MP*f*hz/1e3:.1f} Gpx/s/eye (always = full@120); "
          f"render content at 240 Hz + scan-out reuse -> {MP*f*240/1e3:.1f} Gpx/s/eye")
