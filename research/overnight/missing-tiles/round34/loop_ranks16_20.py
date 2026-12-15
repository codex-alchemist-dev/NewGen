"""Round 34 numbers (A = assumption)."""
import math
L=["# Round 34 numbers\n"]
# AUD2: speaker protection lets a micro-speaker run nearer its real excursion/thermal limits instead of a static worst-case EQ
for x in (1.5,2.0):
    L.append(f"AUD2: {x:.1f}x usable cone excursion at low frequency = +{20*math.log10(x):.1f} dB SPL there (A); same thermal limit, model-tracked voice-coil temperature.")
# C10 = tile-tech I2: standby cost reminder
L.append(f"C10/I2: GenX320 ULP 36 uW = {36e-6/10e-3*100:.2f} % of PH1's 10 mW standby (r18).")
open('loop_ranks16_20.out','w').write("\n".join(L)+"\n"); print("\n".join(L))
