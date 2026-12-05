# Codebook, version 0.2 (draft for review)

5 December 2026. This draft replaces version 0.1 once it has been piloted and revised. Nothing has been coded with it yet.

## 1. What the codebook is for

Working question: do community engagement roles in the AI data center industry perform public relations functions, and how far do they resemble the "social license to operate" model of the extractive industries?

Research questions and the codes that answer them:

| Research question | Codes |
|---|---|
| RQ1. What purposes do the postings state for community engagement? | Section 5 (posting level) |
| RQ2. Which duties are public relations functions and which are community-directed? | Sections 3.1 to 3.4 (segment level) |
| RQ3. Where do the roles sit in the organization, and what backgrounds do they ask for? | Sections 3.5 and 4 |
| RQ4. How do the postings compare with community relations postings in mining and energy? | The whole codebook, applied unchanged to the comparison set |

### A design rule: the thesis must be able to fail

Public relations scholarship treats relationship building itself as public relations (Ledingham & Bruning, 2000; Taylor & Kent, 2014). If every relationship duty counts as PR, the answer to RQ2 is decided before coding starts. This codebook therefore separates two families of duties and lets the proportions speak:

- **Communication and reputation functions**: what the company says, how it is seen, and how it tracks and manages issues.
- **Community-directed functions**: material benefit, disclosure, and community influence over company decisions.

A posting dominated by the second family is evidence against the thesis and must be reported as such.

## 2. Units and general rules

**Units.** Segment-level codes apply to each row of `segments.csv` (one paragraph or list item). Posting-level codes apply once per posting. Rows marked `is_subheading = yes` are not coded.

**Which segments get which codes.** Responsibilities and role-description segments: Sections 3.1 to 3.4. Qualification segments: Section 3.5 only.

**Rules.**

1. Code only from the captured text of the company's own posting.
2. Code what the segment says. Do not infer intent, and do not use knowledge of the company.
3. Company boilerplate (mission statements, benefits, legal notices) is not coded. Mark it `boilerplate`.
4. When a segment contains two duties, give the first-named duty as `function_primary` and the other as `function_secondary`.
5. When unsure between two codes, choose the more specific one and write a note. When a segment fits none, use `other` and write a note. Notes drive the revision after the pilot.
6. Shared templates: code each segment independently even when the same text recurs. Identical text must receive identical codes; check this with the `text_sha1` column before finalizing.

## 3. Segment-level codes

### 3.1 Function (`function_primary`, `function_secondary`)

One value each. `function_secondary` may be blank.

**Family A. Communication and reputation functions**

| Value | Use when the segment assigns | Typical wording |
|---|---|---|
| `media_relations` | Dealing with journalists or news media, or producing media materials | media interviews, local media engagement, press materials |
| `public_representation` | Speaking for the company in person before public audiences | spokesperson, represent the company at hearings, town halls, forums |
| `messaging_content` | Producing or controlling what the company says | talking points, FAQs, narrative, storytelling, newsletters, "educate" communities about the company's role |
| `issues_management` | Anticipating, escalating or responding to concerns, controversy, opposition or crises | issues management, escalation point, reduce risk of opposition, crisis readiness |
| `monitoring_intelligence` | Tracking opinion, politics or stakeholders for the company's use | monitor sentiment, stakeholder map, landscape analysis, advise executives on risks |
| `reputation_management` | Protecting or improving reputation or brand, stated as such | brand reputation, reputational risk, reputation management |
| `government_relations` | Engaging elected officials, regulators or agencies, including support for permits and approvals | local officials, permitting, zoning, planning approvals |
| `relationship_building` | Building or keeping relationships with community stakeholders, with no further duty stated | build trusted relationships with local leaders and organizations |

**Family B. Community-directed functions**

| Value | Use when the segment assigns | Typical wording |
|---|---|---|
| `community_investment` | Giving money, time or programs to the community | grants, sponsorships, volunteering, charitable activities, local programs |
| `workforce_education` | Jobs, training or education programs for local people | workforce pathways, skilling, schools partnerships |
| `benefit_agreements` | Negotiating, funding or administering formal commitments to a community | community benefits agreements, commitments ledger, payouts |
| `disclosure_reporting` | Giving the public information about impacts or about whether commitments were kept | publish yearly site reports, public transparency, report who received funds |
| `community_input` | Carrying community views into company decisions | represent community priorities in planning, integrate community priorities into development |

**Family C. Internal and other**

