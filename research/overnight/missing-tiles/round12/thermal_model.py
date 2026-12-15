"""Round 12 thermal/mechanical sensing. A = assumption, G = public/V1/fp.py. Proposed only."""
import math
print("== TH1 between-sensor hotspot error ==")
for grad in (1.0,2.0,4.0):  # A: lateral gradient degC/mm under dense CPU logic (fp.py CPU block ~2.8 W/mm2)
    for pitch in (3.0,1.0):
        print(f"gradient {grad} C/mm, sensor pitch {pitch} mm: worst miss ~{grad*pitch/2:.1f} C")
print("Guardband recovered by a model-based virtual sensor (A): ~2-3 C -> ~1-2 % clock at the Tj limit (A: ~1 % f per 1.5 C near Tjmax)")
print()
print("== TH2 online thermal-path resistance from power steps ==")
dts_res=0.1  # A: DTS resolution C
for path,R in (("laptop Tj->ambient",0.30),("X9 LM TIM layer",0.02),("dock lid->coolant (V2 canon 0.006-0.010)",0.008)):
    for dP in (10,50):
        dT=R*dP; res=dts_res/dP
        print(f"{path}: R {R} K/W, step {dP} W -> dT {dT:.2f} C; resolution {res:.3f} K/W ({res/R*100:.0f} % of R)")
print("Averaging N steps improves resolution ~1/sqrt(N): 25 steps -> 5x")
print()
print("== TH4 ambient-masked fan (fan affinity laws, G) ==")
for extra_db in (5,10):
    n=10**(extra_db/50)   # sound power ~ 50 log10(N)
    q=n; cap=q**0.8       # A: heat removal ~ airflow^0.8
    print(f"+{extra_db} dB allowed: rpm x{n:.2f}, airflow +{(q-1)*100:.0f} %, heat removal +{(cap-1)*100:.0f} %")
print("GNA already estimates 'acoustic context' (V1) -> room noise floor sets the fan cap")
print()
print("== Predictive pre-spin ==")
C=150.0; R=0.30  # A: laptop heat-sink effective mass 150 J/K, R 0.3 K/W -> tau
tau=C*R
print(f"sink tau ~{tau:.0f} s; fan spin-up ~1.5 s (A): pre-spinning 1.5 s before a predicted burst removes ~{(1-math.exp(-1.5/tau))*100:.0f} % of the lag -> small; value is acoustic (slow ramps instead of surges)")
