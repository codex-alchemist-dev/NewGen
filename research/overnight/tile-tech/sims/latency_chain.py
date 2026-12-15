#!/usr/bin/env python3
"""V1 XeLL Pro+: 'Effective latency <= native w/ 4x MFG'. Budget the chain for native 60 fps rendering, display at 240 Hz.
Stages in ms. Interpolation must hold one rendered frame; extrapolation does not. Late warp (decided, display tile) re-samples input at scan-out."""
nat=1000/60; disp=1000/240
sample=0.5      # HID poll 1-8 kHz, avg wait (A)
sim=nat*0.5     # CPU sim+submit, Reflex-style just-in-time (A)
render=nat      # GPU frame
scan=disp/2     # avg to the pixel row (A)
warp=0.5        # late-warp + edge regen on display tile (A)
rows={
 "native, no gen":                           sample+sim+render+scan,
 "4x interpolation, no warp":                sample+sim+render+nat+1.0+scan,
 "4x interpolation + late warp (camera)":    sample+warp+scan,
 "4x interpolation + late warp (game event)":sample+sim+render+nat+1.0+scan,
 "4x extrapolation + late warp (game event)":sample+sim+render+1.0+scan,
 "Event Overlay (proposed; event sprite on overlay plane)": sample+1.0+warp+scan,
}
base=rows["native, no gen"]
for k,v in rows.items(): print(f"{k:58s} {v:6.1f} ms  ({'<= native' if v<=base+0.05 else '> native'})")
