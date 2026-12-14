"""Optiland + RayOptics smoke test: trace a stock Cooke triplet, save a 2D layout and spot diagram, print RMS spot.
Usage: micromamba run -n optics python optics_smoke.py OUTDIR"""
import sys, os, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
from optiland.samples.objectives import CookeTriplet
from optiland import analysis
lens = CookeTriplet()
fig, ax = lens.draw(); plt.savefig(f"{out}/cooke_layout.png", dpi=130); plt.close("all")
spot = analysis.SpotDiagram(lens); spot.view(); plt.savefig(f"{out}/cooke_spot.png", dpi=130); plt.close("all")
print("optiland RMS spot radius per field (mm):", [round(float(x), 5) for x in [r[0] if hasattr(r, '__len__') else r for r in spot.rms_spot_radius()]])
print("optiland EFL (mm):", float(lens.paraxial.f2()))
# RayOptics: simple singlet first-order data
from rayoptics.environment import OpticalModel
from rayoptics.raytr.opticalspec import PupilSpec, FieldSpec, WvlSpec
opm = OpticalModel(); opm.radius_mode = True; sm = opm['seq_model']; osp = opm['optical_spec']
osp['pupil'] = PupilSpec(osp, key=['object', 'epd'], value=10.0)
osp['fov'] = FieldSpec(osp, key=['object', 'angle'], flds=[0., 5.])
osp['wvls'] = WvlSpec([('F', .5), ('d', 1.), ('C', .5)], ref_wl=1)
sm.gaps[0].thi = 1e10
sm.add_surface([50.0, 4.0, 'N-BK7', 'Schott']); sm.add_surface([-50.0, 47.0])
opm.update_model()
fod = opm['analysis_results']['parax_data'].fod
print("rayoptics singlet EFL (mm):", round(fod.efl, 3), " BFL:", round(fod.bfl, 3))