| Value | Use when the segment assigns |
|---|---|
| `internal_coordination` | Working with or advising internal teams, with no outward duty named |
| `program_management` | Budgets, vendors, planning, playbooks, measuring and reporting results inside the company |
| `people_management` | Hiring or leading staff |
| `role_overview` | A general description of the role with no specific duty |
| `boilerplate` | Company or legal text that is not about the role |
| `other` | None of the above (explain in notes) |

**Decision rules for hard cases**

- *"Educate local communities about the role and impact of our data centers"*: `messaging_content`. Informing is communication. It becomes `disclosure_reporting` only if the segment commits to specific impact information (water, energy, emissions, tax terms) or to reporting on commitments.
- *Measuring "impact"*: reporting results internally is `program_management`. Publishing them is `disclosure_reporting`.
- *Community assessments of new sites to identify risks*: `monitoring_intelligence`. The information is gathered for the company's use.
- *Relationships with officials* are `government_relations`; relationships with nonprofits, schools and residents are `relationship_building`.
- *A grant program described as building goodwill or reputation*: `community_investment` as primary (the duty), and code the stated aim in 3.2.

### 3.2 Stated beneficiary (`beneficiary`)

Whose interest the segment itself says the duty serves. One value.

| Value | Use when the segment names |
|---|---|
| `company` | A benefit to the company only: growth, delivery, risk reduction, reputation, business objectives |
| `community` | A benefit to the community only: needs, priorities, outcomes for local people |
| `both` | Both, in the same segment |
| `not_stated` | No beneficiary |

Rule: code only explicit wording. "Ensure initiatives are centered on community needs and accelerating business objectives" is `both`.

### 3.3 Direction of communication (`communication_direction`)

Adapted from the four models of public relations (Grunig & Hunt, 1984), which separate one-way from two-way communication and, within two-way, asymmetrical from symmetrical. One value.

| Value | Use when |
|---|---|
| `one_way` | The company informs, tells, educates or promotes; no listening is mentioned |
| `two_way_asymmetrical` | The company listens or gathers views, and the stated use is to shape its messaging, manage risk or win acceptance |
| `two_way_symmetrical` | Community views are said to change, or be able to change, what the company does |
| `not_applicable` | The segment is not about communication with the community |

Rule: "understand community needs" with no stated use is `two_way_asymmetrical` only if the same segment ties it to a company aim; otherwise write a note and code `two_way_asymmetrical` with `uncertain` in notes. Reserve `two_way_symmetrical` for segments that name an effect on company plans or decisions.

### 3.4 Level of participation offered (`participation_level`)

A simplified version of Arnstein's (1969) ladder of citizen participation. One value.

| Value | Use when the community is |
|---|---|
| `inform` | Told about plans or impacts |
| `consult` | Asked for views, with no stated power over the outcome |
| `partner` | Given a formal share in decisions or a binding agreement |
| `none` | Not offered any participation in this segment |

### 3.5 Experience sought (`experience_field`), qualification segments only

List every field named. Values: `public_relations_communications`; `media_spokesperson`; `government_relations_public_policy`; `community_relations_engagement`; `philanthropy_csr`; `economic_development`; `infrastructure_energy_utilities` (energy, utilities, large infrastructure, construction, capital-intensive industries); `extractive_industries` (mining, oil and gas, named as such); `data_center_industry`; `political_campaigns`; `program_project_management`; `legal_negotiation`; `sales_business_development`; `general` (degree, years, soft skills); `other`.

`extractive_industries` is kept separate from `infrastructure_energy_utilities` so that the comparison with mining does not rest on a broad category.

## 4. Posting-level codes: placement and role

### 4.1 Organizational placement (`org_placement`)

The team or function the posting places the role in. One value: `public_policy_government_affairs`; `communications_public_relations`; `corporate_affairs`; `infrastructure_operations` (data center, compute, infrastructure, site development); `philanthropy_social_impact`; `other` (name it); `not_stated`. Record the posting's own words in `org_placement_text`.

### 4.2 Role type (`role_type`)

After the manager and technician roles in public relations research (Dozier & Broom, 1995). `manager`: sets strategy, advises leadership, or leads staff. `technician`: carries out programs and produces materials. `mixed`.

### 4.3 Geographic scope (`geo_scope`)

`single_site`; `state_or_region`; `multi_state_or_national`; `international`; `not_stated`.

## 5. Posting-level codes: stated purpose

Each is `1` or `0`, coded from the role description and overview, with the supporting segment ID recorded.

