"""Apply v0.4 additions idempotently; preserve prior metadata and coding. Run from any directory."""
import csv, pathlib
p=pathlib.Path(__file__).resolve().parents[1]
def load(path):
    with path.open(encoding="utf-8",newline="") as f:
        r=csv.DictReader(f); return r.fieldnames,list(r)
def save(path,cols,rows):
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
d=p/"data"
cols,rows=load(d/"listings.csv")
_,additions=load(p/"metadata_v04_additions.csv")
ids={r["listing_id"] for r in rows}
rows.extend(r for r in additions if r["listing_id"] not in ids)
save(d/"listings.csv",cols,rows)
cc,coding=load(d/"coding_sheet.csv")
byid={r["listing_id"]:r for r in coding}
save(d/"coding_sheet.csv",cc,[byid.get(r["listing_id"],dict.fromkeys(cc,"") | {"listing_id":r["listing_id"]}) for r in rows])
