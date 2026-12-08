# Codebook, version 0.4

> **Version 0.4, 7 December 2026.** This version adds four variables to version 0.3 so that every dimension of the theoretical framework has a measure: `engagement_purpose` and `internal_change` at unit level (Sections 3.8 and 3.9), and `reports_to_text` and `decision_authority` at posting level (Sections 4.6 and 4.7). Nothing else is changed. Adopted by the researcher on 7 December 2026 as the working codebook. No human coding had been done under version 0.3 when these were added, and version 0.4 has not been piloted.

6 December 2026. This version revises version 0.2 after two things: the pilot coding of six data center postings (`docs/pilot/pilot_notes_2026-12-04.md`) and a first reading of the eight mining postings in the comparison set (`docs/comparison_set.md`). Adopted by the researcher on 6 December 2026 as the working codebook. Nothing has been coded with it yet, and it has not been piloted; changes after piloting will be issued as a new version. Section 11 lists every change. Five placement decisions were settled on 6 December against the literature; the reasoning is in `docs/codebook_v03_decisions.md`.

## 1. What the codebook is for

Working question: do community engagement roles in the AI data center industry perform public relations functions, and how far do they resemble the "social license to operate" model of the mining industry?

| Research question | Codes |
|---|---|
| RQ1. What purposes do the postings state for community engagement? | Section 5 |
| RQ2. Which duties are communication and reputation functions and which are community-directed? | Sections 3.1 to 3.6 |
| RQ3. Where do the roles sit in the organization, and what backgrounds do they ask for? | Sections 3.7 and 4 |
| RQ4. How do the postings compare with community relations postings in mining? | The whole codebook, applied unchanged to the comparison set |

### Design rule 1: the thesis must be able to fail

Public relations scholarship defines the field as the management of relationships between an organization and its publics (Hutton, 1999; Ledingham, 2003), and lists community relations, government relations and strategic philanthropy among its functions. Under that definition every duty in these postings is public relations, and the answer to RQ2 is decided before coding starts. The codebook therefore does not test the postings against the field's definition of itself. It uses a narrower contrast taken from research on mining: Kemp and Owen (2018) argue that community relations and public relations have different purposes, the first directed at outcomes for affected people and the second at how the company is seen, and that the industry often conflates them. The codebook keeps three groups of outward-facing duties apart:

- **A1. Communication and reputation functions**: what the company says, how it is seen, and how it tracks and manages issues.
- **A2. Relational functions**: relationships with community stakeholders and with government, where no further duty is stated.
- **B. Community-directed functions**: material benefit, disclosure, management of impacts on the community, and community influence over company decisions.

The headline comparison is A1 against B. A2 is reported as its own group and enters only a sensitivity check (A1 plus A2 against B), because a relationship duty with no stated content cannot be assigned to either purpose. A posting dominated by B is evidence against the thesis and is reported as such.

### Design rule 2: the codebook must not favor either sector

Version 0.2 was written from data center postings. Mining postings use a different vocabulary (social performance, social investment, grievance, impact assessment, named standards). Version 0.3 adds codes for those duties so that mining postings are not pushed into `other`, and so that a difference between the sectors is not produced by the instrument.

### Scope of the comparison

The comparison is with mining, not with the extractive industries as a whole. The comparison set holds mining postings only, and the social license literature the codebook draws on is about mining. Oil and gas are outside the claim. The experience field `extractive_industries` keeps its broader name because it records what a posting asks for, which can include oil and gas.

## 2. Units and general rules

**Units.** Segment-level codes apply to one paragraph or list item. Posting-level codes apply once per posting. Subheadings are not coded.

**Sentence units (new).** Several postings, mostly in the comparison set, give duties as long paragraphs, so paragraphs and list items are not comparable units. In responsibilities and role-description sections the coding unit is the sentence: every paragraph or list item is split at sentence-ending punctuation and at semicolons, by script, before coding (`L018-004a`, `L018-004b`). A list item of one sentence is one unit. This follows the advice to segment by a syntactic rule that does not depend on the coding categories and to keep segmentation separate from coding (Strijbos et al., 2006). Because the split is mechanical, coders do not decide unit boundaries. Qualification segments are not split.

**Sections for the comparison set (new).** Comparison postings were captured as whole pages. Before coding, each line is assigned to one of the main set's sections (`about`, `responsibilities`, `minimum_qualifications`, `preferred_qualifications`) or to `boilerplate`, using the posting's own headings. Where a posting has one qualifications list, use `minimum_qualifications`.

