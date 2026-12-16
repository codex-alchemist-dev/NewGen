# Round 202: C3 second pass (photonic external I/O chiplet)

Rank 57, status E (extends V1 FiberOptic-VEROS / FOveros 2.0 photonic interconnect). Research only, proposed; Francis decides.

## V1 grep (Intel/Eventide, style/script stripped)
- "Foveros"/"FOveros" text on 120 pages, "FiberOptic-VEROS" on 108, "Lightmatter" on 109 (mostly SKU pages).
- No V1 page names co-packaged optics or an external optical I/O port. V1's photonics is on-package (tile-to-tile). C3 stays an extension: the same FOveros 2.0 photonic layer reaching off-package (Xeon socket links, dock fibre link).

## Fresh source
- Lightmatter Passage L200 (32 Tbps) / L200X (64 Tbps) 3D co-packaged optics, announced Mar 2025, availability stated for 2026 (BusinessWire, The Register). Lightmatter has since joined NVIDIA's NVLink Fusion ecosystem (Counterpoint), so its CPO targets third-party accelerators, consistent with C3's "partner chiplet" framing.
- No public shipping/volume confirmation for L200 found in this search (results are 2025 announcements). Treated as sampling/early availability (A).

## Verdict
- Unchanged: impact 3.6, reach 2.0 (r147), cost 5.0, confidence 0.7. Rank 57 holds.
- Trade-off kept up front: an off-package fibre port adds a laser/thermal budget at the package edge (B6c photonic zone is on the top edge, so it fits without moving locked blocks).
