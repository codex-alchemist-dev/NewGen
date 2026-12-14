"""Keynote-style exploded chip package, Blender 5.x headless (Cycles CPU).
Run:  blender -b -P blender_exploded_package.py -- --out /path/frame.png [--samples 96] [--res 1920 1080] [--explode 1.0] [--anim N]
Every dimension here is illustrative art direction, not a design. Layers bottom→top:
BGA balls, package substrate, base/interposer die, compute tiles (hybrid-bonded stack), lid (IHS).
--explode 0..1 scrubs between assembled and exploded; --anim N renders N frames of the explode."""
import bpy, bmesh, sys, math, random
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(name, default, n=1, cast=str):
    if name in argv:
        i = argv.index(name); v = [cast(x) for x in argv[i+1:i+1+n]]; return v if n > 1 else v[0]
    return default
OUT = arg("--out", "/tmp/package.png"); SAMPLES = arg("--samples", 96, cast=int)
RES = arg("--res", [1920, 1080], 2, int); EXPLODE = arg("--explode", 1.0, cast=float); ANIM = arg("--anim", 0, cast=int)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = RES
sc.render.film_transparent = False; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.render.image_settings.file_format = "PNG"

# ---------- materials ----------
def mat(name, base, metal=0.0, rough=0.4, emit=None, emit_str=0.0, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1); b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough; b.inputs["Coat Weight"].default_value = coat
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = emit_str
    return m

def die_mat(name, tint, glow):
    """Silicon die: dark mirror with a procedural block 'floorplan' grid and faint emissive traces."""
    m = mat(name, (0.02, 0.022, 0.03), metal=0.9, rough=0.18, coat=0.6)
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    brick = nt.nodes.new("ShaderNodeTexBrick"); brick.inputs["Scale"].default_value = 2.2
    brick.inputs["Brick Width"].default_value = 0.9; brick.inputs["Row Height"].default_value = 0.45
    brick.inputs["Mortar Size"].default_value = 0.012; brick.offset = 0.0
    brick.inputs["Color1"].default_value = (*tint, 1); brick.inputs["Color2"].default_value = tuple(c*0.55 for c in tint) + (1,)
    brick.inputs["Mortar"].default_value = (glow[0], glow[1], glow[2], 1)
    nt.links.new(tc.outputs["Object"], brick.inputs["Vector"])
    noise = nt.nodes.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 40
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.inputs["Factor"].default_value = 0.25
    nt.links.new(brick.outputs["Color"], mix.inputs["A"]); nt.links.new(noise.outputs["Color"], mix.inputs["B"])
    nt.links.new(mix.outputs["Result"], b.inputs["Base Color"])
    em = nt.nodes.new("ShaderNodeMath"); em.operation = "MULTIPLY"; em.inputs[1].default_value = 2.5
    nt.links.new(brick.outputs["Fac"], em.inputs[0])
    b.inputs["Emission Color"].default_value = (*glow, 1); nt.links.new(em.outputs[0], b.inputs["Emission Strength"])
    return m

M_SUB = mat("substrate", (0.03, 0.09, 0.06), rough=0.55, coat=0.4)
M_GOLD = mat("gold", (1.0, 0.72, 0.35), metal=1.0, rough=0.25)
M_SOLDER = mat("solder", (0.8, 0.8, 0.82), metal=1.0, rough=0.3)
M_LID = mat("lid", (0.85, 0.86, 0.88), metal=1.0, rough=0.22)
M_BASE = die_mat("base_die", (0.05, 0.07, 0.10), (0.0, 0.55, 1.0))
M_TILES = [die_mat("tile_a", (0.06, 0.05, 0.10), (0.25, 0.6, 1.0)),
           die_mat("tile_b", (0.04, 0.08, 0.09), (0.0, 1.0, 0.8)),
           die_mat("tile_c", (0.09, 0.05, 0.06), (1.0, 0.35, 0.25))]
M_SRAM = die_mat("sram_stack", (0.07, 0.07, 0.07), (0.9, 0.9, 1.0))

