# Changelog

## 0.1 (2026-12-04)
- Repository created.
- 32 listings from 10 companies recorded from the collection tracker (as of 2026-12-03).
- Draft codebook, data dictionary and capture protocol added.
- No full texts captured and no coding done yet.

## 0.2 (2026-12-04)
- Seven Anthropic postings captured from official pages; each text verified against the live page by SHA-256.
- Internet Archive snapshot recorded for each (two new snapshots made on 2026-12-04; five existing snapshots found).
- Added `data/postings_fields.csv` (public) and `captures/postings_full_text.csv` (private).
- `listings.csv` gained `job_id`, `official_url`, `archive_url`.

## 0.3 (2026-12-04)
- Six Meta postings captured from Meta's careers site and verified by SHA-256; each saved to the Internet Archive the same day.
- Two listings added from the official site: New Albany, OH (L033) and Odense, Denmark / Luleå, Sweden (L034). Corpus now 34 listings.
- Rosemount (L002) confirmed: official text is the policy-priorities version.

## 0.4 (2026-12-04)
- Added L035–L041: five AWS and two Microsoft records; three official descriptions opened, four remain unverified.
- Preserved prior rows and 13 private captures. No new full-text captures or archive snapshots.
- Recorded likely existing matches, unresolved leads and scope exclusions separately; no uncertain merges.
- Updated README, citation version and reproducible overlay.

## v0.5 — 2026-12-04
- Added L042–L043 and geographic subsets; preserved all original captures.
- Added U.S. evidence summaries, match review and deeper extraction template.

## 0.5.1 (2026-12-04)
- Rosemount (L002) reclassified from cross-border to U.S.: the official posting lists Rosemount, MN only. U.S. subset is now 36 records; the cross-border subset is empty.
- L035 and L039: locations and salary ranges added from the official pages.
- L036 and L038: source type changed from `official` to the new `search index`, since the pages could not be opened.
- L043: search parameters removed from the address.
- README status corrected to 43 records; new files documented in the data dictionary.
- L042 and L043 added to the build (`metadata_v05_additions.csv`); the scripts now rebuild the full 43-row table. All corrections are listed in `docs/corrections_v051.csv`.

## 0.6 (2026-12-04)
- Ten postings captured from official pages and verified by SHA-256: five Amazon (L017, L035, L037, L039, L042) and five Google (L018, L029, L043, L044, L045). Each was saved to the Internet Archive the same day. Full-text captures now 23, from four companies.
- Two Google listings added from Google's careers search: Cedar Rapids, IA (L044) and Horndal, Sweden (L045). Corpus now 45 records.
- L017, L018 and L029 moved from mirror sources to the official pages and are now confirmed.
- L030 (Google, New Mexico) marked removed: its official address no longer showed a posting on 4 December 2026. Its text was never captured.
- Every changed cell is listed with its reason in `docs/updates_v06.csv`. New build step: `scripts/apply_v06.py`.
- Checksums for the v0.6 captures are taken over the text with one line per paragraph (see `scripts/captures_meta.py`); earlier captures use whitespace collapsed to single spaces. `build_postings.py` checks each capture with its own rule.

## 0.7 (2026-12-04)
- Eleven postings captured from official pages and verified by SHA-256: six Microsoft (L024, L040, L047, L048, L049, L050), two OpenAI (L016, L053), one Oracle (L028), one Amazon (L046) and one Anthropic (L052). Full-text captures now 34, from seven companies.
- Eight records added from employers' own job boards (L046 to L053). Corpus now 53 records.
- L016, L024, L025, L028, L040 and L041 moved from mirrors or news reports to official sources.
- L001, L036 and L038 marked removed: their official addresses returned page-not-found on 4 December 2026.
- Posting dates added for 12 earlier records from the employers' own job board data (Anthropic, Amazon).
- Each remaining unverified record was checked against its employer's job board and not found; the result is in its notes.
- Internet Archive snapshots opened and checked for one posting per new company. Microsoft snapshots do not hold the posting text; OpenAI snapshots hold it in the page source only. Both are noted on the rows.
- Every changed cell is listed with its reason in `docs/updates_v07.csv`. New build step: `scripts/apply_v07.py`.

## 0.8 (2026-12-04)
- Added analysis-ready tables built by rule from the 34 verified captures (`scripts/build_structured.py`):
  `data/structured/postings.csv` (one row per posting, typed variables), `data/structured/term_flags.csv` (keyword counts from `docs/term_dictionary.csv`), `data/structured/segments_index.csv` (one row per paragraph or list item, without text). The private archive adds `captures/segments.csv` (with text) and `captures/postings_structured.json`.
- Correction to the v0.7 status line: 23 captured postings have a posting date from the employer's own job board, not 36 records. Dates on other records come from the earlier collection and are not confirmed.
- No change to `listings.csv`.

## Unreleased (2026-12-05)
- Comparison set, first pass (2026-12-06): eight community and social performance postings from five mining companies (two from live employer pages, six from Internet Archive copies of employer pages), each checksum-verified. New: `metadata_comparison.csv`, `data/comparison/`, `docs/comparison_set.md`, `docs/term_dictionary_comparison_additions.csv`, `scripts/build_comparison.py`. Posting texts stay private.
- Wording correction to codebook v0.3 (2026-12-06): the comparison is with the mining industry, not the extractive industries as a whole; a scope note was added. No codes changed.
- Codebook v0.3 adopted as the working codebook (`docs/codebook_v03.md`); `docs/codebook_v03_decisions.md` added (2026-12-06): five placement decisions settled against the literature. Sentence units replace the 60-word rule; `social_risk_undifferentiated` and `risk_direction` added; headline measure fixed as A1 against B with three sensitivity checks.
- Added `docs/codebook_v03.md` (2026-12-06): revision after the pilot and a first reading of the comparison set. New function codes (`events_outreach`, `impact_management`, `grievance_handling`, `fair_process`, `engagement_planning`, `logistics_conditions`), relational duties reported separately, a splitting rule for long paragraphs, and posting-level codes for named standards and rights holders. Nothing coded with it yet.
- Added `docs/codebook_v02_draft.md`, a draft codebook for review. It moves coding of duties and qualifications to the segment level and sorts duties into communication and reputation functions and community-directed functions. Not yet piloted; `docs/codebook.md` (v0.1) remains the codebook of record until the pilot is done.
- Added `data/structured/posting_coding_sheet_v02.csv`, a blank posting-level coding sheet for the draft codebook. The segment-level coding sheet contains posting text and is kept in the private archive.
- Added license files: CC BY 4.0 for data and documentation, MIT for scripts.

- 2026-12-07: Working codebook v0.4 adopted; adds `engagement_purpose`, `internal_change`, `reports_to_text`, `decision_authority` (see `docs/codebook_v04.md`).
- 2026-12-09: Added v0.4 blank posting-level sheets for 34 data-center and eight mining captures, pending source audit and mining section map, private sentence-unit builder, proposed human pilot/holdout plan, nominal Cohen's kappa script and synthetic tests. Updated README/data dictionary. Original datasets, indexes, captures and pilot codes not replaced. No claim of new capture verification, human coding, or reliability results. See `docs/coding_workflow_v04.md`.