| Column | Present when the posting states the role's purpose as |
|---|---|
| `purpose_growth` | Enabling, speeding or protecting the building or expansion of infrastructure |
| `purpose_risk` | Identifying, reducing or managing risk to the company or its projects |
| `purpose_reputation` | Protecting or improving reputation or brand |
| `purpose_trust` | Building trust, credibility or relationships |
| `purpose_benefit` | Delivering benefits to the community |
| `purpose_license` | Securing "license to operate" or "social license", in those words |
| `purpose_accountability` | Making the company answerable to the community: tracked commitments, public reporting, independent checks |

`purpose_license` is coded only on the explicit term. Related ideas are captured by the three elements that the social license literature treats as its building blocks, legitimacy, credibility and trust (Thomson & Boutilier, 2011), and by the finding that trust, procedural fairness and contact quality drive community acceptance (Moffat & Zhang, 2014):

| Column | Present when the posting refers to |
|---|---|
| `slo_acceptance` | Community acceptance, support or approval of the project as a goal |
| `slo_trust` | Trust as something to be earned or kept |
| `slo_fair_process` | Fair, early or transparent process in dealing with the community |

## 6. Posting-level codes: what is absent

Coded only after the whole posting has been read. `1` means absent.

| Column | Absent when the posting never mentions |
|---|---|
| `absent_disclosure` | Sharing information about water, energy, emissions, tax terms or other impacts |
| `absent_accountability` | Any way for the community to hold the company to commitments |
| `absent_decision_rights` | Any role for community input in changing or stopping a project |

## 7. Measures derived from the codes

Computed per posting, per template and per company, from responsibility segments only:

1. Share of segments in Family A, Family B and Family C.
2. Share of segments by `beneficiary`.
3. Share of communication segments by `communication_direction`.
4. Highest `participation_level` offered anywhere in the posting.

Report results by template as well as by posting, because postings of one company share wording (`template_group` in `postings.csv`).

## 8. Pilot and reliability

1. **Pilot.** Code one posting from each of six companies. Revise definitions where notes cluster. Record changes in `CHANGELOG.md`.
2. **Second coder.** An independent coder codes a sample of segments drawn across all template groups (suggested: one posting per template group).
3. **Agreement.** Report agreement per variable with a chance-corrected coefficient, the sample size, and how disagreements were resolved.
4. **Comparison set.** Code the mining and energy postings with this codebook unchanged, by coders who do not know which sector a segment comes from if that can be arranged.

## 9. Sources

Checked against publisher or index records on 4 and 5 December 2026:

- Arnstein, S. R. (1969). A ladder of citizen participation. *Journal of the American Institute of Planners, 35*(4), 216–224. https://doi.org/10.1080/01944366908977225
- Dozier, D. M., & Broom, G. M. (1995). Evolution of the manager role in public relations practice. *Journal of Public Relations Research, 7*(1), 3–26. https://doi.org/10.1207/s1532754xjprr0701_02
- Grunig, J. E., & Hunt, T. (1984). *Managing public relations*. Holt, Rinehart and Winston.
- Moffat, K., & Zhang, A. (2014). The paths to social licence to operate: An integrative model explaining community acceptance of mining. *Resources Policy, 39*, 61–70. https://doi.org/10.1016/j.resourpol.2013.11.003
- Taylor, M., & Kent, M. L. (2014). Dialogic engagement: Clarifying foundational concepts. *Journal of Public Relations Research, 26*(5), 384–398. https://doi.org/10.1080/1062726X.2014.956106
- Thomson, I., & Boutilier, R. G. (2011). Social license to operate. In P. Darling (Ed.), *SME mining engineering handbook* (pp. 1779–1796). Society for Mining, Metallurgy, and Exploration.

Seen only in other works' reference lists; confirm before citing:

- Ledingham, J. A., & Bruning, S. D. (Eds.). (2000). *Public relations as relationship management: A relational approach to the study and practice of public relations*. (Publisher and editors' initials to be confirmed.)

Still needed, not yet identified:

- A citable source for the list of public relations functions in Family A (a standard textbook or a published typology). The categories above follow common usage in the field and need a named source before the paper is submitted.
- A source for the chance-corrected agreement coefficient chosen.

## 10. What changed from version 0.1

- Coding moves from the posting to the segment for duties and qualifications.
- Duties are sorted into two families so that the main claim can be tested, not assumed.
- Three new segment codes come from the literature: beneficiary, direction of communication, level of participation.
- `purpose_growth` and `purpose_accountability` were added after reading the 34 captured postings.
- `energy_utilities_extractive` was split into `infrastructure_energy_utilities` and `extractive_industries`.
