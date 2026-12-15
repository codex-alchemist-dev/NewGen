"""Speculation loops on the 9 inventive pushes: first-principles numbers, loop 1 (naive) -> loop 2 (refined).
Every input is labelled: G = grounded (source or textbook), A = my assumption."""
import math, random, statistics as st
out = []
def p(*a): out.append(" ".join(str(x) for x in a))

p("## 1 Burst-scheduled power")
I_step = 15 / 1.1                     # A: one UHP core stepping 0 -> 15 W at 1.1 V
t_vr = 50e-9                          # A: integrated VR loop response
dV_ok = 0.03                          # A: 30 mV allowed droop
C_need = I_step * t_vr / dV_ok
p(f"L1 decap to ride an unscheduled {I_step:.1f} A step for {t_vr*1e9:.0f} ns at {dV_ok*1e3:.0f} mV: {C_need*1e6:.1f} uF")
p(f"   on-die MIM at 20 fF/um2 (A) -> {C_need/20e-15/1e6:.0f} mm2 of capacitor per core: impossible, so chips carry a droop guardband instead")
for g in (0.05, 0.10):                # A: typical first-droop guardband 5-10 % of Vdd
    for share in (0.5, 0.8):          # A: share of the guardband that is due to unpredictable steps
        dv = g * share
        p(f"L1 guardband {g:.0%}, removable share {share:.0%}: dV {dv:.1%} -> f gain ~{dv:.1%} (k=1) -> 10 GHz V8 burst ~{10*(1+dv):.2f} GHz, or power at fixed f -{1-(1-dv)**2:.1%}")
stag = 1e-6                           # A: firing-order stagger between cylinders
p(f"L2 refinement: 1-4-6-3-8-5-7-2 with {stag*1e6:.0f} us stagger makes package di/dt 8x smaller than all-at-once;"
  f" a 1 us pre-ramp (VR sees schedule) needs only {I_step/1e-6/1e6:.1f} A/us per core, far inside IVR slew. Push holds; claim ~+2.5-8 % burst clock.")

p("\n## 2 Decay-as-feature KV")
ret25 = (400, 1000)                   # G: imec IGZO 2T0C >400 s (2020), >1000 s (2021)
dT, halving = 90 - 25, 12             # A: retention halves every ~12 C
f = 2 ** (dT / halving)
p(f"L1 retention at 90 C: {ret25[0]/f:.0f}-{ret25[1]/f:.0f} s (25 C: {ret25} s, /{f:.0f})")
bits = 12e9 * 8                       # A: IGZO tiers ~3x the 4 GB SRAM hot tier
E_ref = 10e-15                        # A: read+restore per bit
for t in (ret25[0] / f, 1.0):
    p(f"L1 full refresh power at t_ret {t:.1f} s: {bits*E_ref/t*1e3:.2f} mW")
p("L2 finding: refresh is already ~mW, so 'let LSBs decay' saves almost no power. Refined push: spend IGZO's analog level window as")
kv_tok = 2 * 80 * 8 * 128 * 2         # G: Llama-70B-class GQA, FP16 K+V per token
p(f"   multi-level cells (4-level IGZO reported, arXiv 2610.16255): 70B KV = {kv_tok/1e6:.2f} MB/token, 128k = {kv_tok*131072/1e9:.0f} GB FP16, {kv_tok*131072/4/1e9:.0f} GB INT4")
p("   -> INT4 128k context fits 12 GB of 2-bit/cell IGZO in 6 GB of cells; importance-ranked tokens get a 2nd cell (error-protected MSBs). Push re-scoped: decay -> precision-by-importance.")

p("\n## 3 Beam-raced pose")
px_deg = 160 / 22000                  # G(V1-derived): 22K px across 160 deg
for w in (100, 300, 500):             # A: head yaw deg/s
    p(f"L1 head {w} deg/s: 1 px of motion every {px_deg/w*1e6:.0f} us; whole 2,400 Hz frame (417 us) smears {w*417e-6/px_deg:.0f} px top-to-bottom with one pose per frame")
