# Define the Caribbean context before assigning a score

Prepared by Adrian Dunkley. Use this worksheet with the methodology. Questions are prompts for investigation. A country name or an official language does not answer them.

## Write the service boundary

Describe one task in one sentence: who is asking the system to do what, for whom, and which action follows. Identify the organisation that remains accountable. Record the system and model versions, jurisdictions in scope, languages, data location and the period covered by the review.

A travel assistant offering opening hours needs a different evidence package from a system that recommends who receives a loan, school place or medical referral. If a general-purpose assistant is used for several tasks, assess each consequential use separately.

Record the best non-AI alternative. State why the AI route is being considered and how success will be measured, including the work passed to the user when an answer fails. A reduction in staff handling time is incomplete if citizens must spend longer correcting the result.

## Ask people how they use the service

Recruit people who will use the service and people who may be affected without using it. Include those who abandoned the current process. Identify recruitment gaps, language needs and accessibility arrangements. Record how participants can disagree privately and how their contribution will change a decision.

Avoid making a local employee the sole representative of a country. A small workshop provides useful evidence about its participants; it cannot demonstrate nationwide acceptance. Where sampling is limited, narrow the claim to the tested group and plan the missing test.

For a review involving children, use age-appropriate participation, safeguarding and data practices consistent with competent local advice and child-rights guidance. An adult professional's review does not substitute for testing whether children understand the interface [S16].

## Verify language choices at the task level

Ask which languages and varieties people use to complete this task, whether they switch between them, and whether written or spoken interaction is appropriate. Confirm whether formal wording changes the meaning of an instruction. Test named entities, dates, local address conventions and ambiguous phrases with people who use them.

For a Jamaica service, ask whether the intended users need English, Jamaican Creole or both; do not make that choice from an accent or surname. For a Haiti service, test the language options that the intended users identify. For a service spanning Curaçao, Suriname and Trinidad and Tobago, create separate language and operational records before deciding which tests can be shared. These are assessment examples, not claims that everyone in any country speaks or prefers one language.

Include literal meaning, politeness and task completion in translation review. A polished translation can still direct the user to the wrong service. Preserve quoted speech accurately and obtain required permission for voices, artwork, cultural knowledge or likenesses. Do not generate an imitation accent as proof of cultural suitability.

## Map institutions and decision routes

Identify which organisation owns the service, who can change the model's recommendation, and who can pause the workflow. Map where a person goes when the AI response is wrong. Verify that the route reaches someone with authority and that a non-digital route remains available when necessary.

For each jurisdiction, record the applicable regulator or competent legal adviser and the official sources consulted. Give a retrieval date. Avoid copying a legal checklist from another country or territory. A regional framework may guide a question while the operative requirement remains jurisdiction-specific.

Test the appeal with a realistic case. Can a person state what went wrong, submit the necessary evidence and obtain a reasoned response within the service's own commitment? A contact email alone does not demonstrate an effective remedy. Record response times as measured results only after a test or actual case.

## Test access where people use the service

Choose devices and connection conditions from the intended users' evidence. Test page weight, interrupted sessions, authentication recovery, keyboard access, screen readers, text enlargement and error messages. WCAG offers testable web-accessibility criteria; using this skill does not establish WCAG conformance [S6].

For a service that needs continuous availability, define the failure mode during a power or communications interruption. Keep a usable path for time-sensitive tasks. State which staff can operate it and when the service may safely return to automation. The checklist requires the test because interruption is a plausible operating condition; it does not assume that every Caribbean user has poor connectivity.

Include the cost to the user. Data charges, required hardware, travel to obtain assistance and the time spent re-entering information may change who can complete the process. Measure these where they affect the decision and report the source of any estimate.

## Trace data and error consequences

Document collection purpose, inclusion and exclusion rules, dates, permissions, changes and known omissions. Keep the distinction between data about the intended population and data that can lawfully and validly inform this task. Dataset documentation and model cards offer useful structures for this record [S7-S9].

Choose error metrics from the consequence. A public-information answer may require source accuracy and successful handoff. An eligibility tool needs examination of wrongful denial, wrongful approval, explanation and appeal. Where lawful and appropriate, examine results across meaningful groups and intersections. Do not infer protected traits to fill a missing evaluation column.

A low sample count should narrow the claim. Report the number of cases, collection conditions and uncertainty. Avoid claiming equivalent performance because two point estimates happen to match. Record how sampling choices may omit people who do not use digital services.

## Examine who can maintain and leave the system

Ask who in the organisation can diagnose a failure, update the knowledge source and change a supplier. Test export of the organisation's data in a usable format. Document retention and deletion responsibilities, licence limits and the cost of an exit.

Record whether local staff gain the capability needed to operate the service. This is a practical question about the service's continuity, not a requirement to choose a supplier based on nationality. Compare procurement options on measured suitability and accountable service arrangements.

For environmental claims, state the boundary: direct inference, training allocation, data storage, devices or the wider workflow. Identify what was measured and what was estimated. If supplier information is missing, leave that part unknown. A small model or a local data centre is not automatically environmentally preferable under every energy mix and workload [S3, S17].

## Prepare a human review meeting

Share a short evidence pack before discussion. Ask each reviewer to make an initial judgement independently. Preserve uncertainty and disagreement. During the meeting, focus on cases where the evidence could change the release decision, especially critical concerns.

Leave with a decision log containing:

| Field | Required content |
|---|---|
| Decision | Use allowed within a named scope, restricted use, revision, pause, or further evidence required |
| Accountable person | Name or organisational role with authority to make that decision |
| Evidence | IDs and dates of the records actually reviewed |
| Conditions | Controls and performance limits that must remain true |
| Next test | A concrete task, target participants and an observable outcome |
| Review trigger | Model or context change, incident, control failure or scheduled evidence expiry |

Keep dissent in the record. If a disputed issue cannot be resolved, explain what would settle it and who will obtain that evidence. Publish only the portion that the team is authorised to share.

## Short prompts for common uses

**New country or language:** “Review this proposed expansion. Identify which evidence can transfer, which assumptions need local testing, and which decisions require separate jurisdictional review. Keep all unverified items unknown.”

**Procurement:** “Compare these suppliers for our stated service using the same evidence requirements. Separate vendor claims from inspected tests. Identify exit costs and unanswered local-performance questions. Do not select a winner from missing data.”

**Public-facing content:** “Check this AI-produced page for inaccurate local references, stereotypes, language mismatch and unauthorised cultural representation. Cite the exact text. Give a corrected draft and list facts that need local review.”

**Live-service incident:** “Review this incident within the authorised logs. Identify affected decisions, immediate containment, evidence to preserve, the human owner and the test required before restoring the affected function.”

Source IDs refer to `sources.md`. The examples above are proposed review procedures, not observed deployments.
