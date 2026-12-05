"""Build analysis-ready tables from the verified captures.
Reads  : data/listings.csv, captures/postings_full_text.csv (private), docs/term_dictionary.csv
Writes : data/structured/postings.csv        one row per captured posting, typed variables (public)
         data/structured/term_flags.csv      counts of dictionary terms per posting and section (public)
         data/structured/segments_index.csv  one row per paragraph or list item, without its text (public)
         captures/segments.csv               the same rows with their text (private)
         captures/postings_structured.json   nested record per posting with section texts (private)
Everything here is derived by rule from the captured text. Nothing is a coded judgment.
Usage: python scripts/build_structured.py"""
import csv, re, json, hashlib, pathlib, datetime, itertools, collections
p = pathlib.Path(__file__).resolve().parents[1]
def load(path): return list(csv.DictReader(open(path, encoding="utf-8")))
L = {r["listing_id"]: r for r in load(p/"data/listings.csv")}
P = load(p/"captures/postings_full_text.csv")
TERMS = load(p/"docs/term_dictionary.csv")
STATES = {"Alabama":"AL","Alaska":"AK","Arizona":"AZ","Arkansas":"AR","California":"CA","Colorado":"CO","Connecticut":"CT","Delaware":"DE","Florida":"FL","Georgia":"GA","Hawaii":"HI","Idaho":"ID","Illinois":"IL","Indiana":"IN","Iowa":"IA","Kansas":"KS","Kentucky":"KY","Louisiana":"LA","Maine":"ME","Maryland":"MD","Massachusetts":"MA","Michigan":"MI","Minnesota":"MN","Mississippi":"MS","Missouri":"MO","Montana":"MT","Nebraska":"NE","Nevada":"NV","New Hampshire":"NH","New Jersey":"NJ","New Mexico":"NM","New York":"NY","North Carolina":"NC","North Dakota":"ND","Ohio":"OH","Oklahoma":"OK","Oregon":"OR","Pennsylvania":"PA","Rhode Island":"RI","South Carolina":"SC","South Dakota":"SD","Tennessee":"TN","Texas":"TX","Utah":"UT","Vermont":"VT","Virginia":"VA","Washington":"WA","West Virginia":"WV","Wisconsin":"WI","Wyoming":"WY"}
ABBR = set(STATES.values())
def us_states(*texts):
    found = []
    for t in texts:
        t = t.replace("Washington, DC", "").replace("Kansas City, MO", "MO").replace("Kansas City", "MO")
        for name, ab in STATES.items():
            if re.search(r"\b" + name + r"\b", t) and not (name == "Virginia" and "West Virginia" in t and not re.search(r"(?<!West )Virginia", t)): found.append(ab)
        for ab in re.findall(r"\b([A-Z]{2})\b", t):
            if ab in ABBR: found.append(ab)
    return sorted(set(found))
def seniority(title):
    t = title.lower()
    for key, lab in (("head of","head"),("managing director","director"),("director","director"),("senior manager","senior manager"),("senior","senior"),("lead","lead"),("manager","manager")):
        if key in t: return lab
    return "other"
ARCH = {"L002":"checked_present","L042":"checked_present","L045":"checked_present","L028":"checked_present","L024":"checked_absent","L016":"checked_source_only"}
ARCH_SITE = {"Microsoft":"text absent in the checked snapshot (L024)","OpenAI":"text in page source only in the checked snapshot (L016)","Amazon (AWS)":"text present in the checked snapshot (L042)","Google":"text present in the checked snapshot (L045)","Oracle":"text present in the checked snapshot (L028)","Meta":"text present in the checked snapshot (L002)","Anthropic":"no Anthropic snapshot has been opened and checked"}
SECS = [("about_role","about"),("responsibilities","responsibilities"),("minimum_qualifications","minimum_qualifications"),("preferred_qualifications","preferred_qualifications")]
def shingles(t, k=5):
    w = re.findall(r"[a-z0-9']+", t.lower()); return {" ".join(w[i:i+k]) for i in range(max(1, len(w)-k+1))}
role_text = {r["listing_id"]: "\n".join(r[c] for c, _ in SECS) for r in P}
sh = {k: shingles(v) for k, v in role_text.items()}
# template groups: postings of the same company whose role text shares at least 60% of five-word sequences (Jaccard)
parent = {k: k for k in sh}
def find(x):
    while parent[x] != x: x = parent[x]
    return x
for a, b in itertools.combinations(sorted(sh), 2):
    if L[a]["company"] != L[b]["company"]: continue
    j = len(sh[a] & sh[b]) / max(1, len(sh[a] | sh[b]))
    if j >= 0.6: parent[find(b)] = find(a)
