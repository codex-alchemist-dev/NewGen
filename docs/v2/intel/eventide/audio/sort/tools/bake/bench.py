"""Bake-stage timings on this container (Sonoral round 3).
Measures: QEM decimation 2.1M -> 8,400 triangles (V1's 250:1), diffraction-edge
flagging on the proxy (dihedral test), and a 48-mode low-frequency eigen-solve for a
100 m^3 room at 200 Hz (finite differences, the Tiefton-class problem).
Container: few shared CPU cores, so these are upper bounds for one core.
"""
import time, numpy as np, pyfqmr, scipy.sparse as sp, scipy.sparse.linalg as sla

def terrain(n):                     # n x n grid -> 2(n-1)^2 triangles, rough surface
    x, y = np.meshgrid(np.linspace(0, 50, n), np.linspace(0, 50, n))
    rng = np.random.default_rng(1)
    z = np.sin(x / 3) * np.cos(y / 4) * 2 + rng.normal(0, 0.05, x.shape)
    v = np.c_[x.ravel(), y.ravel(), z.ravel()]
    i = np.arange(n * n).reshape(n, n)
    a, b, c, d = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel()
    f = np.r_[np.c_[a, b, c], np.c_[b, d, c]]
    return v, f

v, f = terrain(1026)                # ~2.1 M triangles
print(f"input: {len(f):,} triangles")
t = time.perf_counter()
s = pyfqmr.Simplify(); s.setMesh(v, f)
s.simplify_mesh(target_count=8400, aggressiveness=7, preserve_border=True, verbose=0)
pv, pf, _ = s.getMesh()
dt = time.perf_counter() - t
print(f"QEM decimation to {len(pf):,} triangles ({len(f)/len(pf):.0f}:1): {dt:.2f} s on one core ({len(f)/dt/1e6:.2f} M tris/s)")

t = time.perf_counter()
fn = np.cross(pv[pf[:, 1]] - pv[pf[:, 0]], pv[pf[:, 2]] - pv[pf[:, 0]])
fn /= np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12
edges = np.sort(np.r_[pf[:, [0, 1]], pf[:, [1, 2]], pf[:, [2, 0]]], axis=1)
fid = np.r_[np.arange(len(pf))] .repeat(1)
fid = np.r_[np.arange(len(pf)), np.arange(len(pf)), np.arange(len(pf))]
order = np.lexsort((edges[:, 1], edges[:, 0])); e, fo = edges[order], fid[order]
same = np.all(e[1:] == e[:-1], axis=1)
pairs = np.c_[fo[:-1][same], fo[1:][same]]
cosang = np.einsum('ij,ij->i', fn[pairs[:, 0]], fn[pairs[:, 1]])
flag = cosang < np.cos(np.radians(20))
dt2 = time.perf_counter() - t
print(f"edge flagging: {len(pairs):,} shared edges, {flag.sum():,} flagged (>20 deg): {dt2*1e3:.1f} ms")

# Low-frequency modal solve: 5 x 5 x 4 m room (100 m^3), h = lambda/6 at 200 Hz
c, fmax = 343.0, 200.0
h = c / fmax / 6
L = np.array([5.0, 5.0, 4.0]); n = np.maximum((L / h).astype(int) + 1, 3)
def lap1d(m, h):                    # Neumann (rigid walls)
    d = np.full(m, -2.0); d[0] = d[-1] = -1.0
    return sp.diags([np.ones(m - 1), d, np.ones(m - 1)], [-1, 0, 1]) / h**2
Ls = [lap1d(m, L[k] / (m - 1)) for k, m in enumerate(n)]
I = [sp.identity(m) for m in n]
A = (sp.kron(sp.kron(Ls[0], I[1]), I[2]) + sp.kron(sp.kron(I[0], Ls[1]), I[2]) + sp.kron(sp.kron(I[0], I[1]), Ls[2])).tocsc()
t = time.perf_counter()
w, _ = sla.eigsh(-A, k=49, sigma=0, which='LM')
dt3 = time.perf_counter() - t
freqs = np.sort(np.sqrt(np.abs(w)) * c / (2 * np.pi))[1:49]
print(f"modal solve: {A.shape[0]:,} nodes, 48 modes up to {freqs[-1]:.0f} Hz: {dt3*1e3:.0f} ms (V1 bake: ~4 s per zone on Core 500)")
print(f"first modes (Hz): {', '.join(f'{x:.1f}' for x in freqs[:6])}  (analytic 5 m axial: {c/10:.1f} Hz)")