**Which segments get which codes.** Responsibilities and role-description segments: Sections 3.1 to 3.6. Qualification segments: Section 3.7 only.

**Rules.**

1. Code only from the captured text of the company's own posting.
2. Code what the segment says. Do not infer intent, and do not use knowledge of the company or the sector.
3. Company boilerplate (mission statements, benefits, legal notices) is marked `boilerplate` and not coded further.
4. When a segment contains two duties, the first-named duty is `function_primary` and the other is `function_secondary`.
5. **Overview paragraphs (revised).** A role-description paragraph is read in full. If it names specific duties, code them sentence by sentence. If it names none, code `role_overview`. Role-description segments are excluded from the shares in Section 8 and reported separately, because they restate the duties listed below them.
6. When unsure between two codes, choose the more specific one and write a note. When a segment fits none, use `other` and write a note.
7. Identical text must receive identical codes; check with the `text_sha1` column before finalizing.

## 3. Segment-level codes

### 3.1 Function (`function_primary`, `function_secondary`)

One value each. `function_secondary` may be blank.

**A1. Communication and reputation functions**

| Value | Use when the segment assigns | Typical wording |
|---|---|---|
| `media_relations` | Dealing with journalists or news media, or producing media materials | media interviews, media inquiries, press releases, media contact lists |
| `public_representation` | Speaking for the company in person before public audiences or in outside bodies | spokesperson, represent the company at hearings, town halls, associations, committees |
| `messaging_content` | Producing or controlling what the company says, in any channel | talking points, key messaging, fact sheets, newsletters, social media, advertising, storytelling, "educate" communities |
| `events_outreach` (new) | Organizing events, tours or visits that put the company in front of the community | special events, site tours, community visits, "opportunities for positive exposure" |
| `issues_management` | Anticipating, escalating or responding to concerns, controversy, opposition or crises | issues management, escalation point, reduce risk of opposition, crisis communications |
| `monitoring_intelligence` | Tracking opinion, politics or stakeholders for the company's use | monitor sentiment, stakeholder map, risk profile, opinion surveys, advise executives on risks |
| `reputation_management` | Protecting or improving reputation or brand, stated as such | brand reputation, reputational risk, promote and protect the reputation |

**A2. Relational functions**

| Value | Use when the segment assigns | Typical wording |
|---|---|---|
| `relationship_building` | Building or keeping relationships with community stakeholders, with no further duty stated | build trusted relationships with local leaders and organizations |
| `government_relations` | Engaging elected officials, regulators or agencies, including support for permits and approvals | local officials, permitting, zoning, legislative issues, policy positions |

**B. Community-directed functions**

| Value | Use when the segment assigns | Typical wording |
|---|---|---|
| `community_investment` | Giving money, time or programs to the community | grants, sponsorships, volunteering, social investment, community investment fund |
| `workforce_education` | Jobs, training, local hiring or education programs for local people | workforce pathways, skilling, local content, school partnerships |
| `benefit_agreements` | Negotiating, funding or administering formal commitments to a community | community benefits agreements, collaboration agreements, commitments ledger |
| `disclosure_reporting` | Giving the public specific information about impacts, or about whether commitments were kept | publish site reports, public transparency reports, report who received funds |
| `community_input` | Carrying community views into company decisions | represent community priorities in planning, investments "based on stakeholder input" |
| `impact_management` (new) | Identifying or reducing the project's effects on the community | social impact assessment, baseline studies of community needs, mitigation, cultural heritage |
| `grievance_handling` (new) | Receiving and answering community complaints through a stated channel | grievance process, grievance officer, respond to community concerns and requests |
| `fair_process` (new) | A stated practice in how the company deals with the community | engage early, share information "at the earliest possible stage", consultation before decisions |

**C. Internal and other**

| Value | Use when the segment assigns |
|---|---|
| `engagement_planning` (new) | Writing or running an engagement strategy or plan, with no content stated |
| `social_risk_undifferentiated` (new) | Identifying or managing "social risk", "risks and impacts" or similar, where the segment does not say whether the risk is to the company or to people |
| `internal_coordination` | Working with or advising internal teams, with no outward duty named |
| `program_management` | Budgets, vendors, playbooks, standards compliance, measuring and reporting results inside the company |
| `people_management` | Hiring or leading staff |
| `logistics_conditions` (new) | Travel, presence on site, schedule, safety rules, licences, "other duties as assigned" |
| `role_overview` | A general description of the role with no specific duty |
| `boilerplate` | Company or legal text that is not about the role |
| `other` | None of the above (explain in notes) |

