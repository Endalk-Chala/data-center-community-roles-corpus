# Capture protocol

Version 0.1, 4 December 2026.

## 1. Finding listings

Search company careers pages and job boards for these title terms, combined with "data center" or "datacenter":

community engagement; community affairs; community relations; community development; public affairs; external affairs; local government relations

Record every search (date, site, terms, number of results) in `docs/search_log.md` so the collection can be repeated.

## 2. Recording a listing

Add one row to the collection record for each role, with the next unused `listing_id`. Record the source exactly as found, including whether it is the official page, a mirror or a secondary report.

A posting that names several locations is one listing. Separate postings of the same title for different locations are separate listings.

## 3. Verifying

Open the company's own careers page or applicant system and look for the role.

| Outcome | `verification_status` |
| --- | --- |
| Found, text matches what was recorded | `confirmed_listed` |
| Found, text differs from the mirror | `text_differs` (replace the summary with the official wording and note the difference) |
| Not found, though previously listed | `removed` (record the date noticed) |
| Not yet checked, or the official page cannot be reached | `unverified` |

Update `last_checked` every time.

## 4. Capturing the full text

For each listing found on an official page, on the same day:

1. Save the full page as a PDF or full-page screenshot.
2. Save the posting text as plain text.
3. Name both files `<listing_id>_<company>_<YYYY-MM-DD>` and place them in `captures/full_text/`.
4. Record the job ID and the exact URL.
5. Where the page allows it, also save a copy to the Internet Archive and note the archive link.
6. Set `full_text_captured` to `yes` and fill `capture_file`.

If the official page cannot be opened by automated tools, capture it by hand from a browser. Note in the row how the capture was made.

## 5. Excerpts

For each captured listing, add a short file to `excerpts/` named `<listing_id>.md` containing only the passages used as evidence, each in quotation marks with the section of the posting it came from. Keep excerpts brief.

## 6. Re-checking

Re-check every listing monthly until the collection closes. A listing that disappears stays in the corpus with status `removed`.

## 7. What is published

Published: `data/`, `docs/`, `excerpts/`, `scripts/`.
Not published: `captures/full_text/` (excluded by `.gitignore`).
