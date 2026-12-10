# Data dictionary

## data/listings.csv

| Column | Type | Definition |
| --- | --- | --- |
| `listing_id` | text | Stable identifier, `L001` onward, assigned in order of recording. Never reused. |
| `company` | text | Hiring company as named in the posting. |
| `title` | text | Job title as posted. |
| `location` | text | Location or locations as posted. |
| `geography` | text | Country or region: `US`, `Canada`, `Australia`, `Asia Pacific`, or `Not stated`. Multiple values separated by semicolons. |
| `date_listed` | date (YYYY-MM-DD) | Date the posting was listed, where a source shows one. Blank if unknown. |
| `salary_min_usd`, `salary_max_usd` | integer | Posted annual base salary range in US dollars. Blank if not posted or not seen. |
| `verification_status` | category | `confirmed_listed`: seen on the company's own careers page. `unverified`: known only from a mirror or secondary report. `removed`: previously recorded, no longer on the official page. `text_differs`: official text differs from the mirror text first recorded. |
| `source_type` | category | `official` (company careers page or its applicant system, opened directly), `search index` (a search engine's copy of the official page, where the page itself could not be opened), `mirror` (third-party job board or social post), `secondary report` (news coverage of a posting). |
| `source_name` | text | Name of the page the row was recorded from. |
| `source_url` | URL | Link to that page. |
| `summary` | text | Short description of what the listing shows. Quoted words are verbatim from the source named; everything else is paraphrase. |
| `notes` | text | Caveats, open checks, related coverage. |
| `first_recorded` | date | Date the row was first added. |
| `last_checked` | date | Date the source was last checked. |
| `full_text_captured` | `yes` / `no` | Whether the full posting text has been archived from the official page. |
| `capture_file` | text | File name of the capture in the private archive, once made. |
| `job_id` | text | The company's own identifier for the posting, where shown. |
| `official_url` | URL | Address of the posting on the company's careers page or applicant system. |
| `archive_url` | URL | Internet Archive (Wayback Machine) snapshot of the official page. |

## data/coding_sheet.csv

One row per listing. Coding is done only on rows with `full_text_captured = yes`. Categories and rules are in `codebook.md`.

| Column | Values |
| --- | --- |
| `listing_id` | Matches `listings.csv`. |
| `coder` | Initials of the coder. |
| `date_coded` | Date (YYYY-MM-DD). |
| `org_placement` | Team or function the role sits under. |
| `purpose_risk`, `purpose_trust`, `purpose_benefit`, `purpose_license`, `purpose_reputation` | `1` present, `0` absent. |
| `stakeholders_named` | Semicolon-separated list from the codebook categories. |
| `experience_required` | Semicolon-separated list from the codebook categories. |
| `monitoring_duty` | `1` / `0`. |
| `opposition_language` | `1` / `0`. |
| `media_spokesperson_duty` | `1` / `0`. |
| `absences_noted` | Semicolon-separated list from the codebook categories. |
| `key_excerpt` | One short verbatim excerpt that best supports the coding. |
| `coder_notes` | Free text. |

## data/postings_fields.csv

One row per posting whose full text has been captured from the official page. Derived fields only; no posting text.

| Column | Definition |
| --- | --- |
| `listing_id`, `company`, `title`, `location_as_posted` | As in the posting. |
| `official_url`, `job_id` | Official address and identifier. |
| `date_captured` | Date the text was taken from the live page. |
| `archive_url`, `archive_snapshot_date` | Internet Archive snapshot and its date. A snapshot dated earlier than the capture is an existing archive copy. |
| `team_as_stated` | Team the posting says the role joins. |
| `salary_text`, `salary_min`, `salary_max`, `salary_currency` | Posted salary range. Blank if none shown. |
| `travel_percent` | Maximum travel share stated. |
| `n_responsibilities`, `n_min_quals`, `n_pref_quals` | Number of items in each section. |
| `word_count` | Words in the captured text (title through salary line). |
| `text_sha256` | SHA-256 of the captured text with whitespace collapsed. |
| `matches_live_page` | `yes` if that checksum equals the one computed in the browser from the live page. |

## captures/postings_full_text.csv (private)

The same rows with five text columns added: `about_role`, `responsibilities`, `minimum_qualifications`, `preferred_qualifications`, `full_text`. Not published.

## data/geography/

Records split by advertised geography. These are provisional classifications of where a role is advertised, not verified statements of the territory it covers.

| File | Contents |
| --- | --- |
| `US_listings.csv`, `non_US_listings.csv`, `cross_border_listings.csv`, `unknown_listings.csv` | Rows of `listings.csv` for each group, same columns. A file with only a header means no record is in that group. |
| `*_coding_sheet.csv` | Matching rows of the coding sheet. |
| `geography_crosswalk.csv` | One row per record with its group and counting status (columns below). |
| `us_existing_detail.csv` | U.S. records joined to `postings_fields.csv`. Capture columns are blank for records without a captured text. Columns ending `_capture` come from the captured posting. |
| `us_deep_extraction_template.csv` | Empty template for detailed U.S. coding. |
| `us_official_evidence_2026-12-04.csv` | Paraphrased observations from official pages opened on that date. Not posting text, and not coded data. |
| `us_requisition_match_review.csv` | Possible matches between records and official job IDs, awaiting resolution. |

Crosswalk columns beyond those in `listings.csv`:

| Column | Definition |
| --- | --- |
| `study_group` | `US` (geography is exactly US), `non_US`, `cross_border` (US plus another country), `unknown` (not stated). Derived from `geography`. |
| `unit_status` | `candidate_advertisement`, or `deduplication_or_aggregation_review` where the row may duplicate another or bundles several listings. |
| `mandate_scope` | Territory the role is responsible for, where an official text states it; otherwise `not yet coded`. |

## docs/corrections_v051.csv

`listing_id`, `field`, `new_value`, `reason`: one row per corrected cell. Applied by `scripts/apply_v051.py`.

## docs/candidate_review_v04.csv

Leads examined during collection: `existing_listing_id` (if it may match a record), `company`, `candidate_job_id`, `candidate_url`, `decision` (`likely_existing`, `existing_overlap`, `unresolved`, `scope_pending`), `evidence_and_next_step`.

## docs/updates_v06.csv

One row per cell changed in `listings.csv` for v0.6: `listing_id`, `field`, `new_value`, `reason`. Applied by `scripts/apply_v06.py`, which also adds the rows in `metadata_v06_additions.csv` and marks the ten v0.6 captures (capture file, job ID, official address, archive address).

Note on `data/postings_fields.csv` for Amazon and Google rows: `location_as_posted` is the location block of the page; `salary_text` is the salary line or lines as posted; for Amazon, `salary_min` and `salary_max` are the lowest and highest figures across the locations that state a range. Google's Sweden posting states its range in Swedish kronor (`salary_currency` = SEK). Google capture texts keep the interface labels the page shows as text (for example `share`, `place`, `bar_chart`).

## docs/updates_v07.csv

Same layout as `updates_v06.csv`. Two special values of `field` do not name a column: `official_site_check` and `note_append`. Both append `new_value` to the row's `notes`. Applied by `scripts/apply_v07.py`, which also adds the rows in `metadata_v07_additions.csv`.

`date_listed` values added in v0.7 come from the employer's own job board (Greenhouse `first_published`, Amazon `posted_date`, Ashby `publishedAt`, the "Date posted" line on Microsoft pages, the "Posting Date" line on Oracle pages). For Microsoft rows in `data/postings_fields.csv`, `team_as_stated` holds the page's Profession and Discipline, and `travel_percent` holds the page's Travel line as text.

## data/structured/ (v0.8)

Built by `scripts/build_structured.py` from the 34 captured postings. Every value is derived by rule from the captured text or copied from `listings.csv`. None is a coded judgment.

### postings.csv (one row per captured posting)

| Column | Meaning |
|---|---|
| `listing_id`, `company`, `title` | As in `listings.csv`; title as posted. |
| `seniority_from_title` | Keyword in the title: head, director, senior manager, senior, lead, manager. |
| `country_or_region`, `is_us` | From `geography` in `listings.csv`. |
| `us_states`, `n_us_states` | State codes found in the posted location, the title, or the listing's location. Blank for regional postings that name no state (OpenAI Southeast). |
| `location_as_posted` | Location text of the page. |
| `remote_mentioned` | yes if the word "remote" appears in the location or the opening of the page. |
| `team_as_stated` | Team wording of the page. For Microsoft, the page's Profession and Discipline. |
| `job_id` | Employer's job or requisition number. |
| `date_posted`, `date_posted_source` | Posting date and where it came from: `employer job board`, or `earlier collection, source not confirmed` (Meta). Blank where the page shows no date. |
| `date_captured`, `days_posted_at_capture` | Capture date and days between posting and capture. |
| `salary_min`, `salary_max`, `salary_currency`, `salary_midpoint` | Stated base range in the stated currency. Not converted. |
| `travel_as_stated` | Travel wording or percentage as posted. |
| `min_years_experience_stated` | Largest "N years" figure in the minimum qualifications. Blank if none is stated. |
| `degree_mentioned` | yes if a degree is mentioned anywhere in the text. |
| `word_count_full`, `word_count_role_sections` | Words in the whole capture, and in the four role sections only. |
| `n_about_paragraphs`, `n_responsibilities`, `n_min_quals`, `n_pref_quals` | Number of paragraphs or list items in each section, subheadings included. |
| `template_group`, `template_group_size` | Postings of one company whose role sections share at least 60% of their five-word sequences. A measure of shared wording, for deciding how many independent documents the corpus holds. |
| `official_url`, `archive_url` | Addresses of the page and its Internet Archive snapshot. |
| `archive_text_status` | `checked_present`, `checked_absent`, `checked_source_only` for snapshots that were opened; `unchecked` otherwise. `archive_note_for_site` gives the result for the checked snapshot of the same site. |
| `text_sha256`, `matches_live_page` | Checksum of the capture and whether it matched the live page. |

### term_flags.csv (one row per captured posting)

For each term in `docs/term_dictionary.csv` there are two columns: the number of matches in the whole capture, and the number in the four role sections (`_in_role_sections`), which leaves out company boilerplate. These are keyword counts for exploration and for checking coding. A match does not show how a word is used.

### segments_index.csv (one row per paragraph or list item)

`segment_id` (listing ID plus position), `listing_id`, `company`, `section` (about, responsibilities, minimum_qualifications, preferred_qualifications), `position_in_section`, `is_subheading` (short unpunctuated lines inside a section), `n_words`, `text_sha1` (first 12 characters, to match rows to the private file). The text itself is in the private file `captures/segments.csv`, which is the natural unit for coding.

Section boundaries follow each employer's own headings. Oracle lists only preferred qualifications. OpenAI lists one set of qualifications, recorded as minimum.

## v0.4 coding infrastructure (9 December 2026)

`data/structured/posting_coding_sheet_v04.csv` and `data/comparison/posting_coding_sheet_v04.csv`: one blank row per captured posting. `posting_id` retains L/C identifier; `sector`, company, title, `template_group`, `us_scope` and `scope_review` are metadata, not coding judgments; mining template group is blank (not inferred). `scope_review` marks candidates or documented unresolved identity/adjacent-role review, not inclusion decisions. All substantive fields use `docs/codebook_v04.md` sections 4–6. `coding_status`, coder, coder_type, date_coded and coder_notes document provenance. `supporting_segment_ids` references new unit IDs; blank means not yet coded. No zeroes imputed.

`source_audit_v04.csv`: expected SHA-256 and existing archive status from capture metadata, plus local verification status; pending means no independent verification in this update. `section_map_v04.csv`: old mining segment ID, posting ID, line and hash plus blank section/subheading decisions and review status, reviewer, notes. `sample_plan_v04.csv`: proposed pilot and holdout flags, with reasons and scope caveats. These are not coding results.

The private builder writes `unit_id` (parent segment ID plus alphabetic suffix), `parent_segment_id`, `posting_id`, section, unit_number, unit_sha256, and text in coder packets. The text-free private index includes n_words. Unit coding columns correspond to sections 3.1–3.9 of v0.4. Qualification units use experience_field (semicolon-separated) and degree_fields_text only; role descriptions and responsibilities use function and other applicable variables. No headings/boilerplate are coded. Free text evidence fields remain private. The original segment index remains an immutable parent crosswalk, not the final coding unit. See workflow for review and reliability rules.
