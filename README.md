# Data Center Community Roles Corpus

A corpus of job advertisements for community-facing roles in the AI and data center industry, 2024 to 2026, with a codebook for analyzing how companies describe this work.

**Status (4 December 2026, v0.8):** 53 records from 10 companies; 37 confirmed listed, 9 unverified, 7 removed. 34 full-text captures from seven companies (Anthropic 8, Meta 6, Amazon 6, Microsoft 6, Google 5, OpenAI 2, Oracle 1), each checked against its live page by checksum; 27 are U.S. postings. No completed human coding; an AI-only v0.2 instrument pilot is documented separately. 42 records are U.S., 10 are outside the U.S., and 1 has no stated location. 23 of the captured postings carry a posting date taken from the employer's own job board; dates on other records come from the earlier collection and are not confirmed. Analysis-ready tables built from the 34 captures are in `data/structured/` (see the data dictionary). Each of the 9 unverified records was checked against its employer's job board on 4 December 2026 and not found there (see the notes column). Internet Archive snapshots exist for every capture, but the Microsoft snapshots do not hold the posting text and the OpenAI snapshots hold it only in the page source; PDFs of those pages are needed as the archival record. Counts are record counts, not a verified count of unique job requisitions: one row may duplicate another (L008 and L009), one row bundles six listings (L031), and three records (L039, L041, L046) are adjacent specialist roles kept for a scope sensitivity test.

## Research question

How do AI and data center companies define the community engagement function in their job advertisements, and what do those definitions indicate about how the companies understand local publics?

Job advertisements are written for applicants, not for the public, so they tend to describe the work more directly than press releases or community pages do.

## What is in this repository

| Path | Contents |
| --- | --- |
| `data/listings.csv` | One row per listing: company, title, location, dates, salary, source, verification status |
| `data/coding_sheet.csv` | One row per listing, empty coding columns (filled during analysis) |
| `docs/data_dictionary.md` | Definition of every column in both files |
| `docs/codebook_v04.md` | Current working codebook (v0.4, 7 December 2026); older versions retained |
| `docs/coding_workflow_v04.md` | Source verification, sentence segmentation, human pilot and reliability workflow |
| `docs/capture_protocol.md` | How listings are found, verified, captured and archived |
| `excerpts/` | Short quoted excerpts from postings, one file per listing (added at capture) |
| `captures/full_text/` | Full posting captures. Kept locally and not published; see "Access to full texts" |
| `data/geography/` | The same records split by advertised geography (U.S., outside the U.S., cross-border, unknown), with a crosswalk, a U.S. detail table, an evidence table and a requisition match review |
| `docs/us_first_protocol.md` | Rules for the U.S.-first analysis |
| `docs/corrections_v051.csv` | Every correction made in v0.5.1, with the reason |
| `docs/candidate_review_v04.csv` | Leads reviewed but not added, and why |
| `scripts/build_listings.py` | Builds the two data files from the collection record |
| `scripts/apply_v04.py`, `scripts/apply_v051.py`, `scripts/apply_v06.py`, `scripts/apply_v07.py` | Add later records and corrections, and rebuild the geography files |
| `scripts/validate.py` | Structural checks on the data files |

Additional v0.4 evidence and pending identity decisions: `docs/candidate_review_v04.csv`; reproducible additions: `metadata_v04_additions.csv`.

## Scope

- **Included:** advertisements for roles whose main purpose is relations with communities that host, or may host, data centers. Titles vary: community engagement, community affairs, community relations, community development, public affairs.
- **Companies:** firms that build or operate data centers for AI and cloud computing, including smaller developers.
- **Period:** postings listed between January 2024 and December 2026.
- **Geography:** United States, with listings elsewhere recorded and flagged.
- **Unit of analysis:** one advertisement for one role. A posting that covers several locations counts once.

## Limits

- The corpus is a purposive collection, not a census or a random sample. It supports claims about how these companies describe the work. It does not support claims about how common such roles are, or about what happens in host communities.
- Most rows currently come from job board mirrors, which often paraphrase. A row is suitable for quotation or coding only once its text has been captured from the company's own posting.
- Postings are edited and removed without notice. Each row records when it was first recorded and last checked.

## Access to full texts

Posting texts are written and owned by the companies. This repository publishes metadata, coding and short excerpts. Full captures are kept in a private archive and can be shared with researchers on request for verification.

## Reproducing the data files

```
python scripts/build_listings.py data
python scripts/apply_v04.py
python scripts/validate.py data
```

## Disclosure

Data collection and file preparation were assisted by Claude, an AI model made by Anthropic. Anthropic is one of the companies in the corpus. Version 0.4 source discovery and file preparation were also assisted by ChatGPT (OpenAI). All listings, coding decisions and interpretations are the author's responsibility.

## Author and citation

Endalkachew H. Chala, Community Fellow, Center for an Informed Public, University of Washington. ORCID [0000-0001-6210-6706](https://orcid.org/0000-0001-6210-6706).

See `CITATION.cff`. Data and documentation are licensed under CC BY 4.0 (`LICENSE-DATA.md`); the scripts are licensed under the MIT License (`LICENSE`). The job postings themselves belong to the companies that published them.

## v0.5 U.S.-first study
43 candidate records; 35 US-only, 6 non-US, 1 cross-border, 1 unknown (see geography crosswalk for authoritative counts). Two new employer requisitions; no new full-text captures. See `data/geography/` and `docs/us_first_protocol.md`. Older counts above refer to v0.4.

## Working codebook and coding readiness (9 December 2026)

Version 0.4 is the working codebook; the data release remains v0.8 plus unreleased changes. Eight U.S. mining comparison postings from five companies are documented in `docs/comparison_set.md`. The v0.4 blank posting-level sheets cover all 34 captured data-center postings and all eight comparison postings. See `docs/coding_workflow_v04.md` for the source audit, mining section review, sentence-level packet builder and proposed independent human reliability sample. No source re-verification, final v0.4 sentence counts, completed human codes or reliability coefficients are claimed. The original full-text archive must be restored locally. The 870 main paragraph/list-item rows and 372 comparison line rows are legacy indexes, not v0.4 sentence counts. Legacy coding files and AI pilot remain intact.
