/*
 * REJECTED (Francis, Dec 18 2026): every V2 proposal in this draft header is rejected
 * for now. Only the 8 KB Material LUT (128 x 16 bands, 32 custom slots) is his decision.
 *
 * acx_v13.h  -  AcoustX v1.3 DRAFT additions, consolidated (Sonoral/AcoustX V2 round 10)
 * Status: PROPOSED. Francis decides. Not a shipping header.
 *
 * Rules kept from V1:
 *  - One binary, one header pair (listener.h native, compat.h shim). This file is the
 *    v1.3 delta that listener.h would absorb; every V1 call stays valid and unchanged.
 *  - "Feature-uniform · quantity-scaled": every tier exposes the same features. Titles
 *    read QUANTITIES per device. Capability bits below describe the IMPLEMENTATION
 *    (v1.2 vs v1.3 via the X21 loader), never the tier: a conformant v1.3
 *    implementation sets all of ACX_CAP_V13_ALL on every tier.
 *  - No "AcoustX off" (X7): no call here disables tracing; HWTD gates power.
 *  - SoRT never arbitrates the audio block: all deadline behaviour is reported, not chosen.
 *
 * Item map: X1-X31 see software/acoustx-driver.md; X32-X38 software/heights.md (Dec 18).
 * Scope (Francis, Dec 18): AcoustX = Intel's driver/API (source published), Sonoral = open-source
 * model, SoRT = hardware. This header carries NO hardware values; every quantity is reported
 * by the implementation and set by SoRT.
 */
#ifndef ACX_V13_H
#define ACX_V13_H
#include <stddef.h>
#include <stdint.h>
#include <stdbool.h>

#define ACX_VERSION_1_3  0x00010003u

/* ---------- opaque handles (V1 types, repeated so this draft compiles alone) ---------- */
typedef struct acxScene_T      acxScene;
typedef struct acxListener_T   acxListener;
typedef struct acxHrtfProfile_T *acxHrtfProfile;           /* X17 opaque */
typedef struct acxImpl_T       acxImpl;                     /* X21 */
typedef int32_t acxResult;                                  /* 0 = ACX_OK */
#define ACX_OK 0

/* ---------- X14 / X21: implementation capability bits (constant across tiers) ---------- */
enum {
    ACX_CAP_LATENCY_MODE    = 1u << 0,  /* X9  */
    ACX_CAP_LATE_POSE       = 1u << 1,  /* X10, X20 */
    ACX_CAP_TIER_INVARIANT  = 1u << 2,  /* X11, X19, X27 */
    ACX_CAP_CUSTOM_MATERIAL = 1u << 3,  /* X12 */
    ACX_CAP_CODEC_MPEGH     = 1u << 4,  /* X13, X18 */
    ACX_CAP_ENERGY_STATS    = 1u << 5,  /* X16 */
    ACX_CAP_HRTF_SOFA       = 1u << 6,  /* X17 (openness: Francis) */
    ACX_CAP_IR_READBACK     = 1u << 7,  /* X19 CTS */
    ACX_CAP_ZONE_HINTS      = 1u << 8,  /* X25 */
    ACX_CAP_OCCLUSION_BATCH = 1u << 9,  /* X26 */
    ACX_CAP_ZONE_STREAMING  = 1u << 10, /* X28 */
    ACX_CAP_TRANSMISSION    = 1u << 11, /* X4 */
    ACX_CAP_V13_ALL         = (1u << 12) - 1
};

/* ---------- X1 / X14: device quantities (scale by tier) + fixed feature values ---------- */
typedef struct acxDeviceCaps {
    uint32_t version;                 /* ACX_VERSION_1_3 */
    uint32_t implCaps;                /* ACX_CAP_* ; all set on any v1.3 conformant impl */
    /* features: identical on every tier */
    uint32_t hoaOrder;                /* 7 */
    uint32_t diffractionOrderMax;     /* 3 */
    uint32_t tapsPerListener;         /* 8192 */
    uint32_t tapFractionBits;         /* 6 -> 1/64 sample */
    /* quantities: scale by tier */
    uint32_t dies;                    /* reported */
    uint32_t pathsPerBlock;           /* reported by the implementation; value set by SoRT */
    uint32_t sourcesMax;              /* reported; value set by SoRT */
    uint32_t listenerSlots;           /* reported; value set by SoRT / Klangkerne */
    uint64_t diffractionEvalsPerSec;  /* reported; value set by SoRT */
    uint32_t residentStoreBytes;      /* X28: reported; value set by SoRT (no ZAM/Kache assumed) */
    uint32_t pathsPerBlockLowestTier; /* X27: what ACX_BUDGET_TIER_LOWEST resolves to (value set by SoRT) */
} acxDeviceCaps;
acxResult acxDeviceGetCaps(acxDeviceCaps *out);                              /* X1 */

