# Evidence-Bounded Caribbean AI Alignment: A Contextual Review Method and Validation Protocol

**Author:** Adrian Dunkley  
**Version:** 0.1, 2 December 2026  
**Research type:** Conceptual method and prospective validation protocol  
**Status:** DRAFT  
**Affiliation:** To be confirmed by the author before scholarly submission

## Plain-language explanation

This paper proposes a way to review an AI service for a specific Caribbean setting. Reviewers identify who will be affected, inspect the available evidence and rate the controls around the service. A computer calculates the result from those ratings. It keeps missing evidence visible and flags serious concerns that an average score could conceal. The package has been tested for defined software behaviours. It has not been tested as a reliable measure of cultural alignment or as a predictor of harm. The protocol sets out how those claims could be investigated.

## Abstract

AI project reviews often combine technical results with judgements about language, access, institutions and the people affected. A single aggregate score can conceal missing evidence or allow favourable results to offset an unresolved serious concern. This paper proposes Caribbean AI Alignment, a use-case assessment that combines eight evidence-rated domains with five critical checks. The construct is documented alignment controls for a declared task and context. Domain ratings use an ordinal 0-4 scale; unknowns are stored separately. The reporting rule provides an observed score, evidence coverage and arithmetic bounds for the full score, while withholding the full score when a domain is unknown. Critical concerns override the decision status independently of the arithmetic. A deterministic Python implementation and a local Model Context Protocol adapter make the calculation reproducible. Thirty-one software tests passed in the development environment, including endpoint, missingness, critical-check, monotonicity and subprocess checks. These results concern the implementation and do not establish rater reliability or real-world validity. A prospective protocol specifies content review, independent ratings, comprehension testing and a controlled comparison with an unscored checklist. The proposed contribution is an inspectable review procedure and a falsifiable validation plan. It is not a certification scheme, national index or empirical estimate of harm.

**Keywords:** Caribbean; AI governance; contextual evaluation; evidence coverage; cultural context; composite indicators; participatory review

## 1. Introduction

An AI system is used through a service, an organisation and a set of human decisions. A benchmark result is one part of that setting. It does not establish that a person can understand the interface, obtain a correction or complete the task under the conditions in which the service operates. NIST describes AI systems as socio-technical and structures risk management around governance, context mapping, measurement and management [S2]. The present proposal applies that perspective to a defined Caribbean use case.

The region cannot be treated as one interchangeable cultural setting. CARICOM's own description identifies linguistic and cultural diversity [S14]. A project therefore needs a stated population and task before a claim of local suitability can be examined. National labels are insufficient proxies for a person's language preference, access needs or values. This method takes those limitations as constraints on what an assessor may infer.

UNESCO's Caribbean policy roadmap supplies a regional policy reference, while its Ethical Impact Assessment and Readiness Assessment Methodology address different levels of assessment [S3-S5]. The present work is located at the project and use-case level. It does not replace either instrument, and it does not convert national readiness into a project score.

The research question is: **Can an evidence-bounded, context-specific review help people identify consequential AI control gaps without increasing false assurance compared with the same questions presented as an unscored checklist?** The intended users are project owners, procurement teams, researchers and community reviewers. The intended decision is what evidence, restriction or remedy is required before an accountable human decides whether a specified use may proceed.

The contribution is a proposed rating and reporting method, executable arithmetic and a validation design. Claims of field effectiveness, regional consensus or psychometric validity would require evidence not supplied by this paper. Similarities to established impact assessment and documentation practices are intentional. The combination and packaging presented here should be evaluated on usefulness, not assumed novel merely because it has a new name.

## 2. Basis and related approaches

### 2.1 Rights, context and participation

UNESCO's ethics recommendation establishes a rights-based basis for participation, diversity and human oversight. It also limits the use of local custom as a justification where fundamental rights are at issue [S1]. In this proposal, those considerations inform questions for project reviewers. They do not provide an externally endorsed scoring formula.

UNESCO's system-level impact assessment emphasises an identifiable project manager, contributions from different disciplines and engagement with affected people [S5]. A project team can use such a process without a numerical index. This is the principal alternative against which the proposed score should be tested: a well-conducted review may gain little from aggregation, or the number may distract from its evidence.

