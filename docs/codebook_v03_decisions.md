# Codebook v0.3: five decisions and the evidence for each

6 December 2026. Sources were checked against publisher, index or author-repository records on this date. Where a claim rests on an abstract or a summary and not on a full reading, it says so. Read the originals before citing them in the paper.

## The finding that reorganizes the other decisions

Public relations scholarship defines the field by relationships. Hutton (1999) proposes "managing strategic relationships" as the definition of public relations. Ledingham (2003) argues that relationship management meets the criteria for a general theory of the field. Reference works in the field list community relations, government relations, issues management and strategic philanthropy as public relations functions (Heath's *Encyclopedia of public relations*; entry details still to be confirmed).

The consequence is that "community engagement is public relations" is true by the field's own definition, for data centers and for mines alike. A test built on that definition cannot fail, and it cannot tell the two sectors apart.

The mining literature supplies a contrast that can fail. Kemp and Owen (2018), in a position paper for mining executives, name "conflating community relations with public relations" as a performance gap: where social performance sits under public or corporate affairs it becomes reputation-driven, and the two functions have different purposes, one positioning the company and the other seeking outcomes for affected people. Their peer-reviewed companion argues that community relations in mining is treated as necessary to the business without being part of its core (Kemp & Owen, 2013).

So the research question sharpens to this: on the line Kemp and Owen draw, where do data center community roles fall, and where do mining roles fall? The codebook's A1 (communication and reputation) and B (community-directed) are the two sides of that line.

One caution on the source. Kemp and Owen (2018) is a position paper, not a peer-reviewed article. It is the clearest statement of the contrast, but the paper should lean on the peer-reviewed work for the argument and cite the position paper for the wording.

## Decision 1. Where does `engagement_planning` go?

**Settled: group C (neutral), with a sensitivity check that counts it with A1.**

- Dhanesh (2017) reviews how public relations uses "engagement" and argues that the field has equated it with collaboration while practice ranges from engagement as control to engagement as collaboration. An engagement plan with no stated content could be either.
- Planning is part of the public relations management process, which is the argument for A1. Stakeholder engagement plans are also standard documents in extractive-sector social performance, which is the argument for B. The word alone does not decide.
- The codebook's own rule is to code what the segment says. A plan whose purpose is unstated says nothing about purpose.
- Basis: abstract and publisher summary of Dhanesh (2017); not a full reading.

## Decision 2. Where do `grievance_handling` and `fair_process` go?

**Settled: group B, read as an upper bound, with a sensitivity check that counts them with A1.**

- For B: grievance mechanisms are framed in the business and human rights field as a route to remedy for affected people, and Kemp et al. (2011) assess them against justice criteria. Procedural fairness is one of the measured paths to community acceptance in Moffat and Zhang (2014).
- For A1: Owen and Kemp (2024) find that, in practice, company grievance systems tend to serve company interests. They name five patterns, including procedures that differ from practice and payments that keep operations running without resolving the complaint.
- Why B wins for coding: the critique is about the gap between procedure and practice. A job posting states only the procedure. Coding it as risk management would import knowledge of practice that the text does not contain, which the codebook forbids. Where the text itself ties the duty to containing opposition or protecting the ability to operate, the existing rule already sends it to `issues_management`.
- What this costs: B will overstate community-directed work in both sectors. The paper should say so and cite Owen and Kemp (2024) for why.
- Basis: summary of the full text of Owen and Kemp (2024); abstract-level for Kemp et al. (2011).

## Decision 3. Segments that mix "risks and impacts"

**Settled: do not force them into a family. New code `social_risk_undifferentiated`, plus a `risk_direction` variable.**

- Kemp, Worden and Owen (2016) separate business risk (from people to the project) from social risk (from the project to people) and argue that the mining industry's use of "social risk" runs the two together, with the effect that harm to people gets less attention. They cite one company standard that defines social risk as a risk to the business.
- Graetz and Franks (2016) make the same separation and report that many business leaders understand social risk as risk to the business from community stakeholders.
- The provisional rule (code such segments as monitoring, with impact management secondary) would have decided an open question in favor of the thesis. Both sources treat the conflation as the thing to be observed.
- So the conflation becomes a measured result: the share of risk-mentioning units in each sector that are directed at the company, at the community, at both separately, or undifferentiated. Freeport's "mitigate social risks" and Meta's "alleviate risks locally" can then be compared on the same variable.
- Basis: summary of the full text of Kemp et al. (2016); abstract of Graetz and Franks (2016).

## Decision 4. The 60-word splitting threshold

**Settled: dropped. The unit is the sentence, split by script at sentence-ending punctuation and semicolons.**

- Strijbos et al. (2006) reviewed content-analysis practice and found units of analysis poorly defined and rarely justified. Their tested alternative is a sentence, or a part of a compound sentence that is meaningful by itself, with segmentation done separately from coding and independent of the coding categories. They recommend reporting segmentation reliability separately. They use no word-count threshold.
- A 60-word cut-off has no source and would treat a 59-word paragraph and a 61-word paragraph differently.
- A mechanical sentence split has no segmentation disagreement to report, makes Freeport's paragraph-style duties comparable with bulleted lists, and can be reproduced from the script.
- Not adopted from Strijbos et al.: splitting compound sentences at commas and "and". That step needs human judgment and would bring back a segmentation-reliability problem. Two duties in one sentence are handled by the primary and secondary function codes.
- Basis: summary of the full post-print of Strijbos et al. (2006). Their setting is online discussion transcripts, not job postings, so the transfer is by analogy.

## Decision 5. Does A2 (relationship building, government relations) count in the headline?

**Settled: no. Headline is A1 against B. A2 is reported separately and enters a sensitivity check.**

- By the relational definition (Hutton, 1999; Ledingham, 2003), A2 is public relations. But by that definition B is too, so adding A2 to the headline on definitional grounds proves nothing.
- On the Kemp and Owen (2018) contrast, a bare relationship duty states no purpose. It could serve reputation or outcomes for people.
- In the pilot, 9 of 34 first-family segments were A2. Folding them in would have raised the headline share by about a third on the strength of segments that say nothing about purpose.
- Government relations tied to permits and approvals is a partial exception: its purpose (obtaining approvals) is stated. It stays in A2, and `purpose_growth` at posting level records it.

## What the decisions change in the paper

1. The claim becomes comparative and falsifiable: data center community roles sit further toward the communication and reputation side of the Kemp and Owen line than mining roles do, or they do not.
2. Three sensitivity checks are fixed before coding, so no one can say the categories were adjusted after the results were seen.
3. The undifferentiated-risk share is a second result that does not depend on the A1 and B placement at all.

## Still open

- A named, confirmed source for the list of public relations functions.
- The agreement coefficient. Krippendorff's alpha is the usual choice in communication research for nominal codes with two or more coders; a source has been seen but not checked in full.
- Whether oil, gas and pipeline postings can be added to the comparison set.
