"""Keynote render of a bare-die (no IHS, mobile) FOveros 2.0 package from a die-map floorplan with real-layout textures.
blender -b -P blender_foveros_package.py -- --tex DIR --out f.png [--samples N] [--res W H] [--explode 0..1] [--anim N] [--shot hero|closeup]
Floorplan + textures come from die_package_textures.py (floorplan_tex.json). 1 Blender unit = 1 mm.
Thicknesses are exaggerated for readability (art direction); x/y sizes follow the die map."""
import bpy, sys, json, math, os
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
def arg(n, d, k=1, c=str):
    if n in argv:
        i = argv.index(n); v = [c(x) for x in argv[i + 1:i + 1 + k]]; return v if k > 1 else v[0]
    return d
TEX = arg("--tex", "/tmp/die/tex"); OUT = arg("--out", "/tmp/pkg.png"); SAMPLES = arg("--samples", 64, c=int)
RES = arg("--res", [1920, 1080], 2, int); EXP = arg("--explode", 0.0, c=float); ANIM = arg("--anim", 0, c=int); SHOT = arg("--shot", "hero")
SRC = arg("--src", "/tmp/die/tex_src"); BLOCK = arg("--block", 5.0, c=float)   # closeup: full-res source layout, one block = BLOCK mm
F = json.load(open(f"{TEX}/floorplan_tex.json")); MM = F["mm_px"]
px0, py0, pw, ph = F["package"]; PW, PH = pw / MM, ph / MM
def xy(t):  # die-map px -> mm, package centred, y up
    return ((t["x"] + t["w"] / 2 - px0 - pw / 2) / MM, -(t["y"] + t["h"] / 2 - py0 - ph / 2) / MM, t["w"] / MM, t["h"] / MM)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = RES
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"

def principled(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; return m, m.node_tree, m.node_tree.nodes["Principled BSDF"]
def simple(name, col, metal=0., rough=.4, coat=0., emit=None, es=0.):
    m, nt, b = principled(name); b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough; b.inputs["Coat Weight"].default_value = coat
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = es
    return m
def die_mat(tex, emit=0.7, src=None, rep=(1, 1)):
    """Real-layout texture: albedo + emission from colour map, metallic from metal map, Cycles thin-film from film map.
    src=design name: use the full-resolution source layout from SRC, repeated rep times with mirroring (macro shots)."""
    m, nt, b = principled("die_" + (src or tex)); N = nt.nodes; L = nt.links
    if src:
        tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (rep[0], rep[1], 1)
        L.new(tc.outputs["UV"], mp.inputs["Vector"])
    def img(k, noncolor):
        n = N.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(f"{SRC}/{src}_{k}.png" if src else f"{TEX}/{tex}_{k}.png")
        if noncolor: n.image.colorspace_settings.name = "Non-Color"
        n.interpolation = "Cubic"
        if src: n.extension = "MIRROR"; L.new(mp.outputs["Vector"], n.inputs["Vector"])
        return n
    c, f, mt = img("color", False), img("film", True), img("metal", True)
    L.new(c.outputs["Color"], b.inputs["Base Color"]); L.new(c.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = emit
    mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = 1000.0
    L.new(f.outputs["Color"], mul.inputs[0]); L.new(mul.outputs[0], b.inputs["Thin Film Thickness"])
    b.inputs["Thin Film IOR"].default_value = 1.45
    mm = N.new("ShaderNodeMath"); mm.operation = "MULTIPLY"; mm.inputs[1].default_value = 0.8
    L.new(mt.outputs["Color"], mm.inputs[0]); L.new(mm.outputs[0], b.inputs["Metallic"])
    b.inputs["Roughness"].default_value = 0.22; b.inputs["Coat Weight"].default_value = 0.15; b.inputs["Coat Roughness"].default_value = 0.05
    return m

def slab(name, cx, cy, w, h, z0, t, mat, side=None, bevel=0.03):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, cy, z0 + t / 2)); o = bpy.context.object; o.name = name
    o.scale = (w, h, t); bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(side or mat); o.data.materials.append(mat)
    for p in o.data.polygons: p.material_index = 1 if p.normal.z > 0.5 else 0   # textured top, plain sides
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.cube_project(cube_size=1); bpy.ops.object.mode_set(mode="OBJECT")
    # top face UVs: map exactly 0..1 across the slab
    uv = o.data.uv_layers.active.data
    for p in o.data.polygons:
        if p.normal.z > 0.5:
            for li in p.loop_indices:
                v = o.data.vertices[o.data.loops[li].vertex_index].co
                uv[li].uv = ((v.x - (cx - w / 2)) / w, (v.y - (cy - h / 2)) / h)
    if bevel:
        bm = o.modifiers.new("b", "BEVEL"); bm.width = bevel; bm.segments = 2; bm.limit_method = "ANGLE"
    return o

M_SUB = simple("substrate", (0.025, 0.06, 0.05), rough=.5, coat=.5)
M_SIDE = simple("si_side", (0.05, 0.05, 0.06), metal=.6, rough=.25)
M_BASE = simple("basedie", (0.02, 0.03, 0.05), metal=.7, rough=.2, coat=.8, emit=(0.1, 0.6, 1.0), es=0.0)
M_ZAMTOP = simple("zam_top", (0.03, 0.035, 0.045), metal=.85, rough=.12, coat=.7)
M_ZAMSIDE = simple("zam_side", (0.25, 0.27, 0.3), metal=.8, rough=.3)
M_BOND = simple("zam_bond", (0.0, 0.0, 0.0), emit=(0.3, 0.85, 1.0), es=2.0)
M_BALL = simple("ball", (0.8, 0.8, 0.82), metal=1, rough=.3)

