# Round 5 arithmetic (media tiles). All inputs labelled in docs.
px4k60=3840*2160*60; px1080p30=1920*1080*30
print("4K60 px/s",px4k60/1e9,"1080p30",px1080p30/1e6)
# MFX
E0=0.25e-9
print("MFX base mW",E0*px4k60*1e3)
print("M1 0.65V",E0*(0.65/0.75)**2*px4k60*1e3)
print("M2 0.12nJ@0.75 ->0.65V",0.12e-9*(0.65/0.75)**2*px4k60*1e3, "peak 8K120 W",0.12e-9*7680*4320*120)
for v in (0.30,0.45): print("M3 06E",v,E0*(v/0.70)**2*px4k60*1e3)
print("M2+M3 0.30",0.12e-9*(0.30/0.75)**2*px4k60*1e3)
refB=px4k60*3*2.0; print("ref GB/s",refB/1e9,"ZAM1.2",refB*8*1.2e-12*1e3,"ZAM1.8",refB*8*1.8e-12*1e3,"Kache",refB*8*0.4e-12*1e3,"Kache comp-40%",refB*0.6*8*0.4e-12*1e3)
# BionzXR
Eb=2.3e-9
print("BX base",Eb*px1080p30*1e3)
for v in (0.30,0.25,0.20): e=Eb*(v/0.45)**2; print("B1",v,e*1e9,e*px1080p30*1e3,"preset",0.7*e*px1080p30*1e3)
print("V1 mW/MHz cross 1px/clk nJ/px",1.2e-3/1e6*1e9, "1080p30 mW",1.2e-9*px1080p30*1e3)
bits=px1080p30*4.8*8; print("enc mem ZAM",bits*1.2e-12*1e3,"Kache",bits*0.4e-12*1e3)
# XR passthrough
rows=3000; cols=3000; eyes=2; stripe=64; look=300
for F,lanes in ((120,4),(90,3)):
    T=1/F; rt=T/rows; s=stripe*rt; pr=eyes*rows*cols*F
    tr=cols*stripe*eyes*12/200e9; isp=cols*stripe*eyes/(lanes*0.6e9); w=look*rt
    tot=s+tr+isp+w+0.1e-3+0.1e-3
    print(F,"Hz row us",rt*1e6,"stripe ms",s*1e3,"tr",tr*1e3,"isp",isp*1e3,"warp",w*1e3,"total ms",tot*1e3,"pxrate G",pr/1e9,"band ms",s*1e3)
    out=eyes*3840*3840*F
    isp45=pr*180e-12; isp30=isp45*(0.30/0.45)**2
    rx=pr*12*2.4e-12; buf=pr*1.5*2*8*0.4e-12; warp=out*10e-12
    enc=out*20e-12; link=out*30/6*4e-12; raw=out*30*4e-12; light=out*30*0.5e-12
    tot30=rx+isp30+buf+warp+enc+link; tot45=rx+isp45+buf+warp+enc+link
    print(" mW rx",rx*1e3,"isp45",isp45*1e3,"isp30",isp30*1e3,"buf",buf*1e3,"warp",warp*1e3,"enc",enc*1e3,"link6:1",link*1e3,"raw4pJ",raw*1e3,"iDPlight",light*1e3,"tot30",tot30*1e3,"tot45",tot45*1e3, "heavy enc 2.3/0.455 W",out*2.3e-9,out*0.455e-9)
print("buffer MB YUV",look*cols*eyes*1.5/1e6,"mm2",look*cols*eyes*1.5*8/38.1e6)
