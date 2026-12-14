# Ceraluminesium simulation toolbox (Dec 14 2026)

Tools that were installed and smoke-tested in the cloud container, so we can build and test the graded shell in simulation, with priority on drop and impact.
Every number in `demos/` is a smoke test with placeholder textbook properties. None of it is a design result.

## Status at a glance

| Tool | Job for Ceraluminesium | Status here | How to get it |
|---|---|---|---|
| LAMMPS PERI (peridynamics) | Drop, ball-drop and edge-chip fracture, crack paths through layers | WORKS. Plate drop demo ran in 39 s on 4 cores | apt `lammps` (2024) or conda env `lmp` (2025.07) |
| LAMMPS MD, Al–O potentials | Interfaces (Al/Al2O3, Mg/MgAl2O4), nacre "mortar" bonding, nanoindentation | WORKS. Streitz–Mintmire alpha-Al2O3 relax: a = 4.724 Å, c = 13.078 Å, q(Al) = +2.90 | apt `lammps` has QEQ + SMTBQ (`ffield.smtbq.Al2O3`) + `AlO.streitz`, COMB3, `AlSiMgCuFe.meam`, `MgAl.rann`. Conda `lmp` has REAXFF, ML-PACE, ML-SNAP but no QEQ fix |
| CalculiX 2.21 (`ccx`) | Static/implicit and explicit dynamic FE, ring-on-ring, flexure | WORKS. Neper → CalculiX pipeline ran (22.6k tets, 0.45 s) | apt `calculix-ccx` |
| Code_Aster 18.1 | Industrial FE: contact, dynamics, damage (closest open thing to Europlexus) | WORKS. Official test `forma01a` → DIAGNOSTIC OK | conda env `aster` (`code-aster`) |
| FEniCSx (dolfinx 0.11) | Custom physics: thermal residual stress through the graded wall, phase-field fracture | WORKS. Bilayer cool-down demo ran | conda env `fem` |
| Gmsh 4.x | Meshing the shell, corners and layers | WORKS | apt + conda `fem` |
| Neper 7.0.1 | Microstructures: brick-and-mortar platelets, grains, layered tessellations; exports CalculiX/Abaqus meshes | WORKS. 60-platelet layered tessellation, meshed and rendered | conda env `neper` |
| pycalphad 0.12 | Phase equilibria: Mg–Al buffer, ZrO2–Al2O3 (ZTA layer), spinel route | WORKS with bundled databases `Al-Mg_Zhong.tdb` and `zrlayalo.tdb` (Al–Zr–Y–La–O). No open Mg–Al–O (spinel) database found yet | conda env `fem` |
| Quantum ESPRESSO 7.6 + SSSP 1.1.2 | DFT for dopants incl. Cr, Ce, Nd, Zr, Y, Mg | WORKS. Conda QE 7.6 reads UPF fine, so the QE 6.7 source rebuild is no longer needed. Cr, Ce, Nd metal SCF all converged (3 s, 50 s, 24 s) | conda env `qe`; SSSP from conda-forge `sssp` package (efficiency + precision, ~100 MB each) |
| CHGNet 0.4.2 (universal ML potential) | Fast relaxations of big interface cells (Mg/MgAl2O4/Al2O3) before DFT | WORKS. Relaxed Al2O3, MgO, MgAl2O4 cells | conda env `ml` + CPU torch from download.pytorch.org |
| OpenRadioss | Industry-style explicit drop test (what phone makers use LS-DYNA for) | BLOCKED. Binaries and source live only on github.com, which this environment's network policy denies. Docker Hub copies are rate-limited and third-party | Allow github.com in the cloud environment, or install natively on Dom-tron's PC (Windows build exists) |
| Peridigm | Standalone peridynamics | NOT INSTALLED. No conda package; source on GitHub (blocked). LAMMPS PERI covers the same models (PMB, LPS, VES, EPS) | — |
| OpenCalphad, DREAM.3D, Europlexus, MOOSE | — | NOT AVAILABLE here (no package / blocked host). Neper replaces DREAM.3D for generation; Code_Aster replaces Europlexus | — |
| PseudoDojo | Alternative pseudopotentials | UNREACHABLE (pseudo-dojo.org timed out). SSSP covers every element we need | — |
| Also on conda-forge, not installed | MFront (custom material laws for Code_Aster/CalculiX), deal.II, pymatgen, phonopy, atomman | Available if needed | — |

Important caveat for DFT: SSSP is PBE. The Dec 6 host calculations were LDA, so any dopant work with SSSP needs the host redone in PBE too (never mix functionals).

## Re-creating the setup in a fresh container (about 10 minutes)