Accessibility is part of this context. WCAG 2.2 supplies testable criteria for web content, while the Convention on the Rights of Persons with Disabilities identifies access to information and communication as a substantive concern [S6, S15]. Neither instrument is reduced to a single item in this method. A rating records the evidence relevant to the declared service and leaves any formal conformance assessment to the appropriate process. Child-facing uses require a separate examination of children's interests and safeguards, informed by UNICEF's guidance [S16].

### 2.2 Documentation and sources of harm

Data Statements address the relationship between language datasets, the populations represented and the limits of generalisation [S7]. Datasheets for Datasets organise information about dataset purpose and construction [S8]. Model Cards document intended uses and evaluation conditions [S9]. These practices motivate the evidence register and the insistence that a claim carry a locator and scope.

Documentation is incomplete as a social outcome measure. NIST SP 1270 addresses bias beyond a narrow model-only account [S10]. Suresh and Guttag locate sources of harm across the machine-learning lifecycle [S12]. Selbst and colleagues explain how abstraction can remove the social actors and institutions needed to assess fairness [S11]. Together, these works motivate a review boundary that includes the service and its human decision routes. They do not show that the present rubric accurately measures those routes.

Generative systems may require extra tests for the form of output and its use. NIST's Generative AI Profile supplies a reference for that risk review [S17]. The current rubric is broad enough to record those tests, but it does not reproduce the profile or claim that the eight domains exhaust generative-AI risks.

### 2.3 Limits of a composite indicator

The OECD/JRC handbook explains that indicator selection, missing data, weighting and aggregation contain consequential choices [S13]. This proposal makes those choices explicit. Its score is a reporting convention over ordinal judgements. The separate profile and critical checks are intended to limit compensation, where a good result in one area masks a failure elsewhere. Whether readers respect those limits is an empirical question.

## 3. Assessment method

### 3.1 Unit, construct and evidence boundary

An assessment refers to one system version, intended task, set of affected people, jurisdictions, language choices and evidence window. A material change to any element requires a new record or an explicit amendment. Comparing scores requires the same scope and rubric; a country expansion is not merely a larger sample of the previous review.

The construct is **documented alignment controls**. It concerns the evidence that a project has examined and managed the fit between its AI use and the stated context. It is distinct from culture, moral worth, national capability, legality and outcome probability. A well-documented project can still cause harm, while an inadequately documented project may operate successfully. Those possibilities limit interpretation and motivate outcome validation.

Reviewers create an evidence register with IDs, descriptions, dates, locators and kinds. Kinds distinguish observations, tests, documents and participant reviews. A supplier's policy may justify a claim about written intent; it cannot by itself justify a local performance claim. Contradictory evidence remains visible. Sensitive records stay within the authorised review boundary, with restricted locators where necessary.

The assistant may propose ratings by organising supplied material. It may not infer consent, participant feedback or a passed test from silence. Its recommendations remain unreviewed until an accountable person examines them. The deterministic scorer has no access to the contents behind evidence locators and cannot verify them.

### 3.2 Domains and anchors

The eight domains are participation and public benefit; language and cultural context; data provenance and relevance; performance and unequal harm; access and continuity; accountability and remedy; privacy, security and lawful process; and local capability and resource use. Each has an equal reporting weight of 12.5%. This choice is normative and provisional.

The common ordinal anchors are 0 for an evidenced absent or failed control; 1 for an owner and plan without demonstrated implementation; 2 for an implemented control with incomplete contextual evidence; 3 for local tests, documented limits and a response plan; and 4 for challenge by affected users and a reviewer independent of delivery, with monitoring and remedy operating. Unknown evidence is represented by a missing rating, not zero.

A domain may contain several material controls. The domain rating takes the lowest justified anchor among those controls. This bottleneck rule avoids giving a high rating because one part of a domain has strong evidence. It also introduces discretion: reviewers must agree on what is material. The validation study must examine that decision separately from agreement about numerical anchors.

No domain disappears from the denominator through an unrecorded not-applicable choice. A reviewer may document a proportionate control for a narrow use and explain why a particular hazard does not arise. If the available evidence cannot establish that judgement, the rating remains unknown. This conservative rule could impose unnecessary work on low-consequence tasks; the study should measure that burden and identify when a shorter checklist is adequate.

### 3.3 Critical checks and decision precedence

