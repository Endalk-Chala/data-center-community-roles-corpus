"""Build private v0.4 coding packets from the original verified captures.
Never replace the public legacy indexes or publish verbatim source text.
Run from repository root: python scripts/build_units_v04.py
First run writes private mining section-review packet and a source audit.
After reviewing the section map, rerun to produce coding packets.
"""
import csv
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "captures" / "coded" / "v04"
SECTIONS = ("about", "responsibilities", "minimum_qualifications",
            "preferred_qualifications", "boilerplate")
QUAL = set(SECTIONS[2:4])
COLS = ("about_role", "responsibilities", "minimum_qualifications",
        "preferred_qualifications")
UNIT_CODES = """function_primary function_secondary beneficiary communication_direction participation_level impact_topics_named risk_direction experience_field degree_fields_text engagement_purpose internal_change coder coder_type date_coded coding_status coder_notes""".split()

def load(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def save(path, rows, cols):
    path.parent.mkdir(parents=True, exist_ok=True)
    # Never silently overwrite completed coding or a reviewed section map.
    if path.exists():
        raise FileExistsError(f"Move existing output to a dated backup first: {path}")
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def sha256(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def sha1_short(s):
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]

def split_units(text):
    # Fixed, syntactic rule: split semicolons and sentence-ending punctuation
    # followed by whitespace/end. Retain punctuation. Do not split decimals.
    # Common abbreviations are protected; audit remaining boundary artifacts.
    abbrev = re.compile(r"\b(?:Mr|Mrs|Ms|Dr|Prof|Sr|Jr|St|vs|etc|e\.g|i\.e|U\.S|U\.K|Inc|Ltd|Co)\.", re.I)
    protected = {m.end()-1 for m in abbrev.finditer(text)}
    starts = 0
    parts = []
    for m in re.finditer(r";|[.!?]+(?:[\"')\]]*)(?=\s|$)", text):
        if m.start() in protected:
            continue
        part = text[starts:m.end()].strip()
        if part:
            parts.append(part)
        starts = m.end()
    tail = text[starts:].strip()
    if tail:
        parts.append(tail)
    return parts

def suffix(i):
    s = ""
    while i:
        i, r = divmod(i-1, 26)
        s = chr(97+r)+s
    return s

def read_verified():
    # Compare exact original normalized text with the recorded public digest;
    # never substitute a newly downloaded page or an excerpt.
    from captures_meta import CAPTURES, CAPTURES_V06, CAPTURES_V07
    norms = {**CAPTURES, **CAPTURES_V06, **CAPTURES_V07}
    main_path = ROOT / "captures/postings_full_text.csv"
    main = {r["listing_id"]:r for r in load(main_path)} if main_path.exists() else {}
    meta = load(ROOT / "data/structured/source_audit_v04.csv")
    verified = {}
    audit = []
    for r in meta:
        pid = r["posting_id"]
        body = None
        if r["sector"] == "data_center" and pid in main:
            body = main[pid]["full_text"]
            if norms[pid].get("norm") == "lines":
                normalized = "\n".join(x for x in (re.sub(r"\s+", " ", l).strip() for l in body.split("\n")) if x)
            else:
                normalized = re.sub(r"\s+", " ", body).strip()
        elif r["sector"] == "mining":
            p = ROOT / "captures/comparison/full_text" / (pid+".txt")
            if p.exists():
                body = p.read_text(encoding="utf-8").rstrip("\n")
                normalized = body
        actual = sha256(normalized) if body is not None else ""
        status = "verified_local" if actual and actual == r["expected_sha256"] else ("checksum_mismatch" if actual else "missing_private_source")
        audit.append(dict(r, actual_sha256=actual, local_verification_status=status))
        if status == "verified_local":
            verified[pid] = main[pid] if r["sector"]=="data_center" else body
    return verified, audit

def prepare():
    verified, audit = read_verified()
    OUT.mkdir(parents=True, exist_ok=True)
    # Audit is a timestamp-free snapshot; require a new path for each rerun.
    audit_path = OUT / "source_audit.csv"
    if audit_path.exists():
        audit_path = next(OUT / f"source_audit_{i}.csv" for i in range(1,10000) if not (OUT / f"source_audit_{i}.csv").exists())
    save(audit_path, audit, list(audit[0]))
    missing = [r["posting_id"] for r in audit if r["local_verification_status"]!="verified_local"]
    if missing:
        raise SystemExit("Source gate failed; see private audit. Missing/mismatched: "+", ".join(missing))
    oldmain=load(ROOT/"data/structured/segments_index.csv")
    oldcomp=load(ROOT/"data/comparison/segments_index.csv")
    expected={r["segment_id"]:r for r in oldmain}
    parents=[]
    seen=set()
    for pid, rec in sorted(verified.items()):
        if isinstance(rec,str):
            continue
        seq=0
        for col, section in zip(COLS,SECTIONS[:4]):
            for pos, raw in enumerate((x.strip() for x in rec[col].split("\n") if x.strip()),1):
                seq+=1
                sid=f"{pid}-{seq:03d}"
                r=expected.get(sid)
                if not r or r["section"]!=section or int(r["position_in_section"])!=pos or sha1_short(raw)!=r["text_sha1"]:
                    raise ValueError(f"Legacy main index mismatch: {sid}")
                parents.append(dict(parent_segment_id=sid, posting_id=pid, section=section,
                                    is_subheading=r["is_subheading"], text=re.sub(r"^- ", "", raw)))
                seen.add(sid)
    if seen!=set(expected):
        raise ValueError("Legacy main index coverage mismatch")
    map_path=OUT/"mining_section_review.csv"
    base=load(ROOT/"data/comparison/section_map_v04.csv")
    lookup={r["segment_id"]:r for r in oldcomp}
    if {r["parent_segment_id"] for r in base}!=set(lookup) or len(base)!=len(lookup):
        raise ValueError("Mining section-map coverage mismatch")
    review=[]
    for r in base:
        sid=r["parent_segment_id"]
        idx=lookup[sid]
        body=verified[r["posting_id"]]
        raw=body.split("\n")[int(r["line"])-1]
        if sha1_short(raw)!=idx["text_sha1"] or r["text_sha1"]!=idx["text_sha1"]:
            raise ValueError(f"Legacy mining index mismatch: {sid}")
        review.append(dict(r,text=raw))
    for pid, body in verified.items():
        if isinstance(body,str) and len(body.split("\n"))!=sum(r["comparison_id"]==pid for r in oldcomp):
            raise ValueError(f"Mining line count mismatch: {pid}")
    if not map_path.exists():
        save(map_path,review,list(review[0]))
        raise SystemExit("Review mining sections and subheading flags in private mining_section_review.csv, then rerun.")
    reviewed=load(map_path)
    if len(reviewed)!=len(review) or len({r["parent_segment_id"] for r in reviewed})!=len(review):
        raise ValueError("Mining review row count/uniqueness mismatch")
    original={r["parent_segment_id"]:r for r in review}
    for r in reviewed:
        o=original.get(r["parent_segment_id"])
        if not o or any(r[k]!=o[k] for k in ("posting_id","line","text_sha1","text")):
            raise ValueError("Mining review changed original evidence")
        if r["section"] not in SECTIONS or r["is_subheading"] not in ("yes","no") or r["review_status"]!="reviewed" or not r["reviewer"].strip():
            raise SystemExit("Mining section review incomplete; no final coding packets produced.")
        parents.append(dict(parent_segment_id=r["parent_segment_id"],posting_id=r["posting_id"],
                            section=r["section"],is_subheading=r["is_subheading"],text=r["text"]))
    units=[]
    for r in parents:
        section=r["section"]
        if r["is_subheading"]=="yes" or section=="boilerplate":
            continue
        pieces=[r["text"]] if section in QUAL else split_units(r["text"])
        for i,t in enumerate(pieces,1):
            uid=r["parent_segment_id"]+suffix(i)
            units.append(dict(r,unit_id=uid,unit_number=i,unit_sha256=sha256(t),text=t,
                              coding_status="not_started"))
    if len({r["unit_id"] for r in units})!=len(units):
        raise ValueError("Duplicate unit IDs")
    cols=["unit_id","parent_segment_id","posting_id","section","unit_number","unit_sha256"]
    index_cols=cols+["n_words"]
    public_index=[dict(r,n_words=len(r["text"].split())) for r in units]
    posts=load(ROOT/"data/structured/posting_coding_sheet_v04.csv")+load(ROOT/"data/comparison/posting_coding_sheet_v04.csv")
    sample=load(ROOT/"docs/pilot/sample_plan_v04.csv")
    pilot={r["posting_id"] for r in sample if r["pilot"]=="yes"}
    reliab={r["posting_id"] for r in sample if r["reliability_candidate"]=="yes"}
    if pilot & reliab:
        raise ValueError("Pilot overlaps holdout sample")
    # Main/secondary fields are not prefilled; each coder receives independent blank copies.
    targets=[OUT/"units_index_v04.csv",OUT/"all_units_v04.csv",OUT/"pilot_units_v04.csv",
             OUT/"pilot_postings_v04.csv"]
    for label in ("researcher","independent"):
        targets.extend([OUT/f"reliability_units_{label}_v04.csv",OUT/f"reliability_postings_{label}_v04.csv"])
    if any(p.exists() for p in targets):
        raise FileExistsError("Existing coding outputs; back up before rebuilding")
    save(targets[0],public_index,index_cols)
    save(targets[1],units,cols+["text"]+UNIT_CODES)
    save(targets[2],[r for r in units if r["posting_id"] in pilot],cols+["text"]+UNIT_CODES)
    save(targets[3],[r for r in posts if r["posting_id"] in pilot],list(posts[0]))
    for label in ("researcher","independent"):
        save(OUT/f"reliability_units_{label}_v04.csv",[r for r in units if r["posting_id"] in reliab],cols+["text"]+UNIT_CODES)
        save(OUT/f"reliability_postings_{label}_v04.csv",[r for r in posts if r["posting_id"] in reliab],list(posts[0]))
    print(f"Created {len(units)} private units for {len(posts)} postings; {len(pilot)} pilot and {len(reliab)} proposed holdout postings.")
    print("Review sample scope/duplicate decisions before human coding. No coding or reliability results were generated.")

if __name__=="__main__":
    prepare()
