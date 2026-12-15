# Sizing a live low-frequency wave solver (FDTD, 2nd-order, 7-point stencil) for Klangkerne.
c=343.0
def size(fmax, L, W, H, ppw=7, bytes_per_cell=4*2, flop_per_cell=12, pj_flop=0.8, pj_byte_sram=0.05):
    lam=c/fmax; dx=lam/ppw
    cells=(L/dx)*(W/dx)*(H/dx)
    dt=dx/(c*3**0.5)*0.95
    steps=1/dt
    gflops=cells*steps*flop_per_cell/1e9
    mem_mb=cells*bytes_per_cell/1e6
    p_mw=gflops*1e9*pj_flop*1e-12*1e3 + cells*steps*bytes_per_cell*3*pj_byte_sram*1e-12*1e3
    return dict(fmax=fmax,dom=f"{L}x{W}x{H} m",dx_m=round(dx,3),cells=int(cells),steps_per_s=int(steps),gflops=round(gflops,1),sram_MB=round(mem_mb,2),power_mW=round(p_mw,1))
for args in [(200,20,20,5),(200,30,30,10),(250,30,30,10),(400,30,30,10),(200,60,60,20)]:
    print(size(*args))
