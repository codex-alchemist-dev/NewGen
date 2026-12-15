#!/usr/bin/env python3
"""PSM P1/R3-9 check: ML-DSA-65 sign/verify cost (pyca/cryptography 50, software, this container's CPU) vs ECDSA P-384,
to size 'every tile a trusted device' attestation (~40 tile RoT cores sign, the platform root verifies all) at boot and on wake."""
import time
from cryptography.hazmat.primitives.asymmetric import mldsa, ec
from cryptography.hazmat.primitives import hashes
msg=b"tile measurement digest "*4
def bench(f,n):
    t=time.perf_counter()
    for _ in range(n): f()
    return (time.perf_counter()-t)/n*1e6
cls=[c for c in dir(mldsa) if "PrivateKey" in c and "65" in c] or [c for c in dir(mldsa) if "PrivateKey" in c]
K=getattr(mldsa,cls[0]); sk=K.generate(); pk=sk.public_key(); sig=sk.sign(msg)
s=bench(lambda: sk.sign(msg),300); v=bench(lambda: pk.verify(sig,msg),300)
e=ec.generate_private_key(ec.SECP384R1()); es=e.sign(msg,ec.ECDSA(hashes.SHA384()))
s2=bench(lambda: e.sign(msg,ec.ECDSA(hashes.SHA384())),300); v2=bench(lambda: e.public_key().verify(es,msg,ec.ECDSA(hashes.SHA384())),300)
print(f"{cls[0]}: sign {s:.0f} us, verify {v:.0f} us, sig {len(sig)} B")
print(f"ECDSA P-384: sign {s2:.0f} us, verify {v2:.0f} us, sig {len(es)} B")
tiles=40
print(f"X9 boot/wake attestation, {tiles} tiles: parallel per-tile sign {s:.0f} us + serial root verify {tiles*v/1000:.2f} ms (software, one container core)")
print(f"evidence traffic {tiles*len(sig)/1024:.0f} KB")
