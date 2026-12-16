# 345 · Freshness pass, rank 37: B4 = U1+T1+F1 (UWB 802.15.4ab + Thread + NFC on the Killer S1)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

**Item:** add UWB (802.15.4z + FiRa now, 4ab-ready silicon, extending V1's Wi-Fi SONAR sensing), a Thread/802.15.4 radio and NFC to the Killer S1, about 3-4 mm² (Atom fit still open). Proposed only; Francis decides.

**Kept-decision check (first):** the approved 14A-E roster (tech-roster.md) mentions only the Wi-Fi and Bluetooth RF front end on the Killer S1 (l.68) and Wi-Fi 8 (S1, l.117). No UWB, Thread or NFC. Not covered. (Contrast with C9, where Wi-Fi 8 was on the roster.)

**Freshness since r240 (4ab entered SA ballot, Feb 2026):** no RevCom approval or publication for P802.15.4ab found. The IEEE 802 LMSC list shows a sibling amendment, **P802.15.4ac**, sent to RevCom by consent agenda on 7 Apr 2026 (WG vote 34/0/3); 4ab's own approval date is still unconfirmed. The TG4ab page has not been updated since 2022. Status stays A.

**Rule unchanged:** U1 ships 4z + FiRa with a D04-stable 4ab PHY in silicon; 4ab sensing is enabled by firmware once FiRa certifies it.

**Verdict:** no re-score. B4 stays rank 37.

Sources: https://grouper.ieee.org/groups/802/email/stds-802-lmsc/msg00971.html ; https://grouper.ieee.org/groups/802/15/pub/TG4ab.html ; https://www.st.com/content/st_com/en/campaigns/whitepaper-ieee-802-15-4ab-unlocking-uwb-potential-z34.html ; r240 (LMSC list, 2 Feb 2026); origin/v2-docs nodes/14A-E/tech-roster.md l.68, l.117