/* ---------- X21: loader enumeration ---------- */
typedef struct acxImplInfo { char vendor[32]; char name[32]; uint32_t version; uint32_t implCaps; bool conformant; } acxImplInfo;
acxResult acxDeviceEnumerate(uint32_t *count, acxImplInfo *infos);          /* X21 */
acxResult acxDeviceSelect(uint32_t index);                                   /* X21 */

/* ---------- X9 latency mode, X2 block ---------- */
typedef enum acxLatencyMode { ACX_LATENCY_DEADLINE = 0, ACX_LATENCY_RACE = 1 } acxLatencyMode;

/* ---------- listener (V1 fields + v1.3 fields) ---------- */
typedef struct acxListenerDesc {
    float          headRadiusM;       /* V1 */
    acxHrtfProfile hrtfProfile;       /* V1 device default, or X17 import */
    uint32_t       blockSamples;      /* X2: 128 default, 64 opt-in */
    acxLatencyMode latencyMode;       /* X9: DEADLINE default */
} acxListenerDesc;
#define ACX_HRTF_DEVICE_DEFAULT ((acxHrtfProfile)0)
acxListener *acxListenerCreate(acxScene *s, const acxListenerDesc *d);      /* V1, X6 */

/* X10 / X20: late pose; implementation applies the pose PREDICTED for ear time */
acxResult acxListenerSetPoseEx(acxListener *l, const float pos[3], const float quat[4],
                               uint64_t timestampNs, const float angVelRadS[3]);

/* X17: SOFA (AES69) personal HRTF -> opaque handle */
acxResult acxHrtfProfileImport(const void *sofa, size_t bytes, acxHrtfProfile *out);

/* ---------- scene ---------- */
typedef enum acxInvariantBudget {
    ACX_BUDGET_NONE = 0,              /* default: use the whole tier */
    ACX_BUDGET_TIER_LOWEST = 1        /* X27 (replaces round-2 ACX_BUDGET_TIER_C) */
} acxInvariantBudget;
typedef struct acxSceneDesc {
    uint32_t           flags;           /* V1 ACX_SCENE_FROM_TLAS etc. */
    acxInvariantBudget invariantBudget; /* X11: bit-exact IR on every tier */
    uint64_t           seed;            /* X11: ray generator seed in invariant mode */
} acxSceneDesc;

/* X3: commit status (reported, never arbitrated) */
typedef enum acxCommitStatus { ACX_COMMIT_ON_TIME = 0, ACX_COMMIT_LATE_HOLD = 1 } acxCommitStatus;
acxCommitStatus acxSceneCommit(acxScene *s);                                 /* V1 + X3 */
acxResult acxSceneRefit(acxScene *s);                                        /* X5 */
bool      acxSceneNeedsBake(const acxScene *s);                              /* X5 */

/* X30: bake identity of the loaded .ablx (CTS logging; the tree is never rebuilt on load) */
typedef enum acxBuilder { ACX_BUILDER_MEDIAN = 0, ACX_BUILDER_SAH_BINNED16 = 1 } acxBuilder;
typedef struct acxBakeInfo {
    acxBuilder builder;          /* T7 = SAH_BINNED16; runtime re-bake regions use MEDIAN */
    uint32_t   leafMax;          /* 4 */
    uint64_t   bakeSeed;
    uint32_t   bakeToolVersion;
    uint8_t    blasSha256[32];   /* hash of the BLAS chunk as loaded */
    uint32_t   runtimeRebakedTris; /* triangles rebuilt since load (X5); 0 in a CTS run */
} acxBakeInfo;
acxResult acxSceneGetBakeInfo(const acxScene *s, acxBakeInfo *out);

/* X19: IR readback for CTS (determinism point 1) */
acxResult acxSceneReadbackIR(acxScene *s, acxListener *l, void *dst, size_t bytes, size_t *written);