**Decision rules for hard cases**

- **Risk to the company or impact on the community.** This is the main line between A1 and B, and it follows the distinction between business risk (from people to the project) and social risk (from the project to people) in Kemp et al. (2016) and Graetz and Franks (2016). Ask which way the risk runs. Assessing a site "to identify risks" to the project, tracking stakeholders' influence, or surveying opinion is `monitoring_intelligence`. Studying or reducing what the project does to people (needs, heritage, health, land) is `impact_management`. When the segment does not say which way the risk runs, or names both together ("mitigate social risks and impacts"), code `social_risk_undifferentiated` and record the direction in Section 3.6. Do not resolve it by guessing: both sources report that companies commonly run the two together, so the share of undifferentiated segments is a result in its own right.
- **Explaining the company's approach to power, water and land** (the hardest pilot case): `messaging_content`, with `impact_topics_named = 1` (Section 3.5). It becomes `disclosure_reporting` only if the segment commits to specific figures, a public report, or reporting on commitments.
- **"Educate local communities about the role and impact of our data centers"**: `messaging_content`.
- **Engagement strategy or plan**: `engagement_planning` when nothing more is said. If the segment says what the plan is for, code that function as primary and `engagement_planning` as secondary.
- **Responding to community concerns**: `grievance_handling` when a channel, process or named officer is stated; `issues_management` when the stated aim is to contain escalation, opposition or risk. Research on mining finds that grievance procedures on paper often differ from practice (Owen & Kemp, 2024). A posting can only state the procedure, so group B measures stated community-directed functions and is read as an upper bound.
- **Measuring "impact"**: reporting results internally is `program_management`; publishing them is `disclosure_reporting`.
- **Relationships with officials** are `government_relations`; with nonprofits, schools and residents, `relationship_building`. Relationships with tribal or Indigenous governments are `government_relations`, with `rights_holders = 1` at posting level (Section 4.4).
- **A grant program described as building goodwill or reputation**: `community_investment` as primary, and code the stated aim in 3.2.
- **Compliance with a named social standard** (company or external): `program_management`, and record the standard at posting level (Section 4.5).

### 3.2 Stated beneficiary (`beneficiary`), revised

Whose interest the segment itself says the duty serves. Code only explicit wording; leave blank otherwise. Values: `company` (growth, delivery, risk reduction, reputation, business objectives); `community` (needs, priorities, outcomes for local people); `both`.

In the pilot, 41 of 62 responsibility segments stated no beneficiary. The variable is therefore reported only over segments where one is stated, and a posting-level summary is added (`beneficiary_overall`, Section 5).

### 3.3 Direction of communication (`communication_direction`)

Adapted from the four models of public relations (Grunig & Hunt, 1984). One value.

| Value | Use when |
|---|---|
| `one_way` | The company informs, tells, educates or promotes; no listening is mentioned |
| `two_way_asymmetrical` | The company listens or gathers views, and the stated use is to shape its messaging, manage risk or win acceptance |
| `two_way_symmetrical` | Community views are said to change, or be able to change, what the company does |
| `not_applicable` | The segment is not about communication with the community |

Rule: "understand community needs" with no stated use is coded `two_way_asymmetrical` with `uncertain` in notes. Reserve `two_way_symmetrical` for segments that name an effect on company plans, spending or decisions.

### 3.4 Level of participation offered (`participation_level`)

A simplified version of Arnstein's (1969) ladder. `inform`: told about plans or impacts. `consult`: asked for views, with no stated power over the outcome. `partner`: a formal share in decisions or a binding agreement. `none`.

### 3.5 Impact topics named (`impact_topics_named`), new

`1` when the segment names a material impact of the facility: water, energy or power, land, noise, emissions, tailings, remediation, closure, tax terms. `0` otherwise. This records whether communication duties touch the substance of local concern, whatever the function code.

### 3.6 Direction of risk (`risk_direction`), new

Coded for any segment that mentions risk, impact or harm. `to_company`: risk to the project, operations, reputation or business. `to_community`: effects on people or places. `both_named`: the segment names both and keeps them apart. `undifferentiated`: the direction is not stated, or the two are run together.

### 3.7 Experience sought (`experience_field`), qualification segments only

