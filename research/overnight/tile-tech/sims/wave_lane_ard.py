# Round 6 S1-bold: how high can live wave acoustics go? FDTD cost ~ f^4 (cells f^3 x steps f). ARD (Raghuvanshi 2009) reports ~10-100x less compute than FDTD at equal accuracy (needs ~2.6 pts/wavelength vs ~10).
c=343
def fdtd(f,V,ppw=7):
    dx=c/f/ppw; cells=V/dx**3; steps=1/(dx/(c*3**0.5)*0.95); return cells*steps*12/1e9, cells
def ard(f,V,ppw=2.6):
    dx=c/f/ppw; cells=V/dx**3; steps=1/(dx/(c*3**0.5)*0.95); return cells*steps*30/1e9, cells   # ~30 flop/cell/step incl DCT, interface (A)
V=30*30*10
for f in (200,500,1000):
    g1,c1=fdtd(f,V); g2,c2=ard(f,V)
    print(f"{f:5d} Hz, 9,000 m3: FDTD {g1:9.0f} GFLOP/s ({c1/1e6:6.1f} M cells) | ARD {g2:8.0f} GFLOP/s ({c2/1e6:5.2f} M cells) | ARD power @0.8 pJ/flop {g2*0.8:7.0f} mW")
