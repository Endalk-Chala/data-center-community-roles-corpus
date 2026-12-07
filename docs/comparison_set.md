# Comparison set: mining company community roles

Status: first pass, 6 December 2026. Eight postings. Not yet part of a tagged version.

## Purpose

The main set holds community engagement and community relations postings from AI and data center companies. This set holds postings for the equivalent roles at mining companies, so the two can be read side by side with the same rules. It makes no claim about either sector on its own.

## What is in it

| ID | Company | Title | Location | Dated | Source |
|---|---|---|---|---|---|
| C001 | Freeport-McMoRan | Manager Social Performance | Morenci, AZ | live 6 Dec 2026 | live official page |
| C002 | Rio Tinto (Resolution Copper) | Senior Manager, Communities and Social Performance and Permitting | Superior, AZ | posted about 27 Nov 2026 | live official page |
| C003 | Kinross Gold | Community Relations Specialist | Fort Knox, AK | posted 17 Sep 2026 | archive snapshot, 22 Sep 2026 |
| C004 | Newmont | Social Performance Senior Manager | Denver, CO | posted 2 Apr 2024 | archive snapshot, 12 Apr 2024 |
| C005 | Teck (Red Dog) | Community and Regional Affairs Coordinator | Red Dog, AK | closed 12 Aug 2024 | archive snapshot, 6 Aug 2024 |
| C006 | Teck / NewRange Copper Nickel | Community Affairs Manager | Babbitt, MN | closed 12 Jun 2023 | archive snapshot, 2 Jun 2023 |
| C007 | Kinross Gold (Kettle River) | External Relations Superintendent | Republic, WA | posted 23 May 2023 | archive snapshot, 4 Jun 2023 |
| C008 | Freeport-McMoRan | Manager Social Performance | Green Valley, AZ | archived 7 Dec 2023 | archive snapshot, 7 Dec 2023 |

Files: `data/comparison/listings.csv`, `term_flags.csv`, `segments_index.csv`, `term_comparison.csv`; `metadata_comparison.csv`; `scripts/build_comparison.py`. Posting texts and the text-bearing segment table are private (`captures/comparison/`), as in the main set.

## How postings were found

1. Employer job boards searched on 6 December 2026: Freeport-McMoRan (141 open jobs, one match), Rio Tinto (177, one match), Enbridge (46, none), TC Energy (39, none). The Newmont and Barrick board addresses tried did not resolve to a searchable list.
2. Internet Archive index (CDX) of official job-posting addresses, captures from 2024 onward, filtered on title words (community, social performance, social responsibility, stakeholder, Native American, external affairs or relations, public affairs): jobs.fcx.com, jobs.teck.com, jobs.kinross.com, jobs.newmont.com, jobs.exxonmobil.com. For each U.S. match, the archived copies were opened; a posting was kept only if a copy held the full posting text. Where the first copy was a "position has been filled" page, earlier copies were checked, which is why three postings date from 2023.
3. Kept: U.S. locations, non-intern roles. Not kept: postings outside the U.S., internships and co-op terms, and ten U.S. postings whose archived copies held no posting text (Teck Anchorage and Red Dog liaison roles, Kinross Tetlin/Tok, Freeport Phoenix Native American affairs).

## Capture

Same method as the main set: the visible page text is split into lines, whitespace is collapsed, empty lines are dropped, a stated slice is taken (`slice_rule` in the listings table), and a SHA-256 checksum computed in the browser is compared with the checksum of the saved file. All eight match. For archive-sourced rows the text was read from the Internet Archive copy of the employer's own page, not from a job aggregator.

## Limits

- Eight postings from five companies is a starting point, not a sample. Shares in `term_comparison.csv` are descriptive only.
- The two sets differ in time. The main set was captured live in late 2026; six of the eight comparison postings are archive copies from 2023 to 2026. Wording may have changed since.
- The set is all metal mining. Oil, gas and pipeline boards searched had no matching open roles; none are included.
- Slices are whole postings including company boilerplate and benefits text, and are not split into the main set's four sections. Term counts are therefore whole-text counts on both sides of `term_comparison.csv`.
- The main term dictionary was written from data center postings. Its patterns under-read mining wording (for example, media duties in C003 and C007 are not matched by the spokesperson pattern), and two of the six permitting matches (C003, C007) are the phrase "US work permit required". `docs/term_dictionary_comparison_additions.csv` adds eight terms from extractive-sector vocabulary; they are reported in the same table and marked.
- Archive status: C001's 7 Dec 2026 (UTC) snapshot holds the text. C002's snapshot is an error page; a PDF of the live page is needed before the posting's 22 December 2026 end date.
- C007's title is above the captured slice and is taken from the page title.
