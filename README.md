<p align="center">
  <img src="assets/caribbean-ai-framework-banner.jpg" alt="Folded-paper Caribbean communities connected around a shared AI review" width="100%" />
</p>

# Caribbean AI Framework

Assess an AI project for a named Caribbean setting. The Caribbean AI Alignment skill keeps local evidence, missing controls and serious concerns beside a proposed alignment score.

Developed by [Adrian Dunkley](https://adriandunkley.net/).

The review covers participation, language and culture, data, performance, access and resilience, accountability, privacy and security, and stewardship. Five critical checks prevent a high average from clearing an unresolved serious concern.

## Start here

| Your next step | Open |
|---|---|
| Use the Claude version | [Setup and complete package](platforms/claude/) |
| Use the Gemini version | [Setup and complete package](platforms/gemini/) |
| Use the ChatGPT version | [Setup and complete package](platforms/chatgpt/) |
| Inspect the core method | [Canonical skill](skills/caribbean-ai-alignment/) |
| Read the backstory and worked example | [Article](https://adriandunkley.net/blog/caribbean-ai-alignment-skill.html) · [Preserved article source](articles/caribbean-ai-alignment-skill.html) |
| Inspect the evidence and tests | [Evaluation record](evaluation/) |

Clone the repository or choose **Code → Download ZIP**. Keep each platform skill folder intact: its reference files and scripts are part of the method.

```bash
git clone https://github.com/adriandunkley/Caribbean-AI-Framework.git
cd Caribbean-AI-Framework
```

## Try one real task

> Use Caribbean AI Alignment on this project: [project]. The jurisdictions, communities, languages, intended use and decision owner are [context]. Here are the evidence records and known gaps: [evidence]. Assess every domain and critical check, explain contradictions, withhold the full score where evidence is missing, and identify what the accountable people need to resolve.

Supply only material you are authorised to use. Identify the outcome, relevant evidence and decisions that remain yours. Ask the assistant to distinguish what it observed from what it inferred.

## How the method works

Begin with actual jurisdictions, communities, languages and service conditions. Register evidence, connect every known rating to its evidence IDs, examine critical concerns separately, and calculate only after human review. A missing domain withholds the full score; an open critical check takes priority at any numerical score. Local participants and the accountable owner determine whether the evidence is adequate for the intended use.

![Overview of Caribbean AI Framework](assets/caribbean-ai-alignment-overview.svg)

The [review process diagram](assets/caribbean-ai-alignment-review-process.svg) shows how findings lead to the next action.

### Reference material

- [methodology.md](skills/caribbean-ai-alignment/references/methodology.md)
- [context-checklist.md](skills/caribbean-ai-alignment/references/context-checklist.md)
- [sources.md](skills/caribbean-ai-alignment/references/sources.md)

## Run the calculator

Python 3.10 or later is sufficient. The calculator uses the standard library and makes no network calls.

```bash
python3 skills/caribbean-ai-alignment/scripts/caribbean_alignment.py examples/caribbean-ai-alignment/incomplete-local-review.json
```

The examples are constructed inputs. Replace them with evidence reviewed for your own task; do not treat their ratings as defaults.

## Methods and local plugin

Read the [methods and validation design](papers/caribbean-ai-alignment-methods.md). It is a conceptual working paper with proposed human evaluation.

The [local MCP plugin](plugins/caribbean-ai-alignment/) exposes the same deterministic calculation to a compatible local client. See its setup instructions and scope limits before use.

## Evidence and limits

This is a proposed assessment of documented controls. It is not a certification, national ranking, cultural identity score or estimate of harm probability. The software validates structure and arithmetic, not the truth of evidence. A local MCP adapter is supplied; no hosted marketplace publication or universal client compatibility is claimed.

The [evaluation record](evaluation/README.md) separates preserved development observations from the reproducible verification performed for this release. Calculator tests establish defined software behaviour; they do not establish reliable model compliance, equivalent results across hosts or measured human benefits. Claude, Gemini and ChatGPT execution must be checked in the account and workspace where you intend to use the skill.

## Related skills

- [Kill My Startup](https://github.com/adriandunkley/Kill-My-Startup)
- [AI Chief of Staff](https://github.com/adriandunkley/AI-Chief-of-Staff)
- [Survival Guide for the AI Apocalypse](https://github.com/adriandunkley/Survival-Guide-for-the-AI-Apocalypse)
- [Caribbean AI Framework](https://github.com/adriandunkley/Caribbean-AI-Framework)

## Licence

[MIT](LICENSE). Referenced research and third-party quotations retain their original rights and attribution.
