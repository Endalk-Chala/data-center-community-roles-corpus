"""Check data/listings.csv for structural problems. Usage: python scripts/validate.py data"""
import csv, sys, pathlib, collections
d = pathlib.Path(sys.argv[1])
L = list(csv.DictReader(open(d/"listings.csv", encoding="utf-8")))
C = list(csv.DictReader(open(d/"coding_sheet.csv", encoding="utf-8")))
ids = [r["listing_id"] for r in L]
assert len(ids) == len(set(ids)), "duplicate listing_id"
assert ids == [r["listing_id"] for r in C], "coding sheet ids do not match listings"
ok_status = {"confirmed_listed","unverified","removed","text_differs"}
ok_type = {"official","mirror","search index","secondary report"}
for r in L:
    assert r["verification_status"] in ok_status, r["listing_id"]
    assert r["source_type"] in ok_type, r["listing_id"]
    assert r["source_url"].startswith("http"), r["listing_id"]
    if r["salary_min_usd"]: assert int(r["salary_min_usd"]) < int(r["salary_max_usd"]), r["listing_id"]
print(len(L), "listings;", len(set(r["company"] for r in L)), "companies")
print("status:", dict(collections.Counter(r["verification_status"] for r in L)))
print("source:", dict(collections.Counter(r["source_type"] for r in L)))
print("full text captured:", sum(r["full_text_captured"]=="yes" for r in L))