bands = 16
p(f"L1 per-band warp, {bands} bands: {300*417e-6/bands/px_deg:.1f} px at 300 deg/s")
a, t = 5000, 1e-3                      # A: 5,000 deg/s2 head accel, 1 ms prediction horizon
p(f"L2 constant-velocity prediction error over {t*1e3:.0f} ms at {a} deg/s2: {0.5*a*t*t:.4f} deg = {0.5*a*t*t/px_deg:.2f} px -> kHz IMU + prediction is enough;")
p("   MAFR drops the whole screen to stage 3 during fast motion, which relaxes the pixel budget further. Push holds; IMU need ~1-2 kHz, not tens of kHz.")

p("\n## 4 Healthiest-octet V8")
random.seed(1); sig = 0.03            # A: core-to-core Fmax sigma 3 %
gains = []
for _ in range(20000):
    x = sorted(random.gauss(0, 1) for _ in range(32)); gains.append(st.mean(x[-8:]) - st.mean(x[:8] if False else x))
pick = st.mean(gains)
p(f"L1 X9 has 32 UHP: best 8 vs average core = +{pick:.2f} sigma = +{pick*sig:.1%} Fmax -> 10 GHz burst ~{10*(1+pick*sig):.2f} GHz (U/I SKUs have 8 UHP: no choice there)")
n = 0.2                               # G-ish: NBTI dVth ~ t^n, n 0.16-0.25
p(f"L2 rotation: duty 8/32 = 25 % per core -> aging dVth x{0.25**n:.2f} ({1-0.25**n:.0%} less) vs fixed octet; but picking 'healthiest' concentrates use, so the sequencer must cap duty. Push holds only on X7/X9 (16-32 UHP).")

p("\n## 5 Tags in ECC")
p(f"L1 tag bits: 4 per 16 B granule = {4/128:.1%} of data; 2 TB ZAM -> {2e12*4/128/1e9:.1f} GB, carried in ECC bits (AmpereOne precedent, G)")
p(f"L2 separate Kache tag cache not needed: tags ride with the line; Kache 4 GB SRAM grows by {4e9*4/128/1e6:.0f} MB of bits (+3.1 %). Refined push: inline tags in Kache lines, zero extra latency.")

p("\n## 6 Dark-lane photonics")
lane = 200e9                          # A: 200 Gb/s per lane (ring modulator class, arXiv 2609.36690 >200G)
for prof, tbps in (("battery", 0), ("adapter", 2), ("dock", 64)):
    nl = math.ceil(tbps * 1e12 / lane)
    p(f"L1 {prof}: {tbps} Tbps -> {nl} lanes, {tbps*1e12*2e-12:.0f} W at 2 pJ/b")
p("L2 wake budget: heater tau ~us, ring lock search ~10-100 us (A), laser on + settle ~ms (A) vs dock thermal gate <1 s (Francis): lanes are lit long before the dock can take 2 kW. Push holds.")

p("\n## 7 PQ-signed silicon health")
sig_b, per_day = 4627, 1              # G: ML-DSA-87 signature 4,627 B
p(f"L1 one signed Merkle root per day: {sig_b*365/1e6:.1f} MB/year; verify ~1.3 ms (FPGA ML-DSA-65, G-ish). Cost is nil; push is composition, holds.")

p("\n## 8 SONAR + UWB")
E_rng, hz, budget = 0.1e-3, 1, 0.05   # A: 0.1 mJ per two-way ranging, 1 Hz; Atom Supersaver 0.05 W (V1)
p(f"L1 UWB presence at {hz} Hz: {E_rng*hz*1e3:.2f} mW = {E_rng*hz/budget:.1%} of the 0.05 W Supersaver budget. Ranging ~10 cm, AoA ~5-10 deg (A, phone-class).")
p("L2: run UWB only after SONAR's Wi-Fi Doppler sees motion (SONAR as wake gate) -> UWB duty falls further. Push holds.")

p("\n## 9 Spatial haptics from SoRT")
src, fs, taps = 64, 2000, 64          # A
p(f"L1 haptic extraction {src} sources x {fs} Hz x {taps} taps = {src*fs*taps/1e6:.0f} MMAC/s: trivial next to 4 x 96M ray-steps/s SoRT")
p("L2 sync: audio-touch asynchrony is noticed beyond ~20-25 ms (A, perception literature); haptic path runs at audio-buffer latency (~2-5 ms). Push holds; open question is tuning (B&O).")
print("\n".join(out)); open(__file__.replace(".py", ".out"), "w").write("\n".join(out) + "\n")
