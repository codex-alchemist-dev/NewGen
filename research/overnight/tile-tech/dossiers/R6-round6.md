# Round 6: boldest credible versions of the top 10 (all PROPOSED; Francis decides)

1. **On-package regulator at 97%: resonant / hybrid switched-capacitor.**
   - Route: a 12–20 V → ~3 V resonant SC stage at ~98–99% on the package, then a 4:1 SC stage on-die using deep-trench / MIM capacitors (Intel lineage: FIVR, and Intel's MIM capacitors).
   - HotSpot puts B6c at **96.7 °C**, +2 K over board VRs (C28).
   - Precedent: hybrid-SC research converters (e.g. the Pilawa-Podgurski group) report mid-90s% for 48→1 V class, and resonant SC is used in data-centre 48 V.
2. **06E-M at 10× retention.** One requirement fixes both the 0.5 W floor and the refresh cliff: active-use refresh loss falls to 1/2/4/8% (C29).
   - Boldest stretch: 06E-M with no refresh during frames. Retention well past one frame, with refresh deferred to idle gaps (RAIDR/AVATAR-style retention-aware refresh). Needs per-row retention profiling at test.
3. **Zero-fJ ring tuning.** Athermal cladding + non-volatile trim + comb follow per bank; no ring heaters anywhere. B6c's in-bank gradients stay well under the ring linewidth (C30). Fabric tuning ≈ 0.06 fJ/bit.
4. **V8 Redline at 0.2 ms cycles** (C6: +1.4 K). The thermal limit almost disappears, so slot timing becomes a power-delivery problem. The 97% IVR (item 1) with per-tile fast steps is its partner: each slot switch is a ~50 A step on one bank's phase group (Crossplane Power).
5. **Tree Draft & Verify at width 64.** Costs 1.16× a decode step (C32), giving ~4.5–6× decode on the HNPU. LPNPU drafts and the GEMV lane serves leftovers.
6. **Dispatch Ledger absorbs ≥90%.** V1's <100 ns holds at 10× storm load (C33).
7. **Wave Lane to 500 Hz through ARD**, ~28 mW (C31). Wave acoustics then covers everything below where rays become accurate. With the Schroeder crossover (C7), every room gets the physically right method in each band.
8. **Event Overlay at 1,200 Hz.** ~1.5 ms click-to-feedback (C22 model, 1,200 Hz scan).
9. **Supersaver at ~0.27 W.** With 06E-M at 20× retention (C18), the X9 floor sits at ~0.27 W, about half of V1's 0.5 W. Every V1 number still holds, with margin.
10. **IPU eSRAM.** 1 GB of IGZO gain-cell tiers in 4 stacked tiers under the IPU (C1). Boldest: the same tier technology as Kache, so the IPU's model store and Kache's cold tier share one die design. Francis decides the reading of V1.