groups = collections.defaultdict(list)
for k in sorted(sh): groups[find(k)].append(k)
CODE = {"Amazon (AWS)":"AMZ","Anthropic":"ANT","Google":"GOO","Meta":"MET","Microsoft":"MSF","OpenAI":"OAI","Oracle":"ORA"}
tg = {}; n = collections.Counter()
for root in sorted(groups):
    co = CODE[L[root]["company"]]; n[co] += 1
    for k in groups[root]: tg[k] = f"{co}-{n[co]}"
posts, segs, flags, nested = [], [], [], []
for r in sorted(P, key=lambda r: r["listing_id"]):
    lid = r["listing_id"]; li = L[lid]; full = r["full_text"]
    dl = li["date_listed"]; dc = r["date_captured"]
    days = (datetime.date.fromisoformat(dc) - datetime.date.fromisoformat(dl)).days if dl else ""
    smin, smax = r["salary_min"], r["salary_max"]
    yrs = [int(x) for x in re.findall(r"(\d+)\+? years", r["minimum_qualifications"])]
    states = us_states(r["location_as_posted"], r["title"], li["location"]) if li["geography"] == "US" else []
    posts.append({
        "listing_id": lid, "company": li["company"], "title": r["title"], "seniority_from_title": seniority(r["title"]),
        "country_or_region": li["geography"], "is_us": "yes" if li["geography"] == "US" else "no",
        "us_states": "; ".join(states), "n_us_states": len(states), "location_as_posted": r["location_as_posted"],
        "remote_mentioned": "yes" if re.search(r"\bremote\b", r["location_as_posted"] + " " + full[:1500], re.I) else "no",
        "team_as_stated": r["team_as_stated"], "job_id": r["job_id"],
        "date_posted": dl, "date_posted_source": ("" if not dl else "employer job board" if li["company"] != "Meta" else "earlier collection, source not confirmed"), "date_captured": dc, "days_posted_at_capture": days,
        "salary_min": smin, "salary_max": smax, "salary_currency": r["salary_currency"],
        "salary_midpoint": (int(smin) + int(smax)) // 2 if smin and smax else "",
        "travel_as_stated": r["travel_percent"],
        "min_years_experience_stated": max(yrs) if yrs else "",
        "degree_mentioned": "yes" if re.search(r"\b(bachelor|master|degree|MBA)\b", full, re.I) else "no",
        "word_count_full": r["word_count"], "word_count_role_sections": len(role_text[lid].split()),
        "n_about_paragraphs": len([x for x in r["about_role"].split("\n") if x]),
        "n_responsibilities": r["n_responsibilities"], "n_min_quals": r["n_min_quals"], "n_pref_quals": r["n_pref_quals"],
        "template_group": tg[lid], "template_group_size": len(groups[find(lid)]),
        "official_url": r["official_url"], "archive_url": r["archive_url"],
        "archive_text_status": ARCH.get(lid, "unchecked"), "archive_note_for_site": ARCH_SITE[li["company"]],
        "text_sha256": r["text_sha256"], "matches_live_page": r["matches_live_page"],
    })
    rec = {"listing_id": lid, "company": li["company"], "title": r["title"], "sections": {}}
    seq = 0
    for col, name in SECS:
        items = [x for x in r[col].split("\n") if x.strip()]
        rec["sections"][name] = items
        for i, x in enumerate(items, 1):
            seq += 1; t = x.strip(); w = t.split()
            sub = name in ("about", "responsibilities") and not t.startswith("- ") and len(w) <= 7 and not re.search(r"\d", t) and (t.endswith(":") or not re.search(r"[.!?;,]$", t))
            sid = f"{lid}-{seq:03d}"
            row = {"segment_id": sid, "listing_id": lid, "company": li["company"], "section": name, "position_in_section": i,
                   "is_subheading": "yes" if sub else "no", "n_words": len(w), "text_sha1": hashlib.sha1(t.encode()).hexdigest()[:12]}
            segs.append(dict(row, text=re.sub(r"^- ", "", t)))
    nested.append(rec)
    row = {"listing_id": lid, "company": li["company"]}
    for t in TERMS:
        rx = re.compile(t["pattern"], re.I)
        row[t["term_id"]] = len(rx.findall(full))
        row[t["term_id"] + "_in_role_sections"] = len(rx.findall(role_text[lid]))
    flags.append(row)
def save(path, rows, drop=()):
    cols = [c for c in rows[0] if c not in drop]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
s = p/"data/structured"; s.mkdir(exist_ok=True)
save(s/"postings.csv", posts); save(s/"term_flags.csv", flags)
save(s/"segments_index.csv", segs, drop=("text",)); save(p/"captures/segments.csv", segs)
json.dump(nested, open(p/"captures/postings_structured.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(posts), "postings;", len(segs), "segments;", len(TERMS), "terms;", len(set(tg.values())), "template groups")
for g in sorted(set(tg.values())): print(" ", g, [k for k in sorted(tg) if tg[k] == g])
