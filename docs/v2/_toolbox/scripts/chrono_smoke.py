"""PyChrono smoke test: rigid body vehicle-ish check, a box sliding down a ramp with contact; prints final pose.
(The full Chrono::Vehicle wheeled models need the vehicle data files; see README.) Usage: python chrono_smoke.py"""
import pychrono as chrono
sys_ = chrono.ChSystemNSC(); sys_.SetGravitationalAcceleration(chrono.ChVector3d(0, -9.81, 0))
mat = chrono.ChContactMaterialNSC(); mat.SetFriction(0.3)
ground = chrono.ChBodyEasyBox(10, 0.2, 4, 1000, True, True, mat); ground.SetFixed(True)
ground.SetRot(chrono.QuatFromAngleZ(-0.3)); sys_.Add(ground)
box = chrono.ChBodyEasyBox(0.5, 0.5, 0.5, 500, True, True, mat); box.SetPos(chrono.ChVector3d(-3, 1.5, 0)); sys_.Add(box)
sys_.SetCollisionSystemType(chrono.ChCollisionSystem.Type_BULLET)
for _ in range(2000): sys_.DoStepDynamics(1e-3)
p = box.GetPos(); print("pychrono OK, box after 2 s:", round(p.x, 3), round(p.y, 3), round(p.z, 3), "speed", round(box.GetPosDt().Length(), 3))
