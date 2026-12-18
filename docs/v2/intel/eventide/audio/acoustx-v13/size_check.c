#include "acx_v13.h"
_Static_assert(sizeof(acxZoneHint) == 32, "X25: 32 B per zone");
_Static_assert(sizeof(acxOcclusionRecord) == 20, "X26: 20 B per source");
_Static_assert(ACX_MATERIAL_CUSTOM_FIRST + ACX_MATERIAL_CUSTOM_COUNT == ACX_MATERIAL_ENTRIES, "8 KB LUT: 128 entries");
_Static_assert(ACX_MATERIAL_ENTRIES * ACX_MATERIAL_BANDS * 32 / 8 == 8192, "8 KB LUT");
_Static_assert(sizeof(acxArrivalRecord) == 8, "X35: 8 B per source");
int main(void) { return 0; }
