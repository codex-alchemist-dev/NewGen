# Media, camera and IPU numbers vs the SKU sheets (V1, main e240fba)

Research only, not V2. Sources: overview IPU card (`verbatim/Overview.txt` L1116–L1131), 14A-E node card (L79–L94), BionzXR card (L1070–L1103), family cards (L1395–L1488), generator TIER_TABLE (`ipuMp`, `bionz`, `mfxCores`) and comments (L95–L103). These are already logged and not repeated: L18 (MFX −35% wording), DM-3 (BionzXR 42 vs 54 mm² drawn), families.md Atom (d) (family page lists BionzXR on Atom, but the overview and model have none).

## Ladders (generator)

| Line | IPU MP by tier (3/5/7/9) | BionzXR cores | MFX cores |
|---|---|---|---|
| Core 500 (C) | none (no IPU) | 0 | standard |
| Core i500 (I) | 32 / 48 / 64 / 64 | 0 | standard |
| Core Ultra 500 (U) | 64 / 96 / 128 / 160 | 2 / 3 / 4 / 4 | standard |
| Core Xeon 500 (X7, X9) | 201 / 201 | 8 / 8 | standard |
| Atom 500 (A) | 48 / 64 / 96 / 128 | 0 | 2 ("visibly smaller MFX tile") |
| Atom Ultra 500 (P) | 64 / 96 / 128 / 160 | 1 / 1 / 1 / 1 | 2 |

These match the overview: "Up to 201 MP" is the Xeon value, the BionzXR card's "8× BionzXR cores" is the Xeon value, Core Ultra is "BionzXR (up to 4 cores)", and Atom Ultra is "Single BionzXR core (tiny) + QuickSync MFX".

## Findings

- **MD-1 (Low).** The IPU card says the ISP pipeline runs "with LPNPU co-processing for real-time scene classification" ("AI Co-processing: LPNPU real-time scene AI"). Core i500 has an IPU (32–64 MP) but no LPNPU (the NPUs are disabled). This is the same pattern as TD-5 (LPNPU co-pilot on a line without one).
- **MD-2 (Low, extends DI-3).** The IPU card says Thunderbolt 5 twice ("via USB-C and Thunderbolt 5", "Sony USB-C / TB5 native"). The I/O tile and every SKU say Thunderbolt 6, and the X9 SKU's IPU row says "native USB-C / Thunderbolt sensor ingestion" with no version.
- **MD-3 (Low).** The 14A-E node card lists "Wake-on-Voice" among the 14A-E tiles. The LPNPU, which V1 elsewhere describes as doing wake-on-voice ("monitoring ambient audio for wake-on-voice"), is on 06E. This could be a 14A-E audio front end (SmartSound is listed next to it) feeding the 06E LPNPU, which reconciles if V1 means the always-on mic path. It's recorded as a reading, not an error.
- **MD-4 (data).** The flagship phone (P9, 160 MP) and the Core Ultra flagship (U9, 160 MP) share the same IPU ceiling. Phones get 2 MFX cores against the laptops' standard MFX, and Atom Ultra's single BionzXR core is the only phone media upgrade. This matches the generator comment: "a phone camera doesn't need Core Ultra/Xeon's multi-core BionzXR block".
