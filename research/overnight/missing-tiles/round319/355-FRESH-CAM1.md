# 355 · Freshness pass, rank 41: CAM1 (in-chassis multi-sensor camera ports)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

**Item:** MIPI CSI-2 camera ports (C-PHY/D-PHY) on Eventide so in-chassis multi-sensor arrays feed IPU 8.2 directly. Node-lock question 4a in FRANCIS-QUESTIONS.md: the camera PHY is not on the approved 14A-E roster (confirmed again in the r313 full read). Proposed only; Francis decides.

**Kept-decision check (first):** no camera PHY in any kept file; IPU 8.2 moved to 06E (floorplan). Not covered.

**Freshness since r244/r253 (C-PHY v3.0 75 Gbps short channel; v3.1 carries CSI-2 + DSI-2):** the MIPI CSI-2 version history (March 2026) lists **CSI-2 v4.2, adopted Q4 2025**, as the newest. Its table appears to add Event Sensing and Processing (ESP) packet payloads, though the table layout is hard to read, so that is a likely reading, not confirmed.

**New link:** if CSI-2 v4.2 carries event-sensor data, then C10=tile-tech I2 (event-sensor port + binner feeding the LPNPU, rank 18) can ride CAM1's CSI-2 PHY instead of needing its own port. That strengthens the case for one shared camera PHY (CAM1 + DSP1 + C10) in the node-lock question 4a, and is worth one line there.

**Verdict:** no re-score. CAM1 stays rank 41.

Sources: https://www.mipi.org/hubfs/Specification-Feature-Tables/MIPI-CSI-2-Version-History-Table-March-2026.pdf ; https://www.mipi.org/press-releases/c-phy-v3-0-adds-new-encoding-option-to-support-next-generation-of-image-sensor-applications ; r244, r253