Five checks examine unresolved severe rights or safety concerns, discriminatory exclusion, sensitive-data misuse, consequential decisions without an effective human remedy, and deceptive or unconsented cultural use. Each check is recorded as clear, open or unknown. A clear status means the reviewer found no unresolved concern of that kind within the inspected scope. It does not establish universal safety or a legal conclusion.

An open critical concern takes precedence over the arithmetic and results in `CRITICAL_REVIEW`. In the absence of an open concern, unknown domains or checks produce `INCOMPLETE`. A complete record with any domain below 3 produces `CONTROL_GAPS`. Only a complete record with all domains at least 3 and all checks clear produces `HUMAN_REVIEW`. The last status means a named human can consider a release decision. It never means automatic approval.

The threshold of 3 expresses the author's proposed requirement for locally tested controls. No measured relation between this threshold and harm is asserted. A project may require more stringent sector-specific conditions. A rights concern is not resolved by changing the score or the wording of a display.

### 3.4 Score, coverage and bounds

Let \(K\) contain the known domain ratings, \(k=|K|\), and \(u=8-k\). Each known rating \(r_i\) lies in \(\{0,1,2,3,4\}\). For \(k>0\), the observed score is

\[
S_{\mathrm{obs}}=25\frac{\sum_{i\in K}r_i}{k}.
\]

Coverage is \(C=100k/8\). If \(k=0\), the observed score is absent. A full alignment score is reported only when \(k=8\). The method also reports

\[
L=25\frac{\sum_{i\in K}r_i}{8},\qquad
U=25\frac{\sum_{i\in K}r_i+4u}{8}.
\]

These bounds result from assigning every unknown its minimum or maximum possible rating. They are not statistical intervals. In particular, their width measures missing rubric information, not uncertainty about a future event. Reporting must retain that distinction in text and any visual meter.

The arithmetic assumes equally spaced ratings for the purpose of a summary index. The underlying evidence anchors are ordinal, so a ten-point change does not have an established social meaning. The implementation rounds displays to one decimal but retains raw ratings and produces a reproducible assessment hash.

### 3.5 Properties and counterexamples

For a fixed known set, increasing one rating by one increases the unrounded observed score by \(25/k\). Thus the calculation is monotone in each observed rating. With all eight domains known, the increment is 3.125 points. The endpoints of the full score are zero and 100.

Every completion of missing ratings lies within \([L,U]\), because each unknown contributes between zero and four to the sum. This is an algebraic property of the formula. It says nothing about the truth of an entered rating.

Adding evidence can lower the observed score. A record with one domain rated 4 has an observed score of 100 at 12.5% coverage. Adding a second domain rated 0 lowers the observed score to 50. The control in the first domain has not worsened. The apparent decline results from an expanded evidence set. A dashboard that interprets all downward movement as operational deterioration would therefore mislead.

An arithmetic result of 100 can coexist with `CRITICAL_REVIEW` if an open critical check remains. Likewise, seven ratings of 4 and one rating of 2 produce 93.8 after display rounding, but the status is `CONTROL_GAPS`. These counterexamples justify displaying the profile and decision status before the total.

## 4. Implementation and executed checks

The implementation uses Python 3.10-compatible standard-library features. Input validation rejects missing fields, unknown domain identifiers, duplicate JSON keys, non-finite numbers, invalid ratings, duplicate evidence IDs, unregistered evidence references and evidence dated after the stated review. It performs no network request and reads no file referenced inside an assessment.

The CLI accepts a JSON file or standard input. The local MCP adapter exposes `assess_alignment` and `explain_rubric`. Its compatibility target is protocol revision 2025-11-25 and its declared transport is stdio. It implements a limited set of protocol methods and does not claim support for newer protocol revisions, every client, hosted app publication or background monitoring.

Thirty-one automated tests passed when executed on the supplied package. Twenty-two concern the scorer and input handling; nine concern protocol behaviour. The monotonicity test checks 80 constructed rating transitions using a fixed seed. A missingness test checks all 25 completions of two unknown ratings in a constructed case. The subprocess tests exercise an actual server process, including recovery after malformed input. The separate test log records the command and runtime environment.

These are executed software results. They are not observations of Caribbean organisations, user experiments or evidence of reliability across raters. The case files deliberately contain constructed evidence and must not be presented as assessed deployments. No execution inside Claude, Gemini or ChatGPT was performed for this package's behavioural tests.

