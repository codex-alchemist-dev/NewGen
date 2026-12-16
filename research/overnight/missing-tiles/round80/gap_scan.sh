#!/bin/sh
# Round 80: hit counts per candidate in V1 (Intel/Eventide), v2-docs (read-only git grep), all overnight folders, this folder.
cd /home/user/NewGen
R=/mnt/project-files/research-overnight
for t in "PMIC" "haptic" "Qi2|wireless charg" "fingerprint|biometric" "barometer|pressure sensor" "retimer|Thunderbolt 5|USB4" "eSIM|iSIM" "TCON|timing controller" "cell balanc|balancing" "secure element|payment" "ultrasonic|proximity" "hall sensor|lid sensor|lid-angle|hinge"; do
  v1=$(grep -rliE "$t" Intel/Eventide 2>/dev/null | wc -l)
  v2=$(git grep -liE "$t" origin/v2-docs -- 'docs/v2/*.md' 2>/dev/null | wc -l)
  ov=$(grep -rliE "$t" $R --include=*.md 2>/dev/null | wc -l)
  mt=$(grep -rliE "$t" $R/missing-tiles --include=*.md 2>/dev/null | wc -l)
  echo "$t | V1 $v1 | v2-docs md $v2 | overnight $ov | this folder $mt"
done
