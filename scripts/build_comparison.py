"""Build the comparison set tables (mining company postings).
Reads  : metadata_comparison.csv, docs/term_dictionary_comparison_additions.csv, captures/postings_full_text.csv (private), captures/comparison/full_text/*.txt (private), docs/term_dictionary.csv,
         data/structured/term_flags.csv
Writes : data/comparison/listings.csv          one row per comparison posting (public, no posting text)
         data/comparison/term_flags.csv        dictionary term counts per posting, whole text (public)
         data/comparison/segments_index.csv    one row per line of each capture, without text (public)
         data/comparison/term_comparison.csv   postings containing each term, main set and comparison set (public)
         captures/comparison/segments.csv      the same lines with text (private)
Everything is derived by rule from the captured text. Nothing is a coded judgment.
Usage: python scripts/build_comparison.py"""
import csv, re, hashlib, pathlib
p = pathlib.Path(__file__).resolve().parents[1]
def load(path): return list(csv.DictReader(open(path, encoding="utf-8")))
def save(path, rows, drop=()):
    cols = [c for c in rows[0] if c not in drop]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
M = load(p/"metadata_comparison.csv"); TERMS = load(p/"docs/term_dictionary.csv")
out = p/"data/comparison"; out.mkdir(parents=True, exist_ok=True)
listings, flags, segs = [], [], []
for m in M:
    cid = m["comparison_id"]
    t = open(p/"captures/comparison/full_text"/f"{cid}.txt", encoding="utf-8").read().rstrip("\n")
    sha = hashlib.sha256(t.encode()).hexdigest()
    assert sha == m["text_sha256"], f"{cid}: checksum mismatch"
    lines = t.split("\n")
    smin, smax = m["salary_min"], m["salary_max"]
    listings.append(dict(m, salary_midpoint=(int(smin) + int(smax)) // 2 if smin and smax else "",
                         n_chars=len(t), n_lines=len(lines), word_count_full=len(t.split())))
    row = {"comparison_id": cid, "company": m["company"]}
    for x in TERMS: row[x["term_id"]] = len(re.findall(x["pattern"], t, re.I))
    flags.append(row)
    for i, ln in enumerate(lines, 1):
        segs.append({"segment_id": f"{cid}-{i:03d}", "comparison_id": cid, "company": m["company"], "line": i,
                     "n_words": len(ln.split()), "text_sha1": hashlib.sha1(ln.encode()).hexdigest()[:12], "text": ln})
save(out/"listings.csv", listings); save(out/"term_flags.csv", flags)
save(out/"segments_index.csv", segs, drop=("text",)); save(p/"captures/comparison/segments.csv", segs)
main = load(p/"data/structured/term_flags.csv")
comp = []
for x in TERMS:
    k = x["term_id"]; a = sum(int(r[k]) > 0 for r in main); b = sum(int(r[k]) > 0 for r in flags)
    comp.append({"term_id": k, "label": x["label"], "main_set_postings_with_term": a, "main_set_n": len(main),
                 "main_set_share": round(a / len(main), 2), "comparison_postings_with_term": b, "comparison_n": len(flags),
                 "comparison_share": round(b / len(flags), 2)})
EXTRA = load(p/"docs/term_dictionary_comparison_additions.csv")
mp = p/"captures/postings_full_text.csv"
if mp.exists():  # needs the private full texts of the main set
    MT = [r["full_text"] for r in load(mp)]
    CT = [open(p/"captures/comparison/full_text"/f"{m['comparison_id']}.txt", encoding="utf-8").read() for m in M]
    for x in EXTRA:
        a = sum(bool(re.search(x["pattern"], t, re.I)) for t in MT); b = sum(bool(re.search(x["pattern"], t, re.I)) for t in CT)
        comp.append({"term_id": x["term_id"], "label": x["label"], "main_set_postings_with_term": a, "main_set_n": len(MT),
                     "main_set_share": round(a / len(MT), 2), "comparison_postings_with_term": b, "comparison_n": len(CT),
                     "comparison_share": round(b / len(CT), 2)})
for c in comp: c["dictionary"] = "main" if c["term_id"] in {t["term_id"] for t in TERMS} else "comparison additions"
save(out/"term_comparison.csv", comp)
print(len(listings), "comparison postings;", len(segs), "lines;", len(TERMS), "terms")
