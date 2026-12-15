# Motion-to-ear waterfall vs V1 Sonoral 6.4 ms (SoRT, 48 kHz / 128-smp blocks)
fs=48000
def chain(imu_hz, blk, out_blk, codec_ms=0.3, fuse_ms=0.1):
    imu=0.5*1000/imu_hz*2  # worst-case sample age = 1 period
    comp=blk/fs*1000       # wait for + compute in one block
    out=out_blk/fs*1000    # output buffer
    return imu,fuse_ms,comp,out,codec_ms,imu+fuse_ms+comp+out+codec_ms
rows=[("V1 reading: IMU 1 kHz, IR 128, out 128",1000,128,128),
      ("Audio late-latch: IR 128 kept, pose rotation in 32-smp sub-blocks, IMU 2 kHz",2000,32,32),
      ("Late-latch at 16 smp, IMU 4 kHz",4000,16,16)]
for n,i,b,o in rows:
    r=chain(i,b,o); print(f"{n}: IMU {r[0]:.2f} + fuse {r[1]:.2f} + compute {r[2]:.2f} + out {r[3]:.2f} + codec {r[4]:.2f} = {r[5]:.2f} ms")
print("Wired speakers + Hallraum 1,024-tap FIR (V1 +1.9 ms): V1 chain ->", round(chain(1000,128,128)[5]+1.9,2),"ms")
print("BT LE Audio LC3 headset, 7.5 ms frame + ~10 ms link/jitter: adds ~17-20 ms -> ~24-26 ms; head tracking should run in the earbud IMU path or the gain is lost")
# rotation cost: per sub-block rotate 3rd-order ambisonic mix (16 ch) then binaural decode 16ch x 2 ears x 256 tap
ops=16*16*48000 + 16*2*256*48000
print(f"Rotation + binaural decode cost: {ops/1e9:.2f} GMAC/s per listener (fits a small fixed unit; ~{ops*1e-12*1e3:.1f} mW at 1 pJ/MAC)")
