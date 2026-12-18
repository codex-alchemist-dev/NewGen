# Capture size per minute (AcoustX X32): raw vs delta+zlib-6 on synthetic smooth motion. Software only.
import numpy as np, zlib, struct
try:
    import zstandard as zstd; Z=lambda b: zstd.ZstdCompressor(level=3).compress(b)
except ImportError:
    Z=lambda b: zlib.compress(b,6)
BPS=375; N_BLOCKS=BPS*60; rng=np.random.default_rng(1)
def run(n_moving):
    # positions: smooth random walk (walking speed ~1.5 m/s), float32 xyz per moved source per block
    v=rng.normal(0,1.5,(n_moving,3)).astype(np.float32)
    p=rng.uniform(-50,50,(n_moving,3)).astype(np.float32)
    pose=np.zeros(12,np.float32)
    raw=bytearray(); q=bytearray(); prevq=None
    for b in range(N_BLOCKS):
        v+=rng.normal(0,0.05,v.shape).astype(np.float32); p+=v/BPS
        pose[:3]+=0.004; pose[3:7]=[0,0,np.sin(b/500),np.cos(b/500)]
        blk=struct.pack('<Q',b)+pose.tobytes()[:40]+p.tobytes()      # 48 B pose rec + 12 B/src
        raw+=blk
        qi=np.round(p*1000).astype(np.int32)  # 1 mm quantisation, delta vs previous block
        d=qi if prevq is None else qi-prevq; prevq=qi
        q+=d.astype(np.int16 if d.size and np.abs(d).max()<32767 else np.int32).tobytes()
        q+=struct.pack('<Q',b)+pose.tobytes()[:40]
    return len(raw), len(Z(bytes(raw))), len(Z(bytes(q)))
for n in (0,64,1024):
    r,zr,zq=run(n)
    print(f"{n:5d} moving: raw {r/1e6:7.1f} MB/min | raw+zlib {zr/1e6:6.1f} | 1mm delta+zlib {zq/1e6:6.1f} MB/min")
