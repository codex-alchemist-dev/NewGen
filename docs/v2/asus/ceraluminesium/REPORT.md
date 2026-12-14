# Ceraluminesium: computational sketch of the host and the 1.0 dopant list

Source page: `ASUS/Ceralumenesium/index.html` in codex-alchemist-dev/NewGen (the "Ceraluminesium Sapphire FGM" spec sheet). Nothing in the repo was edited.
Status: host structure and gap computed (LDA, see caveats). Four of the seven page dopants could not be tested (no pseudopotentials in the container). Two dopant pairs were computed and both come out energetically uphill. Nothing here confirms the page's emission claims.

## 1. What the page claims (extracted)

- Host: α-Al2O3 (corundum, R-3c), Mohs 9, FGM stack L0 (Al buffer) to L5 (doped α-Al2O3), total wall ~1.65 mm, weighted density ~2.43 g/cm3.
- Dopant library (L5, 0.05–2 mol%): Cr3+ (isovalent), Ti4+/Fe2+ charge pair (sapphire blue, IVCT ~580 nm), Ce3+ (UV, 420–540 nm emission), Nd3+ (NIR ~1064 nm, "smoky violet"), Eu3+/Eu2+ (red 612 nm / afterglow), Ni2+ (aliovalent, needs V_O; Ti co-dope suggested), Pr3+ (green ~530 nm). A "Mn n+" entry is a placeholder in the table.

## 2. Methods

- Code: Quantum ESPRESSO 6.7 (pw.x, projwfc.x), built from the Ubuntu source package. Structures and inputs built with ASE 3.30. The apt binary aborts on any UPF read (glibc `_FORTIFY_SOURCE` check in snprintf). Rebuilt with `-U_FORTIFY_SOURCE -cpp -fallow-argument-mismatch`, OpenMP, no MPI (the OpenMPI in the container conflicts with QE 6.7 Fortran modules). Build flags: `scripts/qe-make.inc`.
- Pseudopotentials (only the ones shipped in /usr/share/espresso/pseudo): Al.pz-vbc (LDA, 3 e), O.pz-kjpaw (LDA, 6 e), Ti.pz-sp-van_ak (LDA, 12 e), Fe.pz-nd-rrkjus (LDA, 8 e), Ni.pz-nd-rrkjus (LDA, 10 e), Mg.pz-n-vbc. Cr has only Cr.pbe-spn-kjpaw_psl.1.0.0 (PBE), which cannot be mixed with the LDA set (QE aborts: "conflicting values for icorr").
- Functional: LDA (PZ) throughout. No PBE Al pseudo is in the container, so a consistent PBE run was not possible.
- Host: alpha-Al2O3 primitive rhombohedral cell (10 atoms), built from experimental a=4.759 Å, c=12.991 Å (hexagonal setting). vc-relax with BFGS, 4x4x4 k mesh, smearing none (fixed occupations, insulator).
- Supercell: 2x2x1 of the 30-atom hexagonal cell = Al48O72 (120 atoms), 940.2 Å^3, Gamma only, ecut 60 Ry / ecutrho 480 Ry, Marzari-Vanderbilt smearing 0.01 Ry, conv 1e-7. Built from the 80-Ry relaxed host. Dopant sites: the Al closest to the cell centre (site 96) and its nearest Al neighbour (site 97, 2.585 Å) for pairs.
- Substitution energies: oxide-referenced reactions (see §5).
- Band gap: Gamma-point eigenvalues for the supercells; band path (rhombohedral, 80 points) and a 6x6x6 NSCF for the host.

## 3. Raw results: host

| Quantity | Computed (LDA, 80 Ry) | Experiment / reference | Note |
|---|---|---|---|
| Hex a | 4.630 Å | 4.759 Å | -2.7% |
| Hex c | 12.663 Å | 12.991 Å | -2.5% |
| Volume, Al4O6 (10 atoms) | 78.35 Å^3 | ~84.97 Å^3 | -7.8%, LDA overbinding |
| Density | 4.32 g/cm3 | 3.99 g/cm3 | from computed volume |
| Pressure at 80-Ry relaxed cell | +0.06 kbar | 0 | converged |
| Band gap, Gamma (direct), 80 Ry relaxed | 7.31 eV | ~8.8 eV (indirect) | LDA underestimate |
| Band gap, experimental geometry, 4x4x4 mesh | 6.27 eV | ~8.8 eV | |
| Band-path minimum gap | 7.307 eV | | same as Gamma |
| VBM / CBM (Gamma, 80 Ry) | 8.399 / 15.706 eV | | |
| VB top character (projwfc, 6x6x6) | O-2p ~94%, Al-3p ~4% | | |
| CB bottom character (window 15.7–18.7 eV) | Al-3p ~41%, Al-3s ~22%, O-2s ~26% | | approximate weights |

