# Round 280: freshness pass, rank 11, G1 (dual-frequency GNSS, batched via A2)

Research only. Last checked in r160 (second pass: Qualcomm X105 quad-frequency incl. L6, Jun 2026; BCM4778 area bound) and r234 (third pass).

## Search (Dec 16 2026)
- "dual-frequency L1 L5 GNSS laptop 2026 new GNSS chip announced December" (standard).
- Most relevant: **u-blox F11 platform** (CNX Software, 6 Jul 2026). UBX-F11270/F11170 are dual-band L1/L5 (GPS, Galileo E5a, BeiDou B2a, QZSS, NavIC); "LEAP" mode ~7 mW typical; a "Selective L5" feature switches between L1-only and L1/L5 because continuous dual-band costs more power; 1.0 m CEP with SBAS; the WL-CSP part is 2.39 x 2.39 mm. Targets wearables, trackers and other battery devices.
- Qualcomm's Jun 2026 quad-frequency post is the same X105 source r160 already used. Nothing newer than Jul 2026 found.

## Effect
- No re-score (confidence 0.9, rank 11).
- Supporting "based on" line for G1: Selective L5 is the same idea as G1's batching through A2 (dual-band only when needed), and ~7 mW shows the low-power floor a dedicated GNSS block can reach. The L6 band question for Francis is unchanged.

Sources: https://www.cnx-software.com/2026/07/06/u-blox-f11-low-power-dual-band-gnss-chips-and-modules-consume-just-7mw-in-leap-mode/ ; https://www.qualcomm.com/news/onq/2026/06/quad-frequency-gnss-location-accuracy
