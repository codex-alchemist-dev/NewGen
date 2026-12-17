"""Sonoral round 7: .ablx V1 (implied) vs V2 bytes per triangle and per scene.
V1 fields (Klangkerne page): 6-bit material index, 8 x 8-bit absorption, 8-bit scattering,
diffraction-edge flag. Everything else is an estimate. Edge flag ratio measured in bake_bench (35%)."""
EDGE_FLAG_FRAC = 3705 / 10550          # measured on the decimated proxy
EDGES_PER_TRI = 1.5

def v1_bytes_per_tri():
    verts = 3 * 3 * 4                  # unindexed FP32 triangle
    surface = 10                       # 6 + 64 + 8 + 1 bits, padded
    nodes = 256 / (4 * 3)              # raw BVH4-class node ~256 B, 4 tris per leaf, 4-wide -> ~N/12 nodes
    edges = EDGES_PER_TRI * EDGE_FLAG_FRAC * 16
    return verts + surface + nodes + edges, dict(verts=verts, surface=surface, nodes=nodes, edges=edges)

def v2_bytes_per_tri():
    nodes = 80 / 21                    # compressed BVH8 node (Ylitie 2017), ~3 tris per leaf -> ~N/21 nodes
    leaves = 3 * 3 * 2                 # 16-bit vertices quantised to the leaf box
    surface = 2 + 1                    # 16-bit surface-palette index + flags (3 edge bits, thin-partition bit)
    edges = EDGES_PER_TRI * EDGE_FLAG_FRAC * 16
    return nodes + leaves + surface + edges, dict(nodes=nodes, leaves=leaves, surface=surface, edges=edges)

v1, d1 = v1_bytes_per_tri(); v2, d2 = v2_bytes_per_tri()
print(f"V1 implied: {v1:.1f} B/tri  " + ", ".join(f"{k} {v:.1f}" for k, v in d1.items()))
print(f"V2:         {v2:.1f} B/tri  " + ", ".join(f"{k} {v:.1f}" for k, v in d2.items()))
print(f"ratio {v1/v2:.2f}x smaller")
for mb in (14, 60):
    tris = mb * 2**20 / v1
    print(f"V1 scene {mb} MB -> ~{tris/1e3:,.0f}k proxy triangles (~{tris*250/1e6:,.0f} M graphics triangles at 250:1) -> V2 {tris*v2/2**20:.1f} MB")
print(f"palette entry: 6+64+8+64 bits material/absorption/scattering/transmission = {(6+64+8+64+7)//8} B; 65,536 entries max = {65536*18/2**20:.1f} MB worst case")
s5 = 4 * 2**20
print(f"S5 4 MB holds {s5/v2/1e3:,.0f}k V2 triangles = {s5/v2/8400:.0f} rooms of 8,400 triangles")
print(f"Atom 1 MB store: {2**20/v2/8400:.1f} rooms")
zam = 1.1e6 / 0.2e-3              # V1: 1.1 MB HRTF loads in <0.2 ms -> >=5.5 GB/s
print(f"ZAM rate implied by V1 HRTF load: >= {zam/1e9:.1f} GB/s; refill full S5: <= {s5/zam*1e3:.2f} ms (block 2.67 ms)")
