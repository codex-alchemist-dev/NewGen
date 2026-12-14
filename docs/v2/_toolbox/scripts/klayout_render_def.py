# KLayout batch render of a routed DEF (LEF cells + sky130 tech LEF) to PNG.
# Usage: klayout -zz -rd def=FILE -rd lefs=a.lef,b.lef -rd gds=cells.gds -rd out=FILE.png -rd w=2400 -rd h=2400 -r klayout_render_def.py
import pya
opt = pya.LoadLayoutOptions(); cfg = opt.lefdef_config
cfg.lef_files = lefs.split(","); cfg.read_lef_with_def = False
ly = pya.Layout(); ly.read(globals()["def"], opt)
top = ly.top_cells()[0].name
if "gds" in globals() and gds:
    opt2 = pya.LoadLayoutOptions(); opt2.cell_conflict_resolution = pya.LoadLayoutOptions.CellConflictResolution.OverwriteCell
    ly.read(gds, opt2)
lv = pya.LayoutView()
idx = lv.show_layout(ly, False)
lv.active_cellview().cell = ly.cell(top); lv.max_hier(); lv.zoom_fit()
lv.set_config("background-color", "#05070a"); lv.set_config("grid-visible", "false")
lv.save_image(out, int(w), int(h)); print("saved", out, "top cell", top, "layers", ly.layers())