Cutoff convergence of the host (4x4x4 k mesh, 80-Ry relaxed cell, SCF):

| ecut (Ry) | Total energy (Ry, 10 atoms) | Pressure (kbar) |
|---|---|---|
| 50 | -262.64322621 | -1.34 |
| 80 | -262.64708032 | +3.33 |
| 100 | -262.64757937 | +3.68 |

50 Ry is not converged (3.9 mRy/cell change to 80 Ry). 80 Ry → 100 Ry changes 0.5 mRy/cell (6.8 meV). The vc-relax at 50 Ry was therefore redone at 80 Ry (P = 0.06 kbar at the end).

## 4. Raw results: spin moments and elemental references (60 Ry, exp lattices, Gamma only)

| System | Energy (Ry) | Moment (μB) | Note |
|---|---|---|---|
| Al fcc, 1 atom | -4.18891758 | 0 | |
| Ti hcp, 2 atoms | -233.24794743 | 0 | per atom -116.62397372 |
| Fe bcc, 1 atom | -55.56036006 | 2.30 | LDA, expt ~2.2 |
| Ni fcc, 1 atom | -85.71934120 | 0.73 | LDA, expt ~0.6 |
| Cr bcc, 1 atom (PBE pseudo) | -248.21707418 | 0 | FM start collapsed |

## 5. Raw results: dopant supercells (2x2x1, Al48O72, 60 Ry)

| Run | Composition | Energy (Ry) | Moment (μB) | Converged |
|---|---|---|---|---|
| sc_undoped | Al48O72 | -3151.72565616 | 0 | yes |
| sc_Fe3_site | Fe on Al site (Fe3+, isovalent) | -3202.56673366 | 5.00 | yes |
| sc_TiFe_pair | Ti + Fe on neighbour Al sites (Ti4+/Fe2+) | -3314.82872558 | 4.00 | yes (after clean rerun) |
| sc_NiTi_pair | Ni + Ti neighbours (Ni2+/Ti4+) | -3345.00085676 | 2.00 | yes |
| sc_Cr_site | Cr (Cr3+) | not computed | | PBE pseudo conflicts with the LDA set |
| Ce, Nd, Pr, Eu | | not computed | | no pseudopotentials in the container |

Oxide references (60 Ry): Al2O3 f.u. -131.323242 Ry (from the 80-Ry relaxed geometry); TiO2 rutile f.u. -198.445774 Ry (vc-relaxed; 60.26 Å^3 per 2 f.u., expt 62.4); FeO rock-salt FM f.u. -96.247285 Ry (4 μB, unrelaxed a=4.33 Å); NiO rock-salt FM f.u. -126.340455 Ry (2 μB, unrelaxed a=4.18 Å).

Gap states (Kohn-Sham eigenvalues, Gamma, eV; host VBM 8.40, CBM 15.71):

- Ti–Fe pair: occupied Fe-d majority at 9.98 (×2), 10.47, 12.45 (×2); minority occupied 12.65. Empty Ti-d at 12.76 (×2, minority), 13.27 (×2) and 13.47 (majority). Smallest spin-allowed KS separation: 0.82 eV (12.45 → 13.27); minority channel 0.11 eV (12.65 → 12.76).
- Ni–Ti pair: occupied Ni-d majority 10.16, 10.23 (×2), 11.70 (×2); minority 11.03 (×2), 11.08. Empty Ti-d 12.64–12.77. Spin-allowed separation 0.96 eV (11.70 → 12.66).
- Fe3+ (isovalent): occupied majority d 8.4–11.0 eV (top 10.98 ×2); empty minority d 11.35–13.86. KS d–d separation 0.37 eV.

Substitution (reaction) energies, oxide referenced:
- Ti/Fe pair: sc_undoped + TiO2 + FeO → sc_TiFe + Al2O3. ΔE = +3.63 eV per pair, +1.81 eV per dopant atom.
- Ni/Ti pair: sc_undoped + TiO2 + NiO → sc_NiTi + Al2O3. ΔE = +2.56 eV per pair, +1.28 eV per dopant atom.
- Fe3+ and Cr3+ isovalent substitutions were not referenced to Fe2O3 / Cr2O3 (not run).
- Elemental-reference version (for information only): Ti/Fe pair +9.6 eV. This ignores the oxygen and is not meaningful.

## 6. Experiments tried and what they showed

