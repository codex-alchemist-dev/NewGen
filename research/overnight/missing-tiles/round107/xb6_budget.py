# XB6 budget check: 96 kHz / 24-bit stereo, 2 ms latency budget (wH105 page canon)
fs,bits,ch=96000,24,2
rate=fs*bits*ch; print(f"payload {rate/1e6:.3f} Mb/s")
blk=0.002*fs; print(f"2 ms = {blk:.0f} samples/channel = {blk*bits*ch/1e3:.1f} kbit per block")
for phy in (0.3e9,1e9,2.4e9):
    print(f"  air time per block at {phy/1e9:.1f} Gb/s PHY: {blk*bits*ch/phy*1e6:.1f} us (+ ~50-100 us preamble/ack overhead, A)")
pose=200*6*16; print(f"head pose 6-axis x16 bit @200 Hz: {pose/1e3:.1f} kb/s (raw; quaternion 4x16 @200 Hz = {200*64/1e3:.1f} kb/s)")
print("R-TWT (arXiv 2402.15900): 4 ms period -> <3 ms average delay; sub-2 ms needs a <=~1 ms service period on a dedicated P2P link (A/S)")