List every field named. Values: `public_relations_communications`; `media_spokesperson`; `marketing_advertising` (new); `public_corporate_affairs` (new); `government_relations_public_policy`; `land_use_permitting` (new); `community_relations_engagement`; `community_benefits_work` (new); `philanthropy_csr`; `nonprofit_management` (new); `economic_development`; `public_private_partnerships` (new); `social_performance_standards` (new: social impact assessment, human rights due diligence, IFC Performance Standards or similar); `indigenous_tribal_relations` (new); `infrastructure_energy_utilities`; `extractive_industries` (mining, oil and gas, named as such); `data_center_industry`; `political_campaigns`; `program_project_management`; `legal_negotiation`; `sales_business_development`; `general` (degree, years, soft skills); `other`.

Also record `degree_fields_text`: the degree subjects the posting lists, in its own words.

### 3.8 Purpose of engagement (`engagement_purpose`), new in 0.4

Coded for responsibility and role-description units that concern dealings with the community. After the control-to-collaboration continuum in Dhanesh (2017). Code the aim the unit states, not the activity.

| Value | Use when the unit states the aim as |
|---|---|
| `control` | Managing, shaping, containing or winning: manage issues, shape opinion, protect reputation, reduce opposition, secure approval or acceptance |
| `collaboration` | Shared work or shared decisions: develop programs jointly, decide priorities with the community, joint initiatives with a stated shared object |
| `combined` | Both are stated in the same unit |
| `unspecified` | The unit is about engagement and states no aim |

Leave blank when the unit is not about engagement with the community.

Rules. (1) Collaborative vocabulary alone is not enough. "Partner with local organizations", with no stated shared work or decision, is `unspecified`, with a note. (2) This variable is independent of the function code: a `community_investment` unit can be `control` if the stated aim is goodwill or acceptance. (3) When unsure between `control` and `unspecified`, choose `unspecified` and write a note.

### 3.9 Internal organizational change (`internal_change`), new in 0.4

`1` when the unit assigns a duty to change, or to press for change in, the company's own plans, practices or decisions in response to community views or impacts. This is the third direction of community relations work in Kemp (2010). `0` otherwise.

Counts as `1`: "represent community priorities in project planning", "advise leadership to adjust plans in light of community concerns", "ensure commitments are reflected in site operations". Does not count: working with internal teams with no change stated (`internal_coordination`); advising executives on risks or sentiment (`monitoring_intelligence`); reporting results internally (`program_management`).

## 4. Posting-level codes: placement and role

**4.1 Organizational placement (`org_placement`).** `public_policy_government_affairs`; `communications_public_relations`; `corporate_affairs`; `infrastructure_operations` (data center, compute, site development, mine site or operations); `sustainability_social_performance` (new); `philanthropy_social_impact`; `other`; `not_stated`. Record the posting's words in `org_placement_text`, and the reporting line in `reports_to_text` where given.

**4.2 Role type (`role_type`).** After Dozier and Broom (1995). `manager`: sets strategy, advises leadership, or leads staff. `technician`: carries out programs and produces materials. `mixed`.

**4.3 Geographic scope (`geo_scope`).** `single_site`; `state_or_region`; `multi_state_or_national`; `international`; `not_stated`.

**4.4 Rights holders (`rights_holders`), new.** `1` when the posting refers to Indigenous, tribal or Native communities, their rights, or agreements with them.

**4.5 Named standards (`standards_named`, `standards_text`), new.** `1` when the posting names a written standard that governs community work: an external one (for example IFC Performance Standards) or the company's own (for example a social performance standard or management system). Record the names.

**4.6 Reporting relationship (`reports_to_text`), new in 0.4.** The position, team or department the role is said to report to, in the posting's own words. Blank when not stated. Not categorized; read alongside `org_placement`.

**4.7 Advertised decision authority (`decision_authority`, `decision_authority_text`), new in 0.4.** `stated` when the posting explicitly gives the role authority over decisions or budgets, access to senior leadership, or a mandate to influence internal decisions. `not_stated` otherwise. Record the wording. Seniority in the title alone does not count.

## 5. Posting-level codes: stated purpose

Each is `1` or `0`, coded from the role description, with the supporting segment ID recorded.