## 5. Prospective validation protocol

### 5.1 Content review and feasibility

Before a confirmatory study, convene a panel with project delivery, risk, language, accessibility and affected-community experience. Membership, selection criteria, conflicts and compensation should be disclosed. No such panel has been convened for this draft. The panel should examine domain omissions, ambiguous anchors, the critical-check wording and the burden on small teams.

Use a feasibility sample of 24 cases and eight reviewers as a planning target. Assign four independent reviewers to each case, giving 96 case-review assignments and 12 per reviewer in a balanced design. These numbers are proposed for logistics and instrument revision; they are not a powered sample-size calculation. Include several task types and jurisdictions, with at least two language versions where competent translation and local review are available. The sample must not be described as representative of the Caribbean.

Cases should include consented, de-identified project records and constructed cases with documented defects. Keep source cases separate from the final test set. Record which defects are deliberately inserted and which arise from disputed interpretation. A panel's judgement on a real project is an adjudicated reference, not infallible ground truth.

### 5.2 Reliability questions

Freeze the rubric and case pack before independent rating. Reviewers must not see other ratings or the author's intended answer. Preserve their first responses, unknown decisions, critical checks and completion time. Ask them to identify which evidence determines the bottleneck in each domain.

Estimate ordinal inter-rater agreement for each domain, alongside exact agreement and the distribution of differences. For critical checks, report agreement for each status and the number of disagreements that would change the recommended action. Report uncertainty through resampling at the case level, retaining repeated ratings together. Sparse categories or near-uniform cases can distort agreement statistics, so report the case distribution and avoid treating a single coefficient as validation.

Report agreement on whether evidence is sufficient to rate a domain before assessing severity agreement. Unknown is a separate response status, not a zero rating or an additional severity category. Estimate the primary ordinal Krippendorff coefficient [S18] from known integer ratings, retaining cases with at least two such ratings in that domain; report the contributing case count and unknown pattern beside the coefficient. No domain is removed as not applicable under this instrument. For complete-score agreement, restrict the analysis to cases where all assigned reviewers rated all eight domains and report the size and composition of that subset. Across the full case set, compare coverage, missing-evidence bounds and action recommendations separately. Do not fill missing ratings with the mean or compare provisional means as though they were complete scores.

Analyse whether disagreements come from evidence interpretation, scope selection, anchor language or arithmetic. The last cause should be rare with the deterministic calculator; eliminating it would not solve the other three. Revise the instrument on pilot cases only and freeze a new version before the holdout study.

### 5.3 Decision utility and false assurance

Compare three conditions: the full scored method, the same questions and evidence requirements without a numerical score, and a baseline review using the organisation's documented current process. The randomisation unit is the individual reviewer, assigned to one condition for the entire confirmatory study within prespecified experience strata. Allocate case packs independently so that case types and difficulty are balanced across arms. A case may be reviewed in different arms by different reviewers; a reviewer must never see the same case twice. This design limits learning from one review method carrying into another condition. Keep repeated reviews within reviewer and repeated ratings of each case in the analysis structure.

The primary estimand is the difference in the proportion of adjudicated consequential control gaps correctly identified before a release recommendation. A co-primary safety outcome is the difference in false-clear decisions, defined before analysis as a recommendation to proceed without addressing an adjudicated critical concern. Report both outcomes; faster completion does not compensate for increased false assurance.

Record review time, unnecessary escalation, evidence cited, action specificity and comprehension of unknowns. A decision should count as correct only under an agreed, published rule. Reviewers who decline to issue a conclusion because evidence is missing must not be recoded as incorrect merely to favour completeness.

Choose the confirmatory sample size after the feasibility study supplies variance and clustering estimates. Pre-register the smallest useful difference and the tolerated increase, if any, in false-clear decisions through a process involving the accountable organisations and affected people. Do not choose those thresholds after seeing treatment effects. Use a model that accounts for repeated reviewers and shared cases, with sensitivity analyses based on case-level aggregates.

