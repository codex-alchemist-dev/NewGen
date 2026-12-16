# Round 225: P2 third pass (secure biometric mode on LPNPU)

Rank 22. Research only, proposed; Francis decides.

## The assumption that could move
P2 leans on Windows Hello ESS as the OS-side precedent (r116). It assumes the OS would let the protected match run on an NPU (LPNPU). If ESS only supports a CPU-side match, P2 needs its own OS/firmware path.

## New evidence
- Microsoft Learn, "Windows Hello Enhanced Sign-in Security" (updated 19 Feb 2026): "the face algorithm is protected using VBS to isolate it from the rest of Windows. The hypervisor is used to specify and protect memory regions... The hypervisor allows the face camera to write to these memory regions." Templates are generated in VBS and encrypted with VBS-only keys. Cameras must report CM_DEVCAP_SECUREDEVICE and use the standard UVC driver; "ESS isn't supported for external camera modules". No NPU or ISP is mentioned.
- So in 2026 the Windows ESS match runs as VBS-isolated code on the CPU; there is no documented path to put it on an NPU.

## What changes
- P2's power gain (match on the always-on LPNPU instead of waking CPU cores) needs one of: (a) Microsoft extending ESS to a VBS-owned accelerator context, or (b) the PSM owning the LPNPU match and returning only a signed result to VBS (Apple's Secure Neural Engine pattern). Route (b) is in Eventide's control; proposed as P2's default, with (a) as the Windows-native option.
- The camera half already lines up: ESS's hypervisor-protected camera write path is the same idea as A9's sealed IR path.

## Verdict
- Confidence kept at 0.85 (route (b) has Apple precedent). Rank 22 holds; top 10 unchanged.
