# R5-3 x XB6: wireless motion-to-ear, rotation on SoC (pose back-channel) vs in earbud
fs=48000; sb=32/fs*1e3
soc={"earbud IMU 2 kHz age":0.5,"pose uplink (Wi-Fi 7 rTWT, C26 <=1 ms)":1.0,"fuse":0.1,
     "rotate+decode 32-smp sub-block":sb,"output sub-block":sb,"downlink (wH105 claim, sub-2 ms)":2.0,"earbud DAC":0.3}
bud={"earbud IMU 2 kHz age":0.5,"rotate+decode in earbud, 32-smp":sb,"output sub-block":sb,"earbud DAC":0.3}
for n,c in (("SoC rotation over XB6",soc),("Earbud rotation (bus streamed over XB6)",bud)):
    print(n+": "+" + ".join(f"{k} {v:.2f}" for k,v in c.items())+f" = {sum(c.values()):.2f} ms")
print("Payload: stereo 96k/24 = %.1f Mbps (XB6 4.6 incl. overhead); 3rd-order ambisonic bus 16 ch 48k/24 = %.1f Mbps"%(2*96e3*24/1e6,16*48e3*24/1e6))
print("Reference: V1 wired 6.4 ms; Bluetooth LE Audio path ~24-26 ms")