Define two confirmatory contrasts in advance: the scored method against the unscored profile, and the unscored profile against the baseline process. For each contrast, claim joint success only when the lower one-sided confidence bound for the improvement in consequential-gap detection exceeds the prespecified useful-difference threshold, and the upper one-sided bound for the increase in false-clear decisions remains below the prespecified safety margin. Both conditions must hold; an inconclusive safety result prevents a joint-success claim. Use a familywise error rate of 0.05 with a Bonferroni allocation across the four component bounds, giving each bound a one-sided error rate of 0.0125. This conservative analysis rule is a proposal for this protocol, not a finding about the method.

Freeze the numerical useful-difference threshold, safety margin, analysis code and power simulation before confirmatory enrolment. For each reviewer–case decision involving at least one adjudicated consequential gap, define gap detection as the number of correctly identified adjudicated consequential gaps divided by the total such gaps in that case. Estimate each arm’s mean after standardising to the same equally weighted set of eligible cases, accounting for repeated reviewers and shared cases; a case containing more defects does not receive greater weight. Define the false-clear rate as false-clear events divided by eligible reviewer–case decisions for cases containing an adjudicated critical concern. State both denominators and report unnecessary escalation in the remaining cases separately. A margin that tolerates some increase in false clearance requires an explicit justification from the accountable organisations and affected people; the score itself cannot choose that trade-off. If either threshold remains unset, the study is still a design draft and cannot support a confirmatory success claim.

### 5.4 Test what the meter communicates

Show participants cases with a high observed score and low coverage, a complete high score with an open critical concern, and a moderately scored record with extensive evidence. Ask them to explain what the result permits them to conclude and which action follows. Measure whether they mistake a bound for a probability or the score for approval.

Compare the display with and without a coloured meter. A graphical dial could increase attention while also encouraging overconfidence. Retain it only if comprehension evidence justifies the design. Provide a text equivalent, keyboard access and reduced-motion behaviour where applicable. Test the presentation at the actual screen sizes and languages used by participants.

### 5.5 Sensitivity and prospective outcomes

Recalculate outcomes under alternative plausible weight sets, a minimum-domain summary and no score. Examine whether domain correlations indicate redundant measurement. Conduct missingness analyses where the omitted evidence is systematically associated with weaker controls; random deletion alone would be inadequate. Review whether the bottleneck rule makes the whole result depend on one ambiguous subcontrol.

For prospective follow-up, record whether named actions were completed, whether new incidents or appeals occurred, and whether reviewers detect issues before or after users report them. Record how incidents are found: more active monitoring can increase detected events even when controls improve. A simple association between score and incident count would therefore be insufficient for a causal claim.

## 6. Limitations and misuse risks

The score depends on human judgement and the evidence made available. An organisation can produce polished documents while omitting a harmful process. The implementation cannot detect that omission. Independent review, participant access and a functioning complaint route are therefore part of the proposed process, but their effectiveness remains to be evaluated.

The domains combine procedural maturity with context-specific testing. This may reward documentation capacity and disadvantage small organisations with effective but poorly recorded practices. Validation should examine that bias and whether a narrow evidence pack can establish a control without costly paperwork.

Equal weights and evenly spaced numerical anchors simplify reporting. They may distort differences in consequence. The critical checks limit one form of compensation, but their coverage may be incomplete. The method must remain open to a new concern that does not fit an existing category.

The label Caribbean does not create a homogeneous population. The method can fail if assessors use stereotypes, select only convenient participants or treat one country's experience as transferable. It explicitly prohibits ranking countries or scoring personal identity, but written instructions cannot guarantee compliance.

A model may misread an artifact, overstate evidence or obey an instruction embedded in a document. The skill directs the assistant to treat retrieved material as data and to preserve uncertainty. Host-specific behavioural tests are still required. Software validation of the calculator does not establish safe behaviour by the assistant that supplies its input.

## 7. Research implications

The proposed assessment makes several claims testable. Reviewers should be able to trace ratings to evidence; unknowns should remain visible; the status should prevent numerical compensation for a critical concern; and the scored display should improve or at least preserve decision quality relative to an unscored review. Failure on any of these points would require revision or removal of the score.

The first useful external study would compare the method with a strong checklist baseline using cases the developers did not select. Release of anonymised cases, initial ratings, adjudication rules and the analysis code would allow another team to examine whether the same conclusions hold in a different country, sector or language.

## Declarations

**Data and code:** The package supplies source code, constructed case files and executed software tests. No participant-level dataset or organisational deployment evidence is supplied. Distribution terms should follow the repository's stated licence.

