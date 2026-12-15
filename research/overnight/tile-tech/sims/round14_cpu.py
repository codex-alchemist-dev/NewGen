# Round 14: Efficiency-mode CPU line. V1: Darkmont 0.18 W/core min ("lowest x86 core"), LPE-only system 1-5 W. McPAT C17: A9-class core 22 nm LOP.
mcpat={0.8:(2000,0.809+0.383),0.7:(1610,0.476+0.178),0.6:(1188,0.271+0.071)}
node=0.35  # A: 22 nm LOP -> 06E-class energy per op (two+ node generations, plus 06E efficiency focus)
perf=3.0   # A: Darkmont ~3x A9 work per cycle-equivalent -> more switched cap per cycle
for V,(f,w) in mcpat.items():
    print(f"McPAT A9 {V} V {f} MHz: {w:.2f} W/core at 22 nm -> Darkmont-class 06E est {w*node*perf:.2f} W/core at full activity")
for duty in (0.2,0.4):
    for per in (0.18,0.36):
        print(f"  2 cores, {duty*100:.0f}% busy, {per} W/core when busy, 15 mW/core idle retention (A): {2*(per*duty+0.015*(1-duty)):.2f} W")
print("With proposed Whisper NTV (E1, C17 0.48x at 0.6 V): busy power x0.48")
print(f"  2 cores 40% busy at 0.36 W -> {2*(0.36*0.48*0.4+0.015*0.6):.2f} W")
led_before=3.64; cpu_old=0.9
for cpu in (0.45,0.30):
    print(f"Efficiency ledger with CPU {cpu} W: {led_before-cpu_old+cpu:.2f} W (V1 5.7 W)")
