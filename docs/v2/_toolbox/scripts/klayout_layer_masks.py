# Export one white-on-black PNG mask per sky130 layer from a routed DEF (+ std-cell GDS merged in),
# so the masks can be coloured and composited into die-shot textures. Real layout geometry only.
# klayout -zz -rd def=X.def -rd outdir=DIR -rd px=4096 -r klayout_layer_masks.py
import pya, os
PDK = "/opt/mamba/envs/eda/share/pdk/sky130A"
SC = PDK + "/libs.ref/sky130_fd_sc_hd"
opt = pya.LoadLayoutOptions(); c = opt.lefdef_config
c.lef_files = [SC + "/techlef/sky130_fd_sc_hd__nom.tlef", SC + "/lef/sky130_fd_sc_hd.lef"]
c.map_file = PDK + "/libs.tech/klayout/tech/sky130A.map"
c.read_lef_with_def = False
ly = pya.Layout(); ly.read(globals()["def"], opt)
top = [t for t in ly.top_cells() if ly.cell(t.cell_index()).name not in ()][0]
# pull real transistor-level cell layouts into the LEF abstracts
o2 = pya.LoadLayoutOptions(); o2.cell_conflict_resolution = pya.LoadLayoutOptions.CellConflictResolution.OverwriteCell
ly.read(SC + "/gds/sky130_fd_sc_hd.gds", o2)
top = max(ly.top_cells(), key=lambda t: t.bbox().area())
LAYERS = {"nwell": (64, 20), "diff": (65, 20), "poly": (66, 20), "licon": (66, 44), "li1": (67, 20), "mcon": (67, 44),
          "met1": (68, 20), "via": (68, 44), "met2": (69, 20), "via2": (69, 44), "met3": (70, 20), "via3": (70, 44),
          "met4": (71, 20), "via4": (71, 44), "met5": (72, 20)}
px = int(globals().get("px", 4096)); out = globals()["outdir"]; os.makedirs(out, exist_ok=True)
lv = pya.LayoutView(); lv.show_layout(ly, False); lv.active_cellview().cell = top
lv.set_config("background-color", "#000000"); lv.set_config("grid-visible", "false")
lv.set_config("text-visible", "false"); lv.set_config("cell-box-visible", "false"); lv.max_hier()
bb = top.bbox(); s = max(bb.width(), bb.height()) * ly.dbu
for name, (l, d) in LAYERS.items():
    lv.clear_layers(); n = pya.LayerPropertiesNode(); n.source = f"{l}/{d}@1"
    n.fill_color = n.frame_color = 0xFFFFFF; n.dither_pattern = 0; n.width = 0; lv.insert_layer(lv.end_layers(), n)
    lv.zoom_box(pya.DBox(bb.left * ly.dbu, bb.bottom * ly.dbu, bb.left * ly.dbu + s, bb.bottom * ly.dbu + s))
    lv.save_image(f"{out}/{name}.png", px, px)
print("top", top.name, "size um", bb.width() * ly.dbu, bb.height() * ly.dbu)