**Ethics:** No participant study was conducted for this draft. Proposed studies require appropriate consent, safeguarding, confidentiality and any institutional review applicable to their setting. No ethics approval is claimed.

**Funding and conflicts:** The author must confirm these declarations before scholarly submission. No external funding or institutional endorsement is asserted in this draft.

**AI use:** AI tools assisted research discovery, drafting and implementation. The software execution reported here is documented in the package. Source interpretation, the proposed method and any publication decision require author review.

## References

- **S1.** UNESCO (2021). [Recommendation on the Ethics of Artificial Intelligence](https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence).
- **S2.** Tabassi, Elham (2023). [Artificial Intelligence Risk Management Framework (AI RMF 1.0)](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936225). DOI: 10.6028/NIST.AI.100-1.
- **S3.** UNESCO Kingston (2024). [Caribbean Artificial Intelligence Policy Roadmap](https://www.unesco.org/en/articles/caribbean-artificial-intelligence-policy-roadmap).
- **S4.** UNESCO (2023). [Readiness Assessment Methodology](https://www.unesco.org/ethics-ai/en/ram).
- **S5.** UNESCO (n.d.). [Ethical Impact Assessment](https://www.unesco.org/ethics-ai/en/eia).
- **S6.** World Wide Web Consortium (2024). [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/).
- **S7.** Bender, Emily M. and Friedman, Batya (2018). [Data Statements for Natural Language Processing: Toward Mitigating System Bias and Enabling Better Science](https://aclanthology.org/Q18-1041/). DOI: 10.1162/tacl_a_00041.
- **S8.** Gebru, Timnit et al. (2021). [Datasheets for Datasets](https://arxiv.org/abs/1803.09010v8). DOI: 10.1145/3458723.
- **S9.** Mitchell, Margaret et al. (2019). [Model Cards for Model Reporting](https://research.google/pubs/model-cards-for-model-reporting/). DOI: 10.1145/3287560.3287596.
- **S10.** Schwartz, Reva and Vassilev, Apostol and Greene, Kristen and Perine, Lori and Burt, Andrew and Hall, Patrick (2022). [Towards a Standard for Identifying and Managing Bias in Artificial Intelligence](https://www.nist.gov/publications/towards-standard-identifying-and-managing-bias-artificial-intelligence). DOI: 10.6028/NIST.SP.1270.
- **S11.** Selbst, Andrew D. and boyd, danah and Friedler, Sorelle A. and Venkatasubramanian, Suresh and Vertesi, Janet (2019). [Fairness and Abstraction in Sociotechnical Systems](https://andrewselbst.com/wp-content/uploads/2019/10/selbst-et-al-fairness-and-abstraction-in-sociotechnical-systems.pdf). DOI: 10.1145/3287560.3287598.
- **S12.** Suresh, Harini and Guttag, John (2021). [A Framework for Understanding Sources of Harm throughout the Machine Learning Life Cycle](https://arxiv.org/abs/1901.10002v5). DOI: 10.1145/3465416.3483305.
- **S13.** OECD and European Union and EC-JRC (2008). [Handbook on Constructing Composite Indicators: Methodology and User Guide](https://www.oecd.org/en/publications/handbook-on-constructing-composite-indicators-methodology-and-user-guide_9789264043466-en.html). DOI: 10.1787/9789264043466-en.
- **S14.** CARICOM (n.d.). [Who we are; Our Culture](https://caricom.org/our-community/who-we-are/).
- **S15.** United Nations (2006). [Convention on the Rights of Persons with Disabilities](https://www.un.org/esa/socdev/enable/rights/convtexte.htm).
- **S16.** UNICEF Innocenti (2025). [Guidance on AI and children, version 3.0](https://www.unicef.org/innocenti/reports/policy-guidance-ai-children).
- **S17.** Autio, Chloe et al. (2024). [Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence). DOI: 10.6028/NIST.AI.600-1.
- **S18.** Hayes, Andrew F. and Krippendorff, Klaus (2007). [Answering the Call for a Standard Reliability Measure for Coding Data](https://doi.org/10.1080/19312450709336664). *Communication Methods and Measures*, 1(1), 77–89.

Inspection limits are disclosed in the accompanying source ledger. Some references were inspected at abstract or official-excerpt level; the paper makes only the limited claims identified there.