objs = []   # (obj, z_assembled_offset_target) for explode
SUB_T, BASE_T, TILE_T = 1.0, 0.45, 0.35
sub = slab("substrate", 0, 0, PW, PH, 0, SUB_T, M_SUB, bevel=0.3)
bt = os.path.join(TEX, "basedie_color.png")
base = slab("basedie", 0, 0, PW - 0.4, PH - 0.4, SUB_T, BASE_T, die_mat("basedie", 0.9) if os.path.exists(bt) else M_BASE, M_SIDE)
objs.append((base, 1.0))
for t in F["tiles"]:
    cx, cy, w, h = xy(t)
    if t["id"] == "zam":     # ZAM: tall stack of DRAM dies with glowing bond lines, beside the tiles (not stacked on them)
        z = SUB_T + BASE_T; n = 8; dt = 0.19
        for k in range(n):
            d = slab(f"{t['label']}_d{k}", cx, cy, w - 0.3, h - 0.3, z + k * (dt + 0.02), dt, M_ZAMTOP if k == n - 1 else M_ZAMSIDE, M_ZAMSIDE, bevel=0.01)
            objs.append((d, 2.2 + 0.55 * k))
            if k < n - 1:
                g = slab(f"{t['label']}_b{k}", cx, cy, w - 0.34, h - 0.34, z + k * (dt + 0.02) + dt, 0.02, M_BOND, bevel=0)
                objs.append((g, 2.2 + 0.55 * k + 0.27))
        continue
    if "tex" not in t: continue
    if t["id"] == "sort":   # hybrid-bonded die on Klangkerne
        o = slab(t["label"], cx, cy, w, h, SUB_T + BASE_T + TILE_T, 0.25, die_mat(t["tex"]), M_SIDE, bevel=0.02); objs.append((o, 6.0))
        continue
    macro = SHOT == "closeup" and t["id"] == "gpu" and t["label"].endswith("1")
    mat = die_mat(t["tex"], src="mac16", rep=(w / BLOCK, h / BLOCK)) if macro else die_mat(t["tex"])
    o = slab(t["label"], cx, cy, w - 0.12, h - 0.12, SUB_T + BASE_T, TILE_T, mat, M_SIDE, bevel=0.02)
    objs.append((o, 3.2))
# BGA under the substrate
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, segments=10, ring_count=6, location=(-PW / 2 + 1, -PH / 2 + 1, -0.22))
ball = bpy.context.object; ball.data.materials.append(M_BALL)
a1 = ball.modifiers.new("x", "ARRAY"); a1.count = int(PW - 1); a1.use_relative_offset = False; a1.use_constant_offset = True; a1.constant_offset_displace = (1.0, 0, 0)
a2 = ball.modifiers.new("y", "ARRAY"); a2.count = int(PH - 1); a2.use_relative_offset = False; a2.use_constant_offset = True; a2.constant_offset_displace = (0, 1.0, 0)
base_z = {o.name: o.location.z for o, _ in objs}
def explode(e):
    e = e * e * (3 - 2 * e)
    for o, dz in objs: o.location.z = base_z[o.name] + dz * 2.2 * e

w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.003, 0.004, 0.007, 1)
def area(loc, e, col, size, tgt=(0, 0, 1)):
    bpy.ops.object.light_add(type="AREA", location=loc); l = bpy.context.object; l.data.energy = e; l.data.color = col; l.data.size = size
    l.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
area((60, 10, 90), 40000, (1, .96, .92), 30)          # big soft key: makes the thin-film colours swing
area((-80, 40, 25), 45000, (.35, .6, 1), 25)           # cool rim
area((80, 45, 18), 30000, (1, .5, .3), 20)             # warm rim
bpy.ops.mesh.primitive_plane_add(size=800, location=(0, 0, -0.6)); bpy.context.object.data.materials.append(simple("floor", (.006, .006, .008), rough=.45, coat=0))

bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt)
tr = cam.constraints.new("TRACK_TO"); tr.target = tgt; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
cam.data.dof.use_dof = True; cam.data.dof.focus_object = tgt
def shot(kind):
    if kind == "closeup":   # macro into the routed metal of the top-left GPU tile corner
        g = [t for t in F["tiles"] if t["label"].endswith("1") and t["id"] == "gpu"][0]; cx, cy, w, h = xy(g)
        tgt.location = (cx - w / 2 + 1.6, cy + h / 2 - 1.4, SUB_T + BASE_T + TILE_T)
        cam.location = (tgt.location.x + 2.2, tgt.location.y - 3.4, tgt.location.z + 1.9); cam.data.lens = 85; cam.data.dof.aperture_fstop = 4
    else:
        tgt.location = (0, -1, 1.5); cam.location = (40, -95, 66); cam.data.lens = 48; cam.data.dof.aperture_fstop = 11
shot(SHOT)
def render(e, path): explode(e); sc.render.filepath = path; bpy.ops.render.render(write_still=True)
if ANIM:
    for i in range(ANIM): render(i / max(ANIM - 1, 1), OUT.replace(".png", f"_{i:04d}.png"))
else: render(EXP, OUT)
