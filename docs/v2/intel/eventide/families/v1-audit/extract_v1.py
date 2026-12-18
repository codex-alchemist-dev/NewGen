"""Re-create the V1 visible-text files used by V1-AUDIT.md from origin/main (read-only).
Line numbers in V1-AUDIT.md ("hub L123") are lines of v1-hub-visible.txt.
Run from the repo root: python3 docs/v2/intel/eventide/families/v1-audit/extract_v1.py"""
import subprocess, re, html, os, json
OUT = os.path.dirname(os.path.abspath(__file__))
def visible(path):
    t = subprocess.run(["git", "show", f"origin/main:{path}"], capture_output=True, text=True).stdout
    t = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", t)
    t = html.unescape(re.sub(r"<[^>]+>", "\n", t))
    return "\n".join(l.strip() for l in t.split("\n") if l.strip())
open(f"{OUT}/v1-hub-visible.txt", "w").write(visible("Intel/Eventide/index.html") + "\n")
for f in ["Atom500", "AtomUltra500", "Core500", "CoreI500", "CoreUltra500", "CoreXeon500"]:
    open(f"{OUT}/v1-family-{f}.txt", "w").write(visible(f"Intel/Eventide/Family/{f}/index.html") + "\n")
