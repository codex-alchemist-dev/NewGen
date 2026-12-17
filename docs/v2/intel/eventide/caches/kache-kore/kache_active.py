"""Kache Kore active-mode figures, round 1 (PROPOSED). Prints every number in ACTIVE.md.
Tags: F Francis, C coordinator, U tile doc unchecked, A assumption made here."""
# --- Hit latency budget (ns) -------------------------------------------------------------
def hop(mm, router):  # FOveros 2.0 V2 model (floorplan-x9.md section 4 note, PR 150): 27.5 ps + 7 ps/mm + router
    return 0.0275 + 0.007*mm + router
steps_common = {"requester miss detect + queue": 0.5, "tag lookup (sector tags, 04A SRAM)": 1.0,
                "on-die route to bank and back (~2 x 8 mm, repeated wire)": 1.1, "requester fill": 0.3}
bank = {"hot tier (04A SRAM bank)": (1.0, 1.0), "IGZO tier (06E 2T0C bank, stacked)": (5.5, 8.5)}
for label, (mm, router) in {"CPU, circuit path (10 mm)": (10, 0.0), "GPU, packet path (37 mm)": (37, 0.5)}.items():
    h = hop(mm, router)
    for b, (lo, hi) in bank.items():
        base = sum(steps_common.values()) + 2*h
        print(f"{label:28s} {b:36s} hop {h:.2f} ns x2 -> hit {base+lo:.1f}" + (f"-{base+hi:.1f}" if hi != lo else "") + " ns")
print("V1: ~8 ns access, 9 ns typical X9 round trip")

# --- Energy per bit on a hit (pJ/bit) ----------------------------------------------------
fabric = 0.010                          # 10 fJ/bit FOveros 2.0 target (F, DECISIONS D4)
tag = 64*0.05/512                       # 64 tag bits at 0.05 pJ/bit, amortised over a 512-bit line (A)
wire_full = 0.5*0.2e-15*8000*0.45**2*1e12   # 0.2 fF/um, 8 mm, 0.45 V, activity 0.5 (A)
wire_low = 0.5*0.2e-15*8000*0.45*0.1*1e12   # low-swing 0.1 V driver from a 0.45 V rail (A)
sram_rd = 0.03                          # bitline + sense + decode at 0.45 V (A)
igzo_rd = (0.08, 0.18)                  # 2T0C read: read transistor + higher-voltage bitline (A)
hot_full = fabric+tag+wire_full+sram_rd; hot_low = fabric+tag+wire_low+sram_rd
print(f"\nwire full swing {wire_full:.3f}, low swing {wire_low:.3f} pJ/bit; tag {tag:.4f}")
print(f"Hot hit: {hot_low:.2f}-{hot_full:.2f} pJ/bit; IGZO hit: {fabric+tag+wire_low+igzo_rd[0]:.2f}-{fabric+tag+wire_full+igzo_rd[1]:.2f} pJ/bit; planning figure 0.4 (C)")

# --- Bandwidth against the fabric (TB/s) -------------------------------------------------
FABRIC = 125            # 1 Pbps kept (Elementalist multi-tile, Dec 15)
OTHER = 42 + 16         # MC -> clients + GPU bisection (floorplan-x9 fabric demand)
DEMAND = 10             # Kache demand today (floorplan-x9)
KV = 24                 # Kache must beat this to help KV decode (memory NOTES, coordinator)
print(f"\nFabric headroom for Kache: {FABRIC-OTHER} TB/s")
for bw in (10, 24, 32, 48, 64, 100):
    tot = OTHER+bw
    for pj, tag_ in ((0.4, "0.4 C"), (hot_full, f"{hot_full:.2f} derived")):
        pass
    print(f"  Kache {bw:3d} TB/s: fabric {tot:3d} TB/s = {tot/FABRIC*100:4.0f}% of 1 Pbps; power {bw*8*0.4:4.0f} W at 0.4 pJ/bit, {bw*8*hot_full:4.0f} W at {hot_full:.2f}")
# Banks for 48 TB/s
for name, clk, width in (("hot tier", 2.0, 64), ("IGZO tiers (30% of traffic)", 1.0, 64)):
    share = 1.0 if name == "hot tier" else 0.3
    print(f"  {name}: {48e12*share/(clk*1e9*width):.0f} banks at {clk} GHz x {width} B for 48 TB/s")
print(f"  X9 hot tier per bank at 384 banks: {16*1024/3.5/384:.1f} MB")
