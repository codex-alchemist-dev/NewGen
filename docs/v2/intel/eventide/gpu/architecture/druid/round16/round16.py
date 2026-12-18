"""Druid V2 round 16: answers to the coordinator's review (estimates). Run: python3 round16.py > results.txt"""
print("1. WHAT SETS THE COLD WAKE (D23+D24+D25, AAA working set 16 MB)")
ramp, hwtd, restore, clk, refill_k = 49e-9, 50e-9, 5e-9, 100e-9, 16 * 2**20 / 1e12
print(f"   rail ramp {ramp*1e9:.0f} ns | HWTD {hwtd*1e9:.0f} ns | Blink restore {restore*1e9:.0f} ns | D24 clock {clk*1e9:.0f} ns | "
      f"L2 refill from Kache {refill_k*1e6:.1f} us (1 TB/s assumed)  -> refill is {refill_k/(refill_k+0.4e-6)*100:.0f}% of the 17 us")
print("   Without D25 (Atom, from ZAM at 400 GB/s): refill %.1f us" % (16 * 2**20 / 400e9 * 1e6))

print("\n2. INRUSH ON THE D14 STACK RAIL")
C, Vlayer, L = 3.7e-6, 0.262, 4
Q = C * Vlayer               # round 3: 3.7 uF of switched + decap per stack, charged to one layer voltage-equivalent
for I, t in ((20, 100e-9), (5, 0.4e-6)):
    print(f"   staged ramp, peak {I:>2} A: switch banks close in stages over ~{t*1e9:.0f} ns -> di/dt ~{I/t/1e9:.2f} A/ns; charge {Q*1e6:.2f} uC; stored {0.5*C*Vlayer**2*1e6:.2f} uJ (0.28 uJ with switch and stage losses, round 3)")
print("   Stack design current at 22 W: 22 / 1.05 V = %.1f A. A 20 A staged ramp stays inside it; the per-island regulator supplies it." % (22/1.05))

print("\n3. WAKE ENERGY vs BREAK-EVEN (reconciles 0.5 uJ, 156 nJ, 1.28 uJ)")
E_stack, E_core = 0.5e-6, 39e-9
for n in (4, 20):
    E = E_stack + n * E_core
    print(f"   wake with {n:>2} cores warmed: {E_stack*1e6:.2f} uJ stack + {n} x 39 nJ = {n*E_core*1e9:.0f} nJ -> {E*1e6:.3f} uJ; "
          f"beats clock-gated idle (0.2 W) for gaps > {E/0.2*1e6:.1f} us")
print("   156 nJ is the 4-core shader warm alone; round 3's 2.5 us break-even counted the stack only (0.5 uJ / 0.2 W).")

print("\n4. BATTERY 4.7 h ITEMISED (75 Wh, GPU 8 W, 15% menus)")
cpu, disp, zam, other, gpu = 4.0, 3.0, 1.0, 1.5, 8.0
play = gpu + cpu + disp + zam + other
menu = 0.0037 + 0.10 + cpu * 0.5 + disp + zam * 0.2 + other
avg = 0.85 * play + 0.15 * menu
print(f"   play: GPU {gpu} + CPU {cpu} + display {disp} + ZAM {zam} + other {other} = {play:.1f} W")
print(f"   menus: Druid cut 0.0037 + 2DKR 0.10 + CPU {cpu*0.5} + display {disp} + ZAM {zam*0.2:.1f} + other {other} = {menu:.2f} W")
print(f"   average 0.85 x {play:.1f} + 0.15 x {menu:.2f} = {avg:.2f} W -> 75 Wh / {avg:.2f} = {75/avg:.2f} h")

print("\n5. LOW END: 7.6 fps/W AND 23 fps AT 3 W (Cyberpunk 2077 Ultra, 1080p native, no upscaler, median band)")
fps22 = 47.7 * 4.03 * 22 / 39
ratio = 0.65                 # energy per op at 0.20 V vs 0.262 V, round 13 model (10% leakage)
print(f"   22 W: {fps22:.1f} fps -> {fps22/22:.2f} fps/W; floor energy/op x{ratio} -> {fps22/22/ratio:.2f} fps/W (model gives 7.56 with 40 mW uncore)")
print(f"   3 W: {3*7.56:.1f} fps native; with XeSS Quality (render x0.578 + 0.80 ms): {1/(0.578/(3*7.56)+0.8e-3):.0f} fps")
print("   The old '3 W = 4 cores at 1.39 GHz, 17.9 fps' row was superseded inside round 13: 20 cores at the floor, cut between, is better.")

print("\n6. PPW CHAIN ITEMISED (worst title, x B390)")
steps = [("V1 D390 (+58%)", 1.58), ("D1 16 MB L2", 1.08), ("D4 binning floor", 1.03), ("D2 lane groups", 1.01),
         ("06E micro-voltage", 1.12), ("D14 Stacked Islands", 1.086), ("D10 wide and slow", 1.855),
         ("leakage on +43% area", 0.914), ("RT compression in Kache", 1.03), ("D17 + D18", 1.07)]
c = 1
for n, x in steps:
    c *= x; print(f"   {n:26s} x{x:<6} -> {c:.2f}x  ({47.7*c*22/39:5.1f} fps at 22 W)")