/* ---------- materials: X4 transmission, X12 custom slots ---------- */
#define ACX_BANDS 8                        /* octave bands, 125 Hz - 16 kHz: records (zone hints, occlusion) fold half-octave pairs */
#define ACX_MATERIAL_BANDS 16              /* half-octave bands, ~50 Hz - 16 kHz: materials and the IR (8 KB LUT, SoRT round 10) */
typedef struct acxMaterialDesc {
    float absorption[ACX_MATERIAL_BANDS];
    float scattering[ACX_MATERIAL_BANDS];  /* per band (V2) */
    float transmissionDb[ACX_MATERIAL_BANDS]; /* X4 */
} acxMaterialDesc;
/* 128-entry table (8 KB, Francis Dec 18): 0..85 library (foliage types incl.), 86 portal, 87..94 shared door tau
 * levels, 95 spare, 96..127 title-custom. Numbering is the API's view; SoRT owns the LUT layout. */
#define ACX_MATERIAL_LIBRARY_COUNT 86
#define ACX_MATERIAL_ENTRIES 128
#define ACX_MATERIAL_CUSTOM_FIRST 96
#define ACX_MATERIAL_CUSTOM_COUNT 32
acxResult acxMaterialRegisterCustom(acxScene *s, uint32_t slot, const acxMaterialDesc *d); /* X12 */

/* ---------- X13 / X18: codec bridge ---------- */
typedef enum acxCodec { ACX_CODEC_ATMOS = 0, ACX_CODEC_DTSX = 1, ACX_CODEC_MPEGH = 2 } acxCodec;
typedef struct acxCodecBridgeDesc {
    acxCodec codec;
    uint32_t maxObjects;      /* 0 = codec's own limit; bridge emits up to 128 and clusters (SoRT S6) */
    uint32_t mpeghLevel;      /* MPEG-H / 360RA level when codec == MPEGH */
} acxCodecBridgeDesc;
acxResult acxCodecBridgeOpen(acxScene *s, const acxCodecBridgeDesc *d);

/* ---------- X25 zones + X28 streaming ---------- */
typedef struct acxZoneDesc {
    float    bounds[6];               /* AABB min xyz, max xyz (m) */
    float    volumeM3;
    float    rt60PriorS[ACX_BANDS];   /* title's prior, blended with traced RT60 */
    float    levelPriorDb[ACX_BANDS];
} acxZoneDesc;
acxResult acxZoneCreate(acxScene *s, const acxZoneDesc *d, uint32_t *zoneId);   /* X25 */
acxResult acxZonePortal(acxScene *s, uint32_t zoneA, uint32_t zoneB, float areaM2, const float centre[3]); /* X25 */

typedef struct acxZoneHint {          /* X25: 32 B per zone per block */
    uint16_t rt60Ms[ACX_BANDS];
    int16_t  levelCentiDb[ACX_BANDS];
} acxZoneHint;

typedef struct acxZoneStreamDesc {    /* X28 */
    uint32_t residentBudgetBytes;     /* 0 = whole store */
    float    horizonMs;               /* ranking look-ahead, default 250 */
    uint32_t pinnedZoneCount;
    const uint32_t *pinnedZones;
} acxZoneStreamDesc;
acxResult acxSceneSetZoneStreaming(acxScene *s, const acxZoneStreamDesc *d);   /* X28 */
acxResult acxZonePin(acxScene *s, uint32_t zoneId, bool pinned);               /* X28 */

/* X29: source -> zone membership (16-bit id), sent once and again on change.
 * Klangkerne routes each far zone's sources into that zone's Horizon feed;
 * SoRT carries no audio. Default: the implementation infers it from the source position. */
#define ACX_ZONE_AUTO 0xFFFFu

/* X31: doors and destruction as portal toggles (SoRT round 7 R1/R2). The bake tool cuts
 * doorways and destructible regions into portal quads; the title only sets openness.
 * Door: openness = angle / 90 deg mapped through the bake's 8-entry tau(angle) table.
 * Destruction: 0 while intact, 1 when broken; lands in the next block, no rebuild. */
acxResult acxPortalSetOpenness(acxScene *s, uint32_t portalId, float openness01);  /* X31 */
acxResult acxSourceSetZone(acxScene *s, uint32_t sourceId, uint16_t zoneId);   /* X29 */

