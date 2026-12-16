# Killer S1, Klangkerne and GNA power vs real parts (reference only)

This is overnight research, not V2. Nothing here is a decision.

## V1 figures
- **Killer S1:**
  - "Power Draw (Idle) <50 mW", SONAR "<10 mW continuous".
  - Wi-Fi 7 up to 11.5 Gbps combined, BT 6.2, 5G Sub-6/mmWave on the same tile.
  - **No active power figure.**
- **Klangkerne:**
  - Peak combined 412 mW.
  - Raw mode 31 mW.
  - Idle leakage 1.8 mW.
  - A 2.67 ms real-time deadline per acoustic block.
- **GNA 5.0:** max active 45 mW (sustained audio processing); <1 mW always-on standby.

## Real references (web-checked)
- **Intel BE200 Wi-Fi 7:** Intel's adapter guide lists only regulatory transmit output: 20 dBm EIRP (100 mW) at 2.4 GHz, and 23 dBm (200 mW) at 5 and 6 GHz ([Intel BE200/202 information guide](https://cdrdv2-public.intel.com/872817/Intel%20WiFi%20Adapter%20Information%20Guide-BE-200-202-ww2626-Rev2.pdf)). **No module power figures are published.** Radiated power alone is 100–200 mW per active chain, so active module draw is necessarily higher.
- **Keyword spotting at the frontier:** an analog-front-end + BNN design reaches sub-mW measured on a GAP8 MCU, with ~0.92 µW estimated for an integrated chip at 2 classifications per second ([arXiv 2201.03386](https://arxiv.org/pdf/2201.03386)).
- **Cadence HiFi 1** is marketed as an ultra-low-energy DSP for always-on and earbud use ([Cadence white paper](https://www.cadence.com/en_US/home/resources/white-papers/hifi-1-an-ultra-low-energ-dsp-for-tws-bluetooth-headset-and-always-on-applications-wp.html)). It has no mW figure in the page title, and none was extracted tonight.

## Findings (reference only)
1. **Killer S1's idle <50 mW is plausible** for an associated Wi-Fi 7 + BT radio in low-power idle. **But V1 gives no active figure.** Radiated output alone is 100–200 mW per chain at Wi-Fi 7 limits, so an 11.5 Gbps multi-radio tile plus 5G modem will draw watts when active. This matters only on Atom, where the Killer tile sits inside a 2–3 W envelope and Atom Ultra has two of them. It is the same scaling gap as #49. No new question.
2. **GNA at 45 mW for sustained audio is generous, not tight,** against research keyword spotting (sub-mW measured, µW estimated). V1's GNA is a full audio-AI path (noise suppression and so on), not only wake-word, so 45 mW is believable. The <1 mW standby matches the frontier. **POWER-BUDGET's wake-on-voice spread** (LPE 0.5 W vs GNA 45 mW) still argues for GNA as the wake-word owner.
3. **Klangkerne's 31 mW raw / 412 mW peak** for real-time acoustic ray tracing is plausible for a dedicated 14A-E block. 412 mW is about 14% of Atom's 3 W envelope if run on a phone, so it is fine for bursts.
4. **SONAR at <10 mW continuous** sits between frontier KWS and a full radio. No issue.
