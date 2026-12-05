"""Build captures/postings_full_text.csv (private, full text) and data/postings_fields.csv (public, no full text)
from the capture files. Verifies each text against the checksum taken from the live page.
Usage: python scripts/build_postings.py"""
import csv, re, hashlib, glob, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from captures_meta import CAPTURES, CAPTURES_V06, CAPTURES_V07, CAPTURE_DATE
V6 = {**CAPTURES_V06, **{k: v for k, v in CAPTURES_V07.items() if v['company'] == 'Amazon'}}
ALL = {**CAPTURES, **CAPTURES_V06, **CAPTURES_V07}
SEP = "="*78
HEADS = ["About the role","Key responsibilities","Minimum qualifications","Preferred qualifications"]
STOP = "The annual compensation range"
listings = {r["listing_id"]: r for r in csv.DictReader(open("data/listings.csv", encoding="utf-8"))}
rows = []
for lid, m in sorted(ALL.items()):
    if lid not in listings: print("skipped (listing not in table yet):", lid); continue
    fn = glob.glob(f"captures/full_text/{lid}_*.txt")[0]
    body = open(fn, encoding="utf-8").read().split(SEP, 1)[1].strip()
    norm = re.sub(r"\s+", " ", body).strip()
    if m.get("norm") == "lines":
        hashed = "\n".join(x for x in (re.sub(r"\s+", " ", l).strip() for l in body.split("\n")) if x)
    else:
        hashed = norm
    sha = hashlib.sha256(hashed.encode("utf-8")).hexdigest()
    company = listings[lid]["company"]
    lines = [x.strip() for x in re.split(r"\n+", body) if x.strip()]
    if lid in V6 and m["company"] == "Amazon":
        title = lines[0]
        jd = lines.index("Job details")
        locs = {}
        for x in lines[jd+1:-1]:
            k = x.lower()
            if k not in locs or locs[k].isupper(): locs[k] = x
        location = "; ".join(locs.values())
        sec = {k: [] for k in ("about", "resp", "min", "pref")}; cur = None
        for x in lines[:jd]:
            if x == "Description": cur = "about"; continue
            if x == "Key job responsibilities": cur = "resp"; continue
            if x == "About the team": cur = None; continue
            if x == "Basic Qualifications": cur = "min"; continue
            if x == "Preferred Qualifications": cur = "pref"; continue
            if x.startswith(("Amazon is an equal opportunity", "Our inclusive culture")): cur = None
            if cur: sec[cur].append(x)
        pay = re.findall(r"- ([\d,]+)\.00 - ([\d,]+)\.00 USD annually", body)
        class _S:  # minimal stand-in for a regex match
            def __init__(s, lo, hi, txt): s.lo, s.hi, s.txt = lo, hi, txt
            def group(s, i): return (s.txt, s.lo, s.hi)[i]
        sal = _S(min(a for a, b in pay), max(b for a, b in pay), " | ".join(x for x in lines if x.endswith("USD annually"))) if pay else None
        cur_ = "USD" if pay else ""
        team = re.search(r"The ([A-Z][\w &]+?) team", body) or (re.search(r"(AWS InCommunities)", "AWS InCommunities") if "InCommunities" in title else None)
        trav = re.search(r"up to ~?([\d-]+)% travel", body)
    elif lid in V6 and m["company"] == "Google":
        title = lines[0]; location = lines[lines.index("place")+1]
        sec = {k: [] for k in ("about", "resp", "min", "pref")}; cur = None
        for x in lines:
            if x == "Minimum qualifications:": cur = "min"; continue
            if x == "Preferred qualifications:": cur = "pref"; continue
            if x == "About the job": cur = "about"; continue
            if x == "Responsibilities": cur = "resp"; continue
            if x.startswith("Information collected") or re.match(r"^(US|Sweden): ", x) or x.startswith(("Individual pay", "Learn more about benefits")): cur = None
            if cur: sec[cur].append(x)
        sal = re.search(r"(?:\$|kr)(\d+) - (?:\$|kr)(\d+) \((\w+)\)[^\n]*", body); cur_ = sal.group(3) if sal else ""
        team = re.search(r"[Tt]he ([A-Z][A-Za-z]+(?: (?:and|[A-Z][A-Za-z]+))+) team", body)
        trav = re.search(r"travel (\d+)% of the time", body)
    elif lid in CAPTURES_V07:
        # Table-driven parser: each rule is (line test, section to switch to; None stops collecting).
        co = m["company"]; title = lines[0]
        def after(label): return lines[lines.index(label)+1] if label in lines else ""
        if co == "Microsoft":
            location = lines[1] + (" " + lines[2] if lines[2].startswith("+") else "")
            rules = [("Overview","about"),("Responsibilities","resp"),("Qualifications","min"),("Required/minimum qualifications","min"),
                     ("Additional or preferred qualifications","pref"),("While not required, we also look for the following Preferred Qualifications:","pref"),
                     ("Background Check Requirements:",None)]
            stops = ("typical base pay range",)
            sal = re.search(r"(USD \$|€ |£ )([\d,]+)(?:\.00)? - (?:\$|€ |£ )([\d,]+)(?:\.00)? per year", body)
            cur_ = {"USD $":"USD","€ ":"EUR","£ ":"GBP"}[sal.group(1)] if sal else ""
            team = re.search(r"()", "") if False else None; team_txt = after("Profession") + " / " + after("Discipline")
            trav_txt = after("Travel")
        elif co == "Oracle":
            location = lines[1]
            rules = [("Job Description","about"),("Responsibilities","resp"),("Key Responsibilities","resp"),("Preferred Qualifications","pref"),("Qualifications",None)]
            stops = ()
            sal = re.search(r"(from: \$)([\d,]+) to \$([\d,]+)", body); cur_ = "USD" if sal else ""
            team_txt = "OCI Community Relations"; trav_txt = ""
        elif co == "OpenAI":
            location = next((x[10:] for x in lines if x.startswith("Location: ")), lines[2])
            rules = [("About the Role","about"),("Key Responsibilities","resp"),("Qualifications","min"),("About OpenAI",None),("About the Team",None)]
            stops = ("Location: ",)
            k = re.search(r"(\$)(\d+)K – \$(\d+)K", body)
            class _K:
                def __init__(s, k): s.k = k
                def group(s, i): return (s.k.group(0), "", s.k.group(2)+"000", s.k.group(3)+"000")[i]
            sal = _K(k) if k else None; cur_ = "USD" if k else ""
            team_txt = "Compute (department: " + after("Department") + ")"; trav_txt = ""
        else:  # Anthropic, later template
            location = lines[1]
            rules = [("About the role","about"),("Responsibilities","resp"),("You may be a good fit if you","min"),("Strong candidates may also have","pref")]
            stops = ("The annual compensation range",)
            sal = re.search(r"(\$)([\d,]+)\s*-\s*\$([\d,]+)\s*USD", body); cur_ = "USD" if sal else ""
            team_txt = ""; trav_txt = ""
        sec = {k: [] for k in ("about", "resp", "min", "pref")}; cur = None; rd = dict(rules)
        for x in lines:
            if x in rd: cur = rd[x]; continue
            if any(t in x for t in stops): cur = None
            if cur: sec[cur].append(x)
        class _M:  # uniform match-like object: group(0)=text, group(1)=min, group(2)=max
            def __init__(s, sal): s.sal = sal
            def group(s, i): return (s.sal.group(0), s.sal.group(2), s.sal.group(3))[i]
        sal = _M(sal) if sal else None
        class _T:
            def __init__(s, t): s.t = t
            def group(s, i): return s.t
        team = _T(team_txt) if team_txt else None; trav = _T(trav_txt) if trav_txt else None
    elif company == "Meta":
        heads = {"about": None, "resp": "Responsibilities", "min": "Minimum Qualifications", "pref": "Preferred Qualifications"}
        stop = "About Meta"; title = lines[0]; location = lines[1]
        sec = {k: [] for k in heads}; cur = "about"
        for x in lines[4:]:
            if x == stop: break
            hit = [k for k,h in heads.items() if h and (x == h or x.endswith(" "+h))]
            if hit: cur = hit[0]; continue
            sec[cur].append(x)
        sal = re.search(r"\$([\d,]+)/year to \$([\d,]+)/year", body); cur_ = "USD" if sal else ""
        team = re.search(r"join our ([\w ]+?) team", body)
        trav = re.search(r"up to (\d+)%", body)
    else:
        heads = {"about": "About the role", "resp": "Key responsibilities", "min": "Minimum qualifications", "pref": "Preferred qualifications"}
        title = lines[0]; location = lines[1]
        sec = {k: [] for k in heads}; cur = None
        for x in lines:
            hit = [k for k,h in heads.items() if x == h]
            if hit: cur = hit[0]; continue
            if x.startswith(STOP): cur = None
            if cur: sec[cur].append(x)
        sal = re.search(r"\$([\d,]+)\s*-\s*\$([\d,]+)\s*(\w+)", body); cur_ = sal.group(3) if sal else ""
        team = re.search(r"join our ([A-Z][\w ]+?) team", body)
        trav = re.search(r"up to (\d+)% of the time", body)
    paras = [title, location]
    rows.append({
        "listing_id": lid, "company": company, "title": paras[0], "location_as_posted": paras[1],
        "official_url": m["url"], "job_id": m["job_id"], "date_captured": CAPTURE_DATE, "archive_url": m["archive"],
        "archive_snapshot_date": re.search(r"/web/(\d{4})(\d{2})(\d{2})", m["archive"]).expand(r"\1-\2-\3"),
        "team_as_stated": team.group(1) if team else "",
        "salary_text": sal.group(0) if sal else "", "salary_min": sal.group(1).replace(",","") if sal else "",
        "salary_max": sal.group(2).replace(",","") if sal else "", "salary_currency": cur_,
        "travel_percent": trav.group(1) if trav else "",
        "n_responsibilities": len(sec["resp"]), "n_min_quals": len(sec["min"]),
        "n_pref_quals": len(sec["pref"]), "word_count": len(norm.split()),
        "text_sha256": sha, "matches_live_page": "yes" if sha == m["sha"] else "NO",
        "about_role": "\n".join(sec["about"]), "responsibilities": "\n".join(sec["resp"]),
        "minimum_qualifications": "\n".join(sec["min"]),
        "preferred_qualifications": "\n".join(sec["pref"]), "full_text": body,
    })
TEXT = ["about_role","responsibilities","minimum_qualifications","preferred_qualifications","full_text"]
cols = list(rows[0].keys())
with open("captures/postings_full_text.csv","w",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
pub = [c for c in cols if c not in TEXT]
with open("data/postings_fields.csv","w",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=pub); w.writeheader(); w.writerows([{k:r[k] for k in pub} for r in rows])
for r in rows: print(r["listing_id"], r["matches_live_page"], r["word_count"], "words |", r["team_as_stated"], "|", r["salary_text"] or "no salary", "|", r["archive_snapshot_date"])
assert all(r["matches_live_page"]=="yes" for r in rows)