| Column | Present when the posting states the role's purpose as |
|---|---|
| `purpose_growth` (reworded) | Enabling, speeding or protecting the building, expansion, permitting or continued operation of facilities |
| `purpose_risk` | Identifying, reducing or managing risk to the company or its projects |
| `purpose_reputation` | Protecting or improving reputation or brand |
| `purpose_trust` | Building trust, credibility or relationships |
| `purpose_benefit` | Delivering benefits to the community |
| `purpose_license` | Securing "license to operate" or "social license", in those words |
| `purpose_accountability` | Making the company answerable to the community: tracked commitments, public reporting, independent checks |

`purpose_license` is coded only on the explicit term. Related ideas are captured by elements the social license literature treats as its building blocks (Thomson & Boutilier, 2011) and as drivers of acceptance (Moffat & Zhang, 2014): `slo_acceptance` (community acceptance, support or approval as a goal), `slo_trust` (trust as something to be earned or kept), `slo_fair_process` (fair, early or transparent process).

`beneficiary_overall` (new): reading the whole role description, whose interest the posting says the role serves: `company`, `community`, `both`, `not_stated`. Record the supporting segment IDs.

## 6. Posting-level codes: what is absent

Coded after the whole posting has been read. `1` means absent.

| Column | Absent when the posting never mentions |
|---|---|
| `absent_disclosure` | Sharing information about water, energy, emissions, tax terms or other impacts |
| `absent_accountability` | Any way for the community to hold the company to commitments |
| `absent_decision_rights` | Any role for community input in changing or stopping a project |
| `absent_grievance` (new) | Any channel for community complaints |

## 7. Not coded by the coder

`sector` (data center or mining), company, dates and pay come from the metadata. Where it can be arranged, coders see segments without company or sector labels.

## 8. Measures derived from the codes

Computed per posting, per template group and per company, from responsibility segments only (role-description segments separately):

1. Share of units in A1, A2, B, C and `social_risk_undifferentiated`. Headline: A1 against B. Sensitivity checks: A1 plus A2 against B; `engagement_planning` counted with A1; `grievance_handling` and `fair_process` counted with A1.
2. Share of segments by `beneficiary`, over segments where one is stated.
3. Share of communication segments by `communication_direction`.
4. Highest `participation_level` offered anywhere in the posting.
5. Share of A1 units with `impact_topics_named = 1`.
6. Share of risk-mentioning units by `risk_direction`.
7. Share of engagement units by `engagement_purpose` (new in 0.4).
8. Share of responsibility units with `internal_change = 1` (new in 0.4).
9. Postings with `decision_authority = stated`, and the reporting relationships stated (new in 0.4).

Report by template group as well as by posting, because postings of one company share wording.

## 9. Pilot and reliability

1. The researcher codes the six pilot postings and two comparison postings with this version. Disagreements with the AI pilot coding are listed and discussed; they are not a reliability figure.
2. An independent human coder codes a sample drawn across all template groups and the comparison set.
3. Agreement is reported per variable with a chance-corrected coefficient, the sample size, and how disagreements were resolved.
4. The comparison set is coded with the codebook unchanged.

## 10. Sources

Checked against publisher or index records on 4 and 5 December 2026:

Checked on 6 December 2026:

- Dhanesh, G. S. (2017). Putting engagement in its PRoper place: State of the field, definition and model of engagement in public relations. *Public Relations Review, 43*(5), 925–933. https://doi.org/10.1016/j.pubrev.2017.04.001
- Graetz, G., & Franks, D. M. (2016). Conceptualising social risk and business risk associated with private sector development projects. *Journal of Risk Research, 19*(5), 581–601. https://doi.org/10.1080/13669877.2014.1003323
- Hutton, J. G. (1999). The definition, dimensions, and domain of public relations. *Public Relations Review, 25*(2), 199–214.
- Kemp, D., & Owen, J. R. (2018). *Social performance gaps in the global mining industry: A position paper for executives*. Centre for Social Responsibility in Mining, The University of Queensland. (A position paper, not peer reviewed; the peer-reviewed companion is Kemp & Owen, 2013, *Resources Policy, 38*(4), 523–531, https://doi.org/10.1016/j.resourpol.2013.08.003.)
- Kemp, D., Worden, S., & Owen, J. R. (2016). Differentiated social risk: Rebound dynamics and sustainability performance in mining. *Resources Policy, 50*, 19–26. https://doi.org/10.1016/j.resourpol.2016.08.004
- Ledingham, J. A. (2003). Explicating relationship management as a general theory of public relations. *Journal of Public Relations Research, 15*(2), 181–198.
- Owen, J. R., & Kemp, D. (2024). Corporate responses to community grievance: Voluntarism and pathologies of practice. *Journal of Business Ethics, 189*(1), 55–68. https://doi.org/10.1007/s10551-023-05332-0
- Strijbos, J. W., Martens, R. L., Prins, F. J., & Jochems, W. M. G. (2006). Content analysis: What are they talking about? *Computers & Education, 46*(1), 29–48. https://doi.org/10.1016/j.compedu.2005.04.002

Checked on 4 and 5 December 2026:

- Arnstein, S. R. (1969). A ladder of citizen participation. *Journal of the American Institute of Planners, 35*(4), 216–224. https://doi.org/10.1080/01944366908977225
- Dozier, D. M., & Broom, G. M. (1995). Evolution of the manager role in public relations practice. *Journal of Public Relations Research, 7*(1), 3–26. https://doi.org/10.1207/s1532754xjprr0701_02
- Grunig, J. E., & Hunt, T. (1984). *Managing public relations*. Holt, Rinehart and Winston.
- Moffat, K., & Zhang, A. (2014). The paths to social licence to operate: An integrative model explaining community acceptance of mining. *Resources Policy, 39*, 61–70. https://doi.org/10.1016/j.resourpol.2013.11.003
- Taylor, M., & Kent, M. L. (2014). Dialogic engagement: Clarifying foundational concepts. *Journal of Public Relations Research, 26*(5), 384–398. https://doi.org/10.1080/1062726X.2014.956106
- Thomson, I., & Boutilier, R. G. (2011). Social license to operate. In P. Darling (Ed.), *SME mining engineering handbook* (pp. 1779–1796). Society for Mining, Metallurgy, and Exploration.

Still needed before the paper is submitted:

- A named source for the list of public relations functions in A1. Candidate: the entries "Functions of public relations" and "Community relations" in R. L. Heath (Ed.), *Encyclopedia of public relations* (SAGE). Entry authors, edition and pages are not yet confirmed.
- DOIs for Hutton (1999) and Ledingham (2003), which were confirmed by journal, volume and pages only.
- Ledingham and Bruning (2000), *Public relations as relationship management*: details unconfirmed; not cited in this version.
- The agreement coefficient and its source.

## 11. What changed from version 0.2, and what is still open

| Pilot or comparison finding | Change |
|---|---|
| No code for engagement strategy or plans | `engagement_planning` added, placed in C so that an unspecified plan counts for neither side |
| `beneficiary` not stated in 41 of 62 segments | Blank by default; reported over stated segments only; `beneficiary_overall` added at posting level |
| No code for process commitments | `fair_process` added to B |
| Overview paragraphs contain duties | Read in full, split if long, reported separately from the duty list |
| No code for logistics | `logistics_conditions` added to C |
| Missing experience fields | Eight fields added, including two from mining postings |
| Power, water and land explanations borderline | Rule fixed (`messaging_content`), and `impact_topics_named` added |
| Relationship and government duties swing the result | Separated as A2 and reported both ways |
| Mining postings: grievance officers, impact assessment, social investment | `grievance_handling` and `impact_management` added to B; wording examples widened |
| Mining postings: events, tours, advertising | `events_outreach` added to A1; `messaging_content` widened |
| Mining postings: named standards, tribal agreements | `standards_named` and `rights_holders` added at posting level |
| Mining postings written as long paragraphs | 60-word splitting rule |
| `purpose_growth` assumed construction | Reworded to include permitting and continued operation |
| Version 0.4: the framework's purpose-of-engagement dimension had no variable | `engagement_purpose` added (unit level) |
| Version 0.4: no measure of the inward-facing direction of community relations work | `internal_change` added (unit level) |
| Version 0.4: placement recorded, but not reporting line or authority | `reports_to_text` and `decision_authority` added (posting level) |

**Decisions settled on 6 December 2026** (evidence in `docs/codebook_v03_decisions.md`):

1. `engagement_planning` stays in C. Counted with A1 in a sensitivity check.
2. `grievance_handling` and `fair_process` stay in B, read as an upper bound. Counted with A1 in a sensitivity check.
3. Mixed or unspecified "risk and impact" segments are no longer forced into a family. They take `social_risk_undifferentiated`, with `risk_direction` recorded.
4. The 60-word threshold is dropped. The unit is the sentence, split by script.
5. A2 is not in the headline figure. Headline is A1 against B; A2 enters a sensitivity check.
