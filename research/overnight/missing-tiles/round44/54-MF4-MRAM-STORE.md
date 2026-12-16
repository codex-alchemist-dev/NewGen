# Round 44: the MRAM store that MF4 (RMA black box) needs

Research only, not V2. Everything is **proposed**; Francis decides. Script: `mf4_store.py` / `.out`. Record sizes and rates are assumptions (A).
Round 42 found that MF4 is the only top-5 item with a proposal parent: it stores its records in C7 MRAM inside the PSM. This round sizes that store.

## Real-world anchors (G)
- TSMC 16 nm FinFET eMRAM (NXP automotive): "one-million cycle endurance" and "20-year data retention at 150°C" ([NXP](https://www.nxp.com/company/about-nxp/newsroom/NW-NXP-AND-TSMC-DELIVER-FIRST16NM-FINFET-MRAM)).
- TSMC 22 nm 32 Mb eMRAM (ISSCC 2020): 0.0456 µm² bitcell, "1M cycle endurance for 1Mb data", "10 years data retention at 150C" ([SemiWiki](https://semiwiki.com/semiconductor-manufacturers/tsmc/283868-tsmc-32mb-embedded-stt-mram-at-isscc2020/)).
- V1's Tj max is 105 °C, well under the 150 °C retention rating.

## Findings
1. **Store it unsigned, inside the PSM; sign when it is read out.** Signing every hourly batch with ML-DSA-87 (4,627 B per signature) makes the signatures ~96 % of the bytes written, so a 256 KB ring holds only ~2 days. The store sits inside the PSM's trust boundary, so the PSM can sign the whole record once, when CSME reads it out over V1's out-of-band channel. Then a normal day writes ~2.3 KB, and a 256 KB ring holds **~111 days** with **~33 writes per cell in 10 years**.
2. **Error storms need coalescing.** An unthrottled 1,000 corrected errors/s would wrap a 256 KB ring every 2 s and wear it out in ~24 days. The fix is the one Linux already uses for corrected errors (A): keep the first and last 16 records, and count the rest per source. The counters live in PSM SRAM and are flushed to MRAM every 60 s into 16 rotating slots. Even a storm that never stopped for 10 years would use 33 % of the 1M-cycle endurance.
3. **Heavy days coalesce the same way.** 2,000 corrected errors a day would otherwise fill the ring in about a day. With per-source counters the ring keeps the last records plus full counts, which is what RMA triage needs.
4. **Size.** 256 KB is ~0.19 mm², and 64 KB is ~0.05 mm² (0.0456 µm²/bit, 50 % array efficiency, A). That is small enough to fold into the PSM tile.
5. **The one real requirement: an MRAM module on 14A-E.** The PSM is on 14A-E, so 14A-E needs an MRAM BEOL option. Intel has shown STT-MRAM in its 22FFL process (IEDM 2018), so this is a requirement on a real-Intel-class node, not an invention. If 14A-E has no MRAM, the fallbacks are a small MRAM die stacked on the PSM through FOveros 2.0, or the flash in the UFS/NVMe drive (reachable out of band only while it is powered).

## C7 after this round
C7 was narrowed in round 41 to flop state on 04A and 14A-E tiles. MF4 adds a second, very small use: a 64-256 KB log store in the PSM. Both need the same 14A-E MRAM module, so they make one requirement on the node, not two.

## Net effect
- No status changes. MF4 stays N, and its store is sized: 256 KB, 0.19 mm², ~111 days of normal logging.
- New node requirement for the 14A-E thread to consider: an MRAM BEOL option (shared by C7 and MF4).
