# Eventide V2 docs tree — DRAFT v2 (built from the real V1 inventory: v2-notes/EVENTIDE-INVENTORY.md)
Planning docs only; this is not the site URL structure.
Rules: shared content = files in the parent folder; standalone topics = files; every core/GPU architecture = a folder.

docs/v2/intel/
  graphics-driver/                     (own page, outside Eventide)
  eventide/
    eventide.md                        hub keynote: hero, Core Ultra 500 / Xeon 500 series, story order
    silicon/                           SILICON FOUNDATION
      04a.md  06e.md  14a-e.md  fiberoptic-veros.md
    packaging/
      foveros-2-photonic.md            (Lightmatter co-development)
      floorplan-x9.md                  (new V2 floorplan work)
    cpu/
      architecture/
        core-comparison.md             Thread Director analytics
        venusmont/   (SPE · 04A)  philosophy, density, pipeline, gen-on-gen, features
        solar-eclipse/ (UHP · 04A) philosophy, pipeline (4×2 decode), cache, class-1 dispatch, V8 HyperBOOST
        sunset-cove/ (DP · 04A)    philosophy, P-SMT, pipeline (4×4 decode, ROB), cache, workloads
        lunar-eclipse/ (UHE · 06E) philosophy, pipeline (3×3 decode), perf/W curve, cache, highlights
        darkmont/    (LPE · 06E · now Arctic Wolf; folder name kept)   always-on, workload map, pipeline + power states, context, features
      thread-director.md               (V1 Technology page)
      kache-kore.md                    (beats X3D, bLLC, 04A)
      affinity.md                      5 power modes
    gpu/
      architecture/
        elementalist/  (Xe5 · 04A)  xe5-core, xve, rtu5, xmx5, kachelraster, feingeometrie,
                                    multipliers (VRS 3.0, SFS, XeAVX-2048, XeAPO), raster compounding,
                                    memory hierarchy / GRF-L4, shader compilation
        druid/         (Xe4E · 06E) xe4e-core, xmx4e, rtu4, 06e, efficiency cross-ref, perf/W curve
        2d-kanvas/     (2DKR · 14A-E) why 2D silicon, scanline machine, power, API routing
      xess.md                          XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+
      arc-1000-lineup.md               tiers: E1080 → E310, D390/D380/D310
    tiles/                             TILE MOSAIC
      tile-mosaic.md                   shared overview
      hnpu.md  lpnpu.md  bionzxr.md  mfx.md  ipu.md  klangkerne.md  gna.md
      display.md  zam.md  killer-s1.md  io.md  psm.md
    audio/                             (V1 "Technology" pages)
      sonoral.md  acoustx.md
    families/
      families.md                      tiers overview
      core-500.md  core-i500.md  core-ultra-500.md  core-xeon-500.md  atom-500.md  atom-ultra-500.md
    skus/
      sku-system.md                    naming (L·tier·model·suffix), skus.json, spec engine, generator
      x9-599hkx.md                     flagship hand-built focus (Duo 18 chip)
