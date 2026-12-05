# Codebook

Version 0.1, 4 December 2026. Draft: categories will be revised after a pilot on the first ten captured postings, and the revision recorded in `CHANGELOG.md`.

## General rules

1. Code only from the full text of the company's own posting. Do not code from mirrors or summaries.
2. Code what the text says. Do not infer intent.
3. A code is present (`1`) only if a specific passage supports it. Record the best supporting passage in `key_excerpt`.
4. Codes are independent and can co-occur.
5. Where the text is ambiguous, code `0` and explain in `coder_notes`.

## 1. Organizational placement (`org_placement`)

The team or function the role is described as belonging to. One value.

| Value | Use when the posting places the role in |
| --- | --- |
| `public_policy` | Public policy or government affairs |
| `legal` | Legal, or legal and government affairs combined |
| `communications` | Communications, public relations, marketing |
| `operations` | Data center operations, infrastructure, site development |
| `philanthropy` | Corporate giving, social impact, corporate responsibility |
| `other` | Another named function (name it in notes) |
| `not_stated` | No placement given |

## 2. Stated purpose

Each is coded `1` or `0`.

| Column | Present when the posting describes the role's purpose in terms of |
| --- | --- |
| `purpose_risk` | Identifying, reporting, reducing or managing risk to the company or its projects |
| `purpose_trust` | Building or maintaining trust, credibility or relationships as a goal in itself |
| `purpose_benefit` | Delivering benefits to the community (grants, jobs, education, local investment) |
| `purpose_license` | "Social license", "license to operate", or equivalent wording about community acceptance as a condition of operating |
| `purpose_reputation` | Protecting or improving the company's reputation or brand |

## 3. Stakeholders named (`stakeholders_named`)

List every group the posting names as someone the role engages with.

`elected_officials`; `regulators_planning_bodies`; `schools_colleges`; `nonprofits_civil_society`; `local_businesses`; `utilities`; `residents`; `tribal_governments`; `media`; `opposition_or_advocacy_groups`; `other`

## 4. Experience required (`experience_required`)

List every background named in minimum or preferred qualifications.

`government_relations`; `public_relations_communications`; `community_organizing`; `philanthropy_csr`; `energy_utilities_extractive`; `data_center_industry`; `political_campaigns`; `economic_development`; `other`

`energy_utilities_extractive` covers experience in energy, utilities, mining, oil and gas, pipelines or other infrastructure siting.

## 5. Duties

| Column | Present when the posting assigns the role |
| --- | --- |
| `monitoring_duty` | Tracking or reporting community sentiment, local politics, advocacy activity or emerging issues |
| `opposition_language` | Responding to, anticipating, or reducing opposition, objection or controversy |
| `media_spokesperson_duty` | Speaking for the company in public forums, hearings or media |

## 6. Absences (`absences_noted`)

List each item that the posting does not mention anywhere.

`disclosure`: sharing information with the community about water use, energy use, emissions, tax terms or other project impacts.
`accountability`: any mechanism by which the community can hold the company to commitments (agreements, grievance processes, reporting back).
`community_decision_rights`: any role for community input in changing or stopping a project.

An absence is coded only after reading the whole posting.

## Reliability

A second coder will independently code a subset of postings. Agreement will be reported per code, with the subset size and how disagreements were resolved.