/* ---------- X26: occlusion, batched per block (20 B per source) ---------- */
typedef struct acxOcclusionRecord {
    uint16_t gainQ15[ACX_BANDS];      /* per-band occlusion/transmission gain */
    uint16_t diffractedPaths;
    uint16_t audibleFractionQ16;
} acxOcclusionRecord;
typedef void (*acxOcclusionFn)(void *user, uint64_t blockIndex,
                               const acxOcclusionRecord *records, uint32_t sourceCount);
acxResult acxSceneSetOcclusionCallback(acxScene *s, acxOcclusionFn fn, void *user);

/* ---------- X3 / X16: stats (HWTD telemetry, zero hardware cost) ---------- */
typedef struct acxDeviceStats {
    uint64_t blocksMet, blocksMissed;   /* X3 */
    float    energyPerBlockUJ;          /* X16 */
    float    avgPowerMw;                /* X16 */
    uint64_t zoneSwaps;                 /* X28 */
    float    horizonTailEnergyShare;    /* X28: share of IR energy from Horizon Tail */
} acxDeviceStats;
acxResult acxDeviceGetStats(acxDeviceStats *out);


/* ======================= Dec 18 big-idea round (software/heights.md) ======================= */

/* X32 (H2): capture and replay. Loader layer; absent unless enabled. */
acxResult acxCaptureBegin(acxScene *s, const char *path, uint32_t maxBlocks);
acxResult acxCaptureEnd(acxScene *s);
acxResult acxReplayOpen(const char *path, acxScene **outScene);   /* bit-exact in invariant mode */

/* X33 (H3): validation is a loader layer (ACX_LAYERS=validation); no call here by design. */

/* X34 (H4): acx-portable ICD reports itself through acxImplInfo (X21); no new call. */

/* X35 (H5): arrival records, 8 B per source per block, same block as the IR. */
typedef enum acxPathType { ACX_PATH_DIRECT = 0, ACX_PATH_REFLECTED = 1,
                           ACX_PATH_DIFFRACTED = 2, ACX_PATH_TRANSMITTED = 3 } acxPathType;
typedef struct acxArrivalRecord {
    int16_t  azimuthCentiDeg;     /* first audible arrival, listener frame */
    int16_t  elevationCentiDeg;
    uint8_t  pathType;            /* acxPathType */
    uint8_t  order;               /* reflections + diffractions on that path */
    int16_t  levelCentiDb;
} acxArrivalRecord;
typedef void (*acxArrivalFn)(void *user, uint64_t blockIndex, const acxListener *l,
                             const acxArrivalRecord *records, uint32_t sourceCount);
acxResult acxSceneSetArrivalCallback(acxScene *s, acxArrivalFn fn, void *user);

/* X36 (H6): Fair Hearing profile = invariant budget + fixed HRTF + identical records. */
#define ACX_SCENE_FAIR_HEARING 0x100u   /* acxSceneDesc.flags */

/* X37 (H1): Fit-from-Sweep, bake-time only (acx-ref differentiable mode). */
typedef struct acxFitInput { const float *rir; uint32_t samples; uint32_t sampleRate;
                             float srcPos[3]; float micPos[3]; } acxFitInput;
acxResult acxBakeFitMaterials(acxScene *s, const acxFitInput *rirs, uint32_t count,
                              uint32_t firstCustomSlot, acxMaterialDesc *outFitted);

/* X38 (H10): ear photos -> on-device fit -> SOFA delta over the base set -> X17 handle. */
acxResult acxHrtfFitFromEarPhotos(const void *leftJpeg, size_t leftBytes,
                                  const void *rightJpeg, size_t rightBytes, acxHrtfProfile *out);

/* ======================= Round 2 (software/round-2.md) ======================= */
#define ACX_ERROR_LAYER_ABSENT (-32)   /* X32 called without the capture layer loaded (off by default) */
/* X39: Turn-to-Look HRTF refinement, opt-in, on device; paused under ACX_SCENE_FAIR_HEARING. */
acxResult acxHrtfRefineEnable(acxListener *l, bool enable);
acxResult acxHrtfRefineHint(acxScene *s, uint32_t sourceId);   /* this source invites a look */

#endif /* ACX_V13_H */