```bash
sudo apt-get update && sudo apt-get install -y calculix-ccx lammps gmsh python3-gmsh
# micromamba from conda-forge (github is blocked, so take the conda package)
curl -sL https://conda.anaconda.org/conda-forge/linux-64/micromamba-2.10.0-0.tar.bz2 | tar xj bin/micromamba && sudo cp bin/micromamba /usr/local/bin/
export MAMBA_ROOT_PREFIX=/opt/mamba
micromamba create -y -n fem   -c conda-forge python=3.12 fenics-dolfinx gmsh python-gmsh meshio pycalphad && /opt/mamba/envs/fem/bin/pip install ase
micromamba create -y -n neper -c conda-forge neper
micromamba create -y -n lmp   -c conda-forge lammps
micromamba create -y -n aster -c conda-forge code-aster
micromamba create -y -n qe    -c conda-forge qe
micromamba create -y -n ml    -c conda-forge python=3.11 && /opt/mamba/envs/ml/bin/pip install --index-url https://download.pytorch.org/whl/cpu torch && /opt/mamba/envs/ml/bin/pip install chgnet ase
curl -sL https://conda.anaconda.org/conda-forge/noarch/sssp-1.1.2-hd8ed1ab_0.tar.bz2 | tar xj share/sssp   # pseudos in share/sssp/{efficiency,precision}
```
Do not put everything in one conda env: neper, dolfinx and lammps conflict (gsl/zlib/numpy pins). Keep them separate.

## Gotchas found while testing

- LAMMPS PERI stores density in `rmass` and computes force per volume. Any wall/indenter stiffness must be divided by the particle volume (dx³), or the plate falls straight through the floor. See the comment in `demos/drop-peridynamics/drop_plate_peri.in`.
- The apt LAMMPS swallows error messages on MPI_ABORT. Run the conda `lmp` to see the error text.
- Streitz–Mintmire needs `coul/streitz ... wolf` + `fix qeq/slater` (apt build only; the conda build lacks the QEQ package).
- Code_Aster: run through `micromamba run -n aster run_aster job.export`. Example tests are in `/opt/mamba/envs/aster/etc/conda/test-files/code-aster/1/astest/`.
- Neper `-format inp` writes per-grain element sets (`poly1..N`), so each platelet or mortar region can get its own material in CalculiX or Code_Aster.

## Demos (in `demos/`, scripts in `scripts/`)

1. `drop-peridynamics/`: 30×30×2 mm monolithic alumina-like plate, corner-first, 5.42 m/s (1.5 m free fall), rigid floor, PMB peridynamics, 18,605 particles, 40 µs. Result: corner chip, 185 particles with >40 % bonds broken, plate rebounds. Image: `drop_damage.png`. Change `-var vdrop`, plate size, or swap in layers (`region` + per-type `pair_coeff`) to test a graded wall.
2. `md-streitz/`: alpha-Al2O3 4×4×1 cell relaxed with Streitz–Mintmire variable charge.
3. `neper-ccx/`: 60-platelet layered tessellation (nacre-like bricks) → tetra mesh → CalculiX compression (0.2 % strain, reaction 860 N on 1×1 mm).
4. `fenics-thermal/`: graded-wall thermal residual stress prototype (bilayer, ΔT = −400 K).
5. `calphad/`: Al–Mg and Al2O3–ZrO2 equilibria.
6. `qe-sssp/`: Cr, Ce, Nd SCF with SSSP.
7. `chgnet/`: Al2O3, MgO, MgAl2O4 relaxations.

## Which real lab tests each tool would mirror

| Real test / standard | What it checks | Simulation that mirrors it |
|---|---|---|
| MIL-STD-810H Method 516.8, Procedure IV (transit drop: 26 drops from 122 cm onto plywood over concrete, for items under 45 kg) | Survives repeated drops on faces, edges, corners | LAMMPS PERI drop (as in demo 1), OpenRadioss/Code_Aster explicit for the full device |
| IEC 60068-2-31 (free fall, repeated free fall / tumble) | Consumer-device drop and tumble | Same as above, many orientations |
| IEC 60068-2-27 (shock) | Half-sine shock pulses | CalculiX / Code_Aster transient dynamics |
| Phone-maker style drops onto sandpaper/asphalt (e.g. 180-grit) | Sharp-contact damage on the skin | PERI with a rough rigid floor (indenter grid) |
| Steel ball drop on the panel | Point impact on the skin | LAMMPS `fix indent` sphere on a PERI plate |
| Edge chipping test (Quinn-style edge chip, scratch/indenter near an edge) | Chip resistance of edges and corners | PERI or Code_Aster with damage near a corner |
| ASTM C1421 (fracture toughness), ASTM C1161 (flexural strength), ASTM C1499 (ring-on-ring biaxial) | Ceramic skin strength and toughness | CalculiX / Code_Aster static FE; FEniCSx phase-field fracture |
| ASTM C1327 Vickers hardness, ISO 14577 nanoindentation | Hardness, modulus of each layer | LAMMPS MD nanoindentation (Streitz/SMTBQ/ReaxFF/CHGNet) |
| XRD sin²ψ residual stress (ASTM E915 / E2860), hole drilling (ASTM E837) | Skin compression from thermal mismatch | FEniCSx graded-wall cool-down (demo 4) |
| ASTM C1525 (thermal shock) | Cracking from fast temperature change | FEniCSx transient thermo-elastic |
| ASTM C1259 (impulse excitation modulus) | Elastic constants per layer | QE/CHGNet elastic constants, MD |
| DSC + XRD phase ID | Reaction products (spinel at the Mg/Al2O3 interface, ZrO2 phases) | pycalphad + DFT formation energies |
