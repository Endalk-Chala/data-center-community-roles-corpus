"""Print normalized length and SHA-256 of a capture file's posting text (after the ==== line)."""
import sys, re, hashlib
for p in sys.argv[1:]:
    t = open(p, encoding="utf-8").read().split("="*78, 1)[1]
    n = re.sub(r"\s+", " ", t).strip()
    print(p.split("/")[-1], len(n), hashlib.sha256(n.encode("utf-8")).hexdigest())
