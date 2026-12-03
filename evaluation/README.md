# Evaluation record

## Current release verification

Thirty-five software tests cover 22 scorer checks and 13 actual-subprocess protocol checks. Scorer tests include 80 seeded transitions and all 25 completions of two unknown ratings.

Run from the repository root:

```sh
python3 tools/verify_release.py
```

To save a fresh result, use `python3 tools/verify_release.py --record`. The [current verification record](current-verification.json) contains the reproducible command, runtime, result and source-file checksums. The [test output](test-output.txt) records the executed checks. The [source manifest](source-manifest.json) records repository-relative paths and hashes for the canonical skill, complete platform packages and applicable papers.

## Package checks

All three platform archives were built with `tools/package_skill.py`, opened and checked for ZIP integrity and the required skill-root `SKILL.md`. See [package-build-check.json](package-build-check.json). These checks establish packaging integrity; they do not establish execution in a vendor account.

## Development observations

The methods paper records an earlier 31-test run, including nine protocol checks. The current adapter is version 0.1.1 and its expanded transport suite contains 13 tests. The rubric and canonical scorer remain version 0.1.0.

The articles and papers describe proposed methods, documented software behaviour and further validation work. Their historical counts are not a claim that the current suite is the same test source. The published checks can be rerun against this release.

## What the evidence supports

The software tests support the defined arithmetic, input handling and local protocol behaviours covered by those cases. The worked examples are constructed. Skill instructions establish intended operation; model responses can still vary.

Native Claude, Gemini and ChatGPT execution was not tested in this release verification. No human-participant study, reviewer-reliability estimate, workplace benefit or calibrated probability is established. The weights and interpretation of any score remain proposed design choices. Software cannot establish whether the evidence supplied by a reviewer is true.

The [plugin verification report](plugin-review-2026-12-03.md) documents transport regressions and a limited live-stdio interoperability check. Its optional SDK smoke script stays outside the standard-library test suite.