def box(name, size, loc, m, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod = o.modifiers.new("bev", "BEVEL"); mod.width = bevel; mod.segments = 3
    o.data.materials.append(m); return o

layers = []  # (object, assembled_z, exploded_z)
def layer(o, z0, z1): layers.append((o, z0, z1)); return o

# substrate + BGA (balls are one instanced object via geometry nodes-free array for speed)
sub = layer(box("substrate", (6.0, 6.0, 0.22), (0, 0, 0), M_SUB, 0.02), 0.0, 0.0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.085, segments=12, ring_count=8, location=(0, 0, 0))
ball = bpy.context.object; ball.data.materials.append(M_SOLDER)
arr = ball.modifiers.new("ax", "ARRAY"); arr.count = 24; arr.relative_offset_displace = (1.41, 0, 0)
arr2 = ball.modifiers.new("ay", "ARRAY"); arr2.count = 24; arr2.relative_offset_displace = (0, 1.41, 0)
ball.location = (-2.76, -2.76, -0.17); ball.parent = sub
# gold pad ring on substrate top
for i in range(40):
    a = i / 40 * 2 * math.pi
    box(f"pad{i}", (0.08, 0.08, 0.01), (2.7 * math.cos(a), 2.7 * math.sin(a), 0.115), M_GOLD).parent = sub

base = layer(box("base_die", (4.2, 4.2, 0.12), (0, 0, 0.17), M_BASE, 0.01), 0.17, 1.35)
tiles = [("compute", (2.0, 2.4, 0.1), (-0.95, 0.6), M_TILES[0]),
         ("graphics", (1.7, 2.4, 0.1), (1.05, 0.6), M_TILES[1]),
         ("soc", (3.8, 1.1, 0.1), (0.0, -1.45), M_TILES[2])]
for k, (n, s, xy, m) in enumerate(tiles):
    layer(box(n, s, (*xy, 0.29), m, 0.008), 0.29, 2.45 + 0.12 * k)
sram = layer(box("sram_stack", (1.6, 2.2, 0.08), (1.05, 0.6, 0.38), M_SRAM, 0.006), 0.38, 3.35)
lid = layer(box("lid", (5.0, 5.0, 0.18), (0, 0, 0.55), M_LID, 0.05), 0.55, 4.55)

def set_explode(t):
    e = t * t * (3 - 2 * t)  # smoothstep
    for o, z0, z1 in layers: o.location.z = z0 + (z1 - z0) * e

# glow planes between layers (thin emissive "bond" sheets that fade in with the explode)
M_BOND = mat("bond", (0, 0, 0), emit=(0.2, 0.7, 1.0), emit_str=0.0)
bond = box("bond_sheet", (4.0, 4.0, 0.002), (0, 0, 0.9), M_BOND)
bond.hide_render = True  # optional glow sheet; kept hidden (washes out under the key light)

# ---------- world, lights, camera ----------
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.004, 0.005, 0.008, 1)
def area(name, loc, energy, color, size):
    bpy.ops.object.light_add(type="AREA", location=loc); l = bpy.context.object; l.name = name
    l.data.energy = energy; l.data.color = color; l.data.size = size
    l.rotation_euler = (Vector((0, 0, 1.8)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return l
area("key", (6, -7, 9), 2600, (1.0, 0.97, 0.93), 5)
area("rim_cyan", (-8, 6, 4), 2200, (0.3, 0.7, 1.0), 3)
area("rim_warm", (8, 7, 2), 900, (1.0, 0.55, 0.3), 3)
# floor that fades to black for a keynote stage
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -0.4)); fl = bpy.context.object
fl.data.materials.append(mat("floor", (0.01, 0.01, 0.012), rough=0.25, coat=1.0))

bpy.ops.object.camera_add(location=(12.5, -13.5, 7.4)); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 50; cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 4.0
target = bpy.data.objects.new("target", None); sc.collection.objects.link(target); target.location = (0, 0, 2.2)
tr = cam.constraints.new("TRACK_TO"); tr.target = target; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
cam.data.dof.focus_object = target

def frame(t, path):
    set_explode(t); bond.location.z = 0.9 + 1.6 * t
    M_BOND.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.35 * t
    sc.render.filepath = path; bpy.ops.render.render(write_still=True)

if ANIM:
    for i in range(ANIM): frame(i / max(ANIM - 1, 1), OUT.replace(".png", f"_{i:04d}.png"))
else:
    frame(EXPLODE, OUT)
