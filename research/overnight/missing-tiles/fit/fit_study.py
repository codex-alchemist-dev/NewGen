"""Fit study (research only, NOT V2): drop the missing-tile candidates into the slack of the LOCKED B6c X9 layout
and re-run HotSpot with fp.py's own model. Reads a read-only copy of fp.py at /tmp/fp; writes only to fit/out/.
Usage: python3 fit_study.py VARIANT SCENARIO [grid]"""
import sys, json, os, copy
sys.path.insert(0, "/tmp/fp"); os.chdir("/tmp/fp")
import fp, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out")
cfg = json.load(open("tiles_x9.json")); sc = json.load(open("scenarios_x9.json"))
fp.SC_ENERGY = sc["memory_energy"]; fp.FABRIC = sc.get("fabric")

# new tiles placed in B6c slack (mm, y down). Sizes from candidates_sized.json (A7 raised to the 4 mm2 min tile).
NEW = {   # tid: (label, x, y, w, h, W@176, W@2k)
    "c3_phio": ("C3 photonic ext. I/O", 50.55, 17.0, 6.6, 10.0, 2.0, 128.0),   # right edge, between E1080 #1 and #3
    "c8_cgra": ("C8 CGRA", 1.6, 19.5, 5.5, 5.0, 5.0, 15.0),                    # left edge, between E1080 #0 and #2
    "a1_acc0": ("A1 accel 0", 22.5, 36.4, 3.02, 3.02, 3.0, 10.0),            # under CPU 2
    "a1_acc1": ("A1 accel 1", 32.5, 36.4, 3.02, 3.02, 3.0, 10.0),            # under CPU 3
    "a7_xr":   ("A7 XR vision", 9.2, 20.0, 2.0, 2.0, 1.5, 2.0),               # west hub, beside E1080s
}
# watts that land in EXISTING host tiles when the folded candidates ship (176 W, 2 kW)
HOST_W = {"compute": (0.25, 1.0), "kachekore": (0.5, 2.0), "psm": (0.1, 0.2), "lpisland": (0.0, 0.0), "io": (3.0, 10.0),
          "memctrl": (0.5, 2.0), "threaddirector": (0.2, 0.5), "killers1": (0.27, 0.27), "klangkerne": (0.02, 0.02), "ipu": (0.01, 0.01)}

VARIANTS = {"base": set(), "newtiles": {"new"}, "c3only": {"c3"}, "full": {"new", "host", "a4", "c5"},
            "a4only": {"a4"}, "c5only": {"c5"}, "newtiles_held": {"new", "held"}, "full_held": {"new", "host", "a4", "c5", "held"}}

def run(variant, skey, grid=64):
    flags = VARIANTS[variant]; hi = not skey.startswith("perf175") and skey != "battery15"
    S, ar, res = fp.build(cfg, {"B6c"}); cand = res["B6c"]
    scen = copy.deepcopy(sc["scenarios"][skey]); cool = sc["cooling"][scen["cooling"]]
    for tid, (lab, x, y, w, h, w1, w2) in NEW.items():
        cfg["tiles"].setdefault(tid, dict(name=lab, color="#7fd3ff", node="-", count=1))
        if "new" in flags or ("c3" in flags and tid == "c3_phio"):
            cand["rects"].append(dict(tid=tid, inst=0, name=tid, x=x, y=y, w=w, h=h)); scen[tid] = w2 if hi else w1
    if "host" in flags:
        for tid, (a, b) in HOST_W.items():
            v = b if hi else a
            if tid == "compute": scen["compute"] = [c + v for c in scen["compute"]]
            else: scen[tid] = scen.get(tid, 0) + v
    if "a4" in flags:   # A4: on-package VR conversion loss at 95 % lands right under each load (approx: +5.26 % on every logic load)
        k = 1 / 0.95
        for key, v in list(scen.items()):
            if key in ("cooling", "label", "zam_TBps", "zam_active_stacks", "si_fill", "fabric_base") : continue
            if isinstance(v, list): scen[key] = [c * k for c in v]
            elif isinstance(v, (int, float)) and not isinstance(v, bool): scen[key] = v * k
    if "c5" in flags and hi:   # C5: PIM in the ZAM logic base die, +5 W per stack while decode runs
        fp.SC_ENERGY = dict(fp.SC_ENERGY, stack_idle_W=fp.SC_ENERGY["stack_idle_W"] + 5.0)
    if "held" in flags:   # hold the package at the scenario's original total: take the added watts out of CPU + GPU pro rata
        S0 = sum(sc["scenarios"][skey]["compute"]) + sum(sc["scenarios"][skey]["gpu"])
        extra = (sum(v for k, v in scen.items() if k not in ("compute", "gpu") and isinstance(v, (int, float)) and not isinstance(v, bool) and k not in ("zam_TBps", "zam_active_stacks", "fabric_base"))
                 - sum(v for k, v in sc["scenarios"][skey].items() if k not in ("compute", "gpu") and isinstance(v, (int, float)) and not isinstance(v, bool) and k not in ("zam_TBps", "zam_active_stacks", "fabric_base"))
                 + (5.0 * 8 if ("c5" in flags and hi) else 0))   # added watts outside CPU + GPU
        k = (S0 - extra) / (sum(scen["compute"]) + sum(scen["gpu"]))
        scen["compute"] = [c * k for c in scen["compute"]]; scen["gpu"] = [g * k for g in scen["gpu"]]
        print("held: extra", round(extra, 1), "W, CPU+GPU scaled by", round(k, 3), flush=True)
    od = f"{OUT}/{variant}_{skey}"; os.makedirs(od, exist_ok=True)
    Ttop, Tbase, st = fp.hotspot_run(cand, cfg, scen, cool, "/tmp/hsbuild/src/hotspot", f"/tmp/fit_hs/{variant}_{skey}", grid)
    W, Hh = cand["W"], cand["H"]
    for tid in NEW:
        for r in cand["rects"]:
            if r["tid"] != tid: continue
            c0, c1 = int(r["x"] / W * grid), max(int(r["x"] / W * grid) + 1, int((r["x"] + r["w"]) / W * grid))
            r0, r1 = int(r["y"] / Hh * grid), max(int(r["y"] / Hh * grid) + 1, int((r["y"] + r["h"]) / Hh * grid))
            st[f"{tid}_max"] = round(float(Ttop[r0:r1, c0:c1].max()), 1)
    st.update(variant=variant, scenario=skey, grid=grid)
    json.dump(st, open(f"{od}/thermal.json", "w"), indent=1); np.save(f"{od}/heat.npy", Ttop)
    fp.draw(cand, cfg, f"{od}/heat.png", heat=Ttop, title_extra=f"\nfit study: {variant} · {skey} · {st['total_W']} W · peak {st['peak_C']} °C")
    print(json.dumps(st))

if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 64)
