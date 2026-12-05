"""Apply v0.5 additions and v0.5.1 corrections, then rebuild the geography files.
Idempotent. Build order: build_listings.py data -> apply_v04.py -> apply_v051.py"""
import csv, pathlib
p = pathlib.Path(__file__).resolve().parents[1]; d = p/"data"; g = d/"geography"
def load(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f); return list(r.fieldnames), list(r)
def save(path, cols, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
cols, rows = load(d/"listings.csv")
_, add = load(p/"metadata_v05_additions.csv")
have = {r["listing_id"] for r in rows}; rows.extend(r for r in add if r["listing_id"] not in have)
by = {r["listing_id"]: r for r in rows}
_, corr = load(p/"docs/corrections_v051.csv")
for c in corr: by[c["listing_id"]][c["field"]] = c["new_value"]
L002_NOTE = " A LinkedIn post by a Meta employee said the role also supports Alberta; the official posting lists Rosemount, MN only."
if L002_NOTE.strip() not in by["L002"]["notes"]: by["L002"]["notes"] += L002_NOTE
for lid in ("L035","L039"):
    n = " Salary and locations added from the official page, 4 Dec 2026."
    if n.strip() not in by[lid]["notes"]: by[lid]["notes"] += n
save(d/"listings.csv", cols, rows)
cc, coding = load(d/"coding_sheet.csv"); cb = {r["listing_id"]: r for r in coding}
coding = [cb.get(r["listing_id"], dict.fromkeys(cc, "") | {"listing_id": r["listing_id"]}) for r in rows]
save(d/"coding_sheet.csv", cc, coding)
def group(geo):
    parts = [x.strip() for x in geo.split(";")]
    if parts == ["US"]: return "US"
    if "Not stated" in parts or not geo: return "unknown"
    return "cross_border" if "US" in parts else "non_US"
# crosswalk: keep unit_status and mandate_scope, refresh everything else from the master table
xc, xw = load(g/"geography_crosswalk.csv"); xb = {r["listing_id"]: r for r in xw}
new_x = []
for r in rows:
    x = dict(xb.get(r["listing_id"], {"unit_status": "candidate_advertisement", "mandate_scope": "not yet coded"}))
    x.update({k: r[k] for k in xc if k in r}); x["study_group"] = group(r["geography"]); new_x.append(x)
save(g/"geography_crosswalk.csv", xc, new_x)
for k in ("US", "non_US", "cross_border", "unknown"):
    ids = [x["listing_id"] for x in new_x if x["study_group"] == k]
    save(g/f"{k}_listings.csv", cols, [by[i] for i in ids])
    save(g/f"{k}_coding_sheet.csv", cc, [c for c in coding if c["listing_id"] in ids])
# U.S. detail table: crosswalk joined to the captured-posting fields
pc, pf = load(d/"postings_fields.csv"); pb = {r["listing_id"]: r for r in pf}
dc, _ = load(g/"us_existing_detail.csv")
ren = {"company": "company_capture", "title": "title_capture", "official_url": "official_url_capture", "job_id": "job_id_capture"}
det = []
for x in new_x:
    if x["study_group"] != "US": continue
    row = dict(x)
    for k, v in pb.get(x["listing_id"], {}).items():
        if k != "listing_id": row[ren.get(k, k)] = v
    det.append(row)
save(g/"us_existing_detail.csv", dc, det)
tc, tpl = load(g/"us_deep_extraction_template.csv"); tb = {r["listing_id"]: r for r in tpl}
save(g/"us_deep_extraction_template.csv", tc, [tb.get(x["listing_id"], dict.fromkeys(tc, "") | {"listing_id": x["listing_id"]}) for x in new_x if x["study_group"] == "US"])
ec, ev = load(g/"us_official_evidence_2026-12-04.csv")
for r in ev: r["source_url"] = r["source_url"].split("?")[0]
save(g/"us_official_evidence_2026-12-04.csv", ec, ev)
print(len(rows), "listings;", {k: sum(x["study_group"] == k for x in new_x) for k in ("US","non_US","cross_border","unknown")})
