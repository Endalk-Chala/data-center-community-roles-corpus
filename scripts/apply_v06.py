"""Apply v0.6: add two Google listings, apply docs/updates_v06.csv, and mark the ten v0.6 captures
in listings.csv. Then run build_postings.py and re-run apply_v051.py to rebuild the geography files.
Idempotent. Build order: build_listings.py data -> apply_v04.py -> apply_v051.py -> apply_v06.py -> validate.py data
(apply_v06.py needs the private capture files, like build_postings.py)."""
import csv, pathlib, runpy, sys, os
p = pathlib.Path(__file__).resolve().parents[1]; d = p/"data"
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from captures_meta import CAPTURES_V06, CAPTURE_DATE
def load(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f); return list(r.fieldnames), list(r)
def save(path, cols, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
cols, rows = load(d/"listings.csv")
_, add = load(p/"metadata_v06_additions.csv")
have = {r["listing_id"] for r in rows}; rows.extend(r for r in add if r["listing_id"] not in have)
by = {r["listing_id"]: r for r in rows}
_, upd = load(p/"docs/updates_v06.csv")
for c in upd: by[c["listing_id"]][c["field"]] = c["new_value"]
NOTE = "Full text captured from the official page and checked against it by checksum, 4 Dec 2026."
for lid, m in CAPTURES_V06.items():
    r = by[lid]
    r.update(full_text_captured="yes", capture_file=f"{lid}_{m['company']}_{CAPTURE_DATE}.txt", job_id=m["job_id"],
             official_url=m["url"], archive_url=m["archive"], last_checked=CAPTURE_DATE)
    if "Full text captured" not in r["notes"]: r["notes"] = (r["notes"].rstrip() + " " + NOTE).strip()
by["L030"]["last_checked"] = CAPTURE_DATE
save(d/"listings.csv", cols, rows)
cc, coding = load(d/"coding_sheet.csv"); cb = {r["listing_id"]: r for r in coding}
save(d/"coding_sheet.csv", cc, [cb.get(r["listing_id"], dict.fromkeys(cc, "") | {"listing_id": r["listing_id"]}) for r in rows])
os.chdir(p)
runpy.run_path(str(p/"scripts/build_postings.py"), run_name="__main__")
runpy.run_path(str(p/"scripts/apply_v051.py"), run_name="__main__")
