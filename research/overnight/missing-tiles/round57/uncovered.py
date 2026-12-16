"""Round 57: uncovered categories. All numbers (A) unless marked.
AEC: subband/frequency-domain NLMS, 48 kHz, filter tail 250 ms (laptop room), per (mic, speaker-reference) pair.
Cost ~ 2 x taps / decimation per sample with a 512-pt FFT block, approximated as ~0.3 MMAC/s per ms of tail per pair (A)."""
L=["# Round 57 numbers\n","## AEC inside AUD1 (multichannel: one adaptive filter per mic x speaker reference)"]
for dev,mics,spk,tail in (("phone",3,2,100),("594H laptop",4,4,250),("X9 laptop",4,6,250)):
    pairs=mics*spk; mmac=pairs*tail*0.3
    mw=mmac*1e6*2e-12*1e3   # 2 pJ/MAC on a DSP/GNA-class engine (A)
    L.append(f"{dev}: {mics} mics x {spk} speaker refs = {pairs} filters, {tail} ms tail -> ~{mmac:.0f} MMAC/s, ~{mw:.1f} mW at 2 pJ/MAC")
L.append("Without a hardware reference tap from Klangkerne, AEC needs the CPU to copy the render stream back: an LPE core can't sleep during calls (V1 Darkmont min 0.18 W).")
L.append("\n## Shared hardware time base (extends A8 + DBG1; feeds tile-tech B3 genlock)")
for name,err in (("software PTP timestamps (A)",10e-6),("hardware PTP timestamps in the NIC (A, typical)",50e-9)):
    L.append(f"{name}: ~{err*1e9:.0f} ns -> frame-sync error at 120 fps = {err*120*100:.4f} % of a frame; audio at 48 kHz = {err*48000:.3f} samples")
out="\n".join(L); open('round57/uncovered.out','w').write(out+"\n"); print(out)
