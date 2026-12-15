# MFX M1 check: energy saved by decoding straight to a display overlay plane (no frame write/read through Kache/ZAM + 2DKR compose pass).
for name,w,h,bpp,fps in [("4K60 10-bit 4:2:0 (Netflix)",3840,2160,15,60),("1080p30 8-bit (Zoom)",1920,1080,12,30),("8K60 10-bit",7680,4320,15,60)]:
    bits=w*h*bpp*fps
    # copy path: decoder writes frame to memory, compositor reads it, composes, writes, display reads = ~3 extra passes vs direct (A)
    for pj,label in [(1.0,"Kache/fabric ~1 pJ/bit (A)"),(1.2+0.5,"ZAM 1.2 pJ/bit + fabric (DEC+A)")]:
        print(f"{name:28s} {bits/8e9:5.2f} GB/s per pass | saved 3 passes @ {label}: {3*bits*pj*1e-12*1e3:6.1f} mW")
