# 2DKR Glass Unit (dossier 08): frosted-glass blur energy at 4K120, compute vs memory traffic.
px=3840*2160; hz=120
for frac in (1.0,0.25):
    pps=px*hz*frac
    ops=pps*6          # dual-Kawase at quarter res ~ 6 ops/output px amortised
    e_ops=ops*0.5e-12  # 0.5 pJ/op FP16 on 14A-E (assumption)
    # extra pass: read backdrop + write blurred (8 B/px each, FP16 RGBA) through Kache at ~1 pJ/bit (assumption, photonic+SRAM)
    e_mem_extra=pps*16*8*1e-12
    # inline: blur taps come from the compositor's line buffers (on-tile SRAM ~0.05 pJ/bit), no extra fabric pass
    e_mem_inline=pps*16*8*0.05e-12
    print(f"glass area {frac*100:.0f}%: compute {e_ops*1e3:.1f} mW | separate pass mem {e_mem_extra*1e3:.0f} mW | inline-in-compositor mem {e_mem_inline*1e3:.1f} mW")