1. Cutoff test 50/80/100 Ry: 50 Ry is not converged (§3). Fixed by 80 Ry.
2. vc-relax at 50 Ry, then again at 80 Ry: the 80-Ry geometry is the one used.
3. Gap at relaxed vs experimental geometry: 7.3 vs 6.3 eV. The overbinding matters for the gap, so the host gap is not a clean number.
4. Single-atom Ti test (an isolated atom with fixed occupations) did not converge. Expected; it is a bad test, not a physics result.
5. Cr with the only pseudo available (PBE) fails in the LDA run. Not fixable without a PBE Al/O set.
6. Two job queues overlapped for a while and corrupted the first Ti–Fe output. Caught, the queues were killed, and the Ti–Fe run was redone cleanly. The reported Ti–Fe numbers are from the clean run.

## 7. Problems found

1. The container has no lanthanide pseudopotentials (Ce, Nd, Pr, Eu). Four of the seven page dopants are untested. These are the luminescent ones, so the page's emission claims are not checked at all.
2. Cr only has a PBE pseudo, incompatible with the LDA set. Cr3+ (the isovalent, "freely miscible" dopant) is untested.
3. LDA overbinds the host by 7.8% in volume and underestimates the gap (7.3 vs ~8.8 eV).
4. The charge-paired dopants (Ti/Fe, Ni/Ti) have positive substitution energies in this reference set (+1.8 and +1.3 eV per dopant atom). That suggests they do not form a stable solid solution in α-Al2O3 with their oxides at 0 K, without entropy or an oxygen chemical potential. The reference set is crude (FM, unrelaxed FeO and NiO), so the sign is more trustworthy than the value. The page's statement that they are stable and non-separating is not supported by these numbers.
5. The Ti–Fe IVCT (page: ~580 nm, 2.14 eV) is not reproduced. The KS separation is 0.1–0.8 eV. KS eigenvalue differences are not optical energies, so this shows nothing either way beyond "not reproduced at the level of KS".
6. Ni "V_O compensation" was not tested. A neutral Ni–Ti pair was tested instead, which is the page's own co-doping remedy.
7. The page lists a "Mn n+" dopant with no chemistry. Not tested.

## 8. Final composition settled on

- Host: α-Al2O3 (corundum, R-3c). Settled. Structure, moment and gap computed at LDA, 80 Ry, with the volume error stated.
- Dopants: none of the page's charge-paired dopants is supported by this study. Ti/Fe and Ni/Ti are endothermic in the reference set. Cr3+ is the only isovalent candidate that the page and the literature favour, and it is NOT tested here (blocked by the pseudopotential set). So the composition I would take forward is α-Al2O3 + Cr3+ (isovalent), flagged as untested.
- Not settled: any luminescent lanthanide dopant (needs pseudopotentials).

## 9. Claim classification

| Claim (page) | Status | Basis |
|---|---|---|
| α-Al2O3 corundum host | Computed | structure and gap, LDA |
| Mohs 9 | Not computed | literature property of corundum |
| Layer densities / ~2.43 g/cm3 / 10% lighter than 2.70 | Checked (arithmetic) | thickness-weighted average 2.436 g/cm3; 0.902 × 2.70 |
| Cermet Hi density 3.5 | Arithmetic check, minor mismatch | 0.3×2.70+0.7×3.99 = 3.60 |
| Al-buffer L0 "prevents Mg+Al2O3 reaction" | Speculative | not computed |
| Band gap / sapphire optics | Computed (LDA) + estimated (scissor +1.5 eV to ~8.8 eV, estimate) | |
| Ti/Fe charge pair, Fe2+ | Consistent with computed 4.00 μB, but endothermic | computed reaction energy |
| Ti/Fe IVCT ~580 nm (sapphire blue) | Not reproduced | KS separation only |
| Ni2+ with Ti co-dope removes V_O | Partly tested (neutral Ni/Ti pair), positive energy | computed |
| Cr3+ isovalent, freely miscible | Not tested | pseudo blocked |
| Ce3+ 420–540 nm emission | Not tested | no pseudopotential |
| Nd3+ 1064 nm / laser gain | Not tested; laser claim speculative | |
| Eu3+ 612 nm, Eu2+ afterglow | Not tested; afterglow requires trap/co-dopant (speculative) | |
| Pr3+ 530 nm green | Not tested | |
| Ce3+ radius 1.01 Å vs Al3+ 0.535 Å | Literature radii, checked | |

## 10. Files

- `inputs/` all pw.x inputs and the projwfc input. `outputs/` all pw.x outputs and PDOS files. `structures/` xyz files. `scripts/` generators, parsers, queue scripts, and `qe-make.inc`.
- Ceraluminesium host: `inputs/host_vcrelax80.in`, `outputs/host_vcrelax80.out`.
- Supercells: `inputs/sc_*.in`, `outputs/sc_*.out` (sc_Cr_site.out is the failed PBE run).
