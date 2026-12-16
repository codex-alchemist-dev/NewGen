import math
# --- inputs (sourced / assumed) ---
ION_1V_SINGLE = 410.0      # uA/um, TSMC IEDM 2022 single-sheet MoS2 @1V (sourced)
SHEETS = 3; STACK_FP = 2.5 # coordinator: x2.5 per footprint for 3-sheet (assumed)
VT = 0.15                  # V, assumed
ALPHA = 1.3                # assumed
RC = 42.0                  # ohm.um best (Li 2023, sourced); 50 planning
SS = 40.0                  # mV/dec Dirac-source (simulated for 2D, assumed for 04A)
RU_M0 = 656.0              # ohm/um, imec 16 nm pitch (sourced)
RHO_RAIL = 40.0            # uohm.cm, backside rail, assumed
ION_REF = ION_1V_SINGLE*STACK_FP   # uA/um, 3-sheet footprint, 1 V
# --- Ion(Vdd) model, intrinsic and series-R corrected ---
def ion(v):
    i = ION_REF*((v-VT)/(1.0-VT))**ALPHA
    # series R per um of width: 2*Rc / (SHEETS*1um) ohm
    rs = 2*RC/(SHEETS*1.0)              # ohm/um
    ieff = i
    for _ in range(50):                 # solve I = Iint*(1 - I*rs/(v-VT)) approx
        ieff = i*max(0.0, 1 - (ieff*1e-6*rs)/(v-VT))
    return i, ieff
for v in (0.25,0.30,0.35,0.70,1.0):
    i,ie = ion(v)
    print(f"Vdd {v:.2f}: Iint {i:8.1f} uA/um  Ieff {ie:8.1f} uA/um  loss {100*(1-ie/i):5.1f}%")
# --- Ioff: decades below Vt-reference current, 1 uA/um at Vgs=Vt (assumed reference) ---
for ss in (40.0, 48.0, 60.0):
    dec = VT*1000/ss
    print(f"SS {ss} mV/dec, Vt {VT} V: Ioff ~ {1e6*10**(-dec):.0f} pA/um")
print("Vt needed for 1 pA/um at SS 40:", 6*40/1000, "V ; at SS 48:", 6*48/1000)
# --- Rc sensitivity: 50 vs 42 ---
for rc in (42.0,50.0,10.0):
    rs=2*rc/SHEETS
    print(f"Rc {rc}: Rs/um {rs:.1f} ohm; at Ieff 60uA/um drop {60e-6*rs*1e3:.2f} mV")
# --- rail R ---
rho = RHO_RAIL*1e-8   # ohm.m
for w,t in ((100e-9,100e-9),(150e-9,150e-9),(200e-9,200e-9)):
    r = rho/(w*t)*1e-6
    print(f"rail {w*1e9:.0f}x{t*1e9:.0f} nm: {r:.1f} ohm/um")
rho_m0 = RU_M0*(8e-9*16e-9)/1e-6  # ohm.m implied
print("implied M0 rho uohm.cm:", rho_m0*1e8)
# --- droop: relative droop = P*R/V^2 at equal power and PDN R ---
REF=0.70
for v in (0.25,0.30,0.35):
    f = (REF/v)**2
    need = 0.5/f
    print(f"Vdd {v}: relative-droop penalty vs 0.7V {f:.2f}x ; PDN R must be <= {need:.3f} x 0.7V-node R ({1/need:.1f}x lower)")
print("rail R needed for 42 ohm/um (M0-ref/15.7):", 656/ (0.5/((0.7/0.25)**2)) , "-> target ohm/um", 656*0.5/((0.7/0.25)**2))
