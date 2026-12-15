"""Routes to 256 GB per ZAM stack on a 13.84 x 12.0 mm footprint (Francis fixed: 2 TB = 8 x 256 GB)."""
A=13.84*12.0; target_Gb=256*8
print(f"footprint {A:.1f} mm2, target {target_Gb} Gb -> {target_Gb/A:.2f} Gb/mm2 of stack footprint")
real_layer=1.125*8/171   # Gb/mm2 per DRAM layer, real HB3DM (VLSI 2026 T17-5)
routes=[
 ("A  more layers at real-HB3DM density",real_layer,1),
 ("B  planar commodity-class array (~0.45 Gb/mm2 x 0.75 array eff.)",0.45*0.75,1),
 ("C  4F2 vertical-gate cells (SK hynix VLSI'26) planar, 0.75 eff.",0.45*1.5*0.75,1),
 ("D  monolithic 3D DRAM die, 16 cell tiers (Samsung VS-DRAM VLSI'26), 4F2, 0.7 eff.",0.45*1.5*16*0.7,16),
 ("E  IGZO 4F2 BEOL tiers, 8 tiers per die, 0.6 eff. (Cool Stack)",0.45*1.5*8*0.6,8),
]
si_um=3.0; bond_um=1.0
for name,d,tiers in routes:
    per_die=d*A; n=target_Gb/per_die
    import math; nl=math.ceil(n)
    h=nl*(si_um+bond_um+ (tiers-1)*0.15)  # extra height per monolithic tier ~150 nm
    print(f"{name}\n    {d:.3f} Gb/mm2/die -> {per_die/8:.1f} GB/die -> {nl} dies, array stack ~{h:.0f} um")
# thermal through stack: 24 W/stack (192 W / 8) over footprint
q=24/(A*1e-6)
for nl in [8,34,228]:
    R=nl*(si_um*1e-6/150 + bond_um*1e-6/5)
    print(f"through-stack dT for {nl} layers at {q/1e4:.1f} W/cm2: {q*R:.2f} K")
