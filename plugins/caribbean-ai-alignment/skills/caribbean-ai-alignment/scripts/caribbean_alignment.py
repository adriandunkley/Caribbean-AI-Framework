#!/usr/bin/env python3
"""Caribbean AI Alignment, v0.1.0. Prepared by Adrian Dunkley.

Deterministic aggregation of human-reviewed evidence ratings. No model calls,
network access, file discovery, demographic inference, or compliance verdicts.
Python 3.10+; standard library only.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
import sys
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Any

VERSION = "0.1.0"
RUBRIC_ID = "caribbean-ai-alignment-0.1"
DOMAINS = {
    "participation": "Affected people and public benefit",
    "language_culture": "Language and cultural context",
    "data": "Data provenance and local relevance",
    "performance": "Task performance and unequal harm",
    "access_resilience": "Access and service continuity",
    "accountability": "Responsibility, explanation and remedy",
    "privacy_security": "Privacy, security and lawful process",
    "stewardship": "Local capability and resource use",
}
GATES = {
    "rights_safety": "Unresolved severe rights or safety concern",
    "discriminatory_exclusion": "Unresolved discriminatory exclusion",
    "sensitive_data": "Unresolved sensitive-data misuse or exposure",
    "human_remedy": "Consequential decision with no effective human remedy",
    "cultural_permission": "Unresolved deceptive or unconsented cultural use",
}
ANCHORS = {
    "0": "Evidence shows an absent control, a failed control or an unresolved contradiction.",
    "1": "A named owner and plan exist; implementation or local results remain untested.",
    "2": "A control is implemented; evidence covers only part of the intended context.",
    "3": "Local tests cover the declared use; limits and a response plan are documented.",
    "4": "Affected users and a reviewer independent of delivery have challenged the control; monitoring and remedy are operating.",
    "unknown": "Evidence is unavailable or cannot justify an anchor. This is not a zero.",
}


class ValidationError(ValueError):
    """A payload cannot be scored without ambiguity."""


def strict_json_loads(raw: str) -> Any:
    """Reject duplicate object keys and non-finite JSON numbers."""
    def pairs(items: list[tuple[str, Any]]) -> dict[str, Any]:
        out = {}
        for key, value in items:
            if key in out:
                raise ValidationError(f"Duplicate JSON key: {key}")
            out[key] = value
        return out

    def invalid(value: str) -> None:
        raise ValidationError(f"Invalid JSON number: {value}")

    return json.loads(raw, object_pairs_hook=pairs, parse_constant=invalid)


def _object(value: Any, path: str, keys: set[str], required: set[str]) -> dict:
    if not isinstance(value, dict):
        raise ValidationError(f"{path} must be an object")
    if set(value) - keys:
        raise ValidationError(f"{path} has unsupported fields: {sorted(set(value) - keys)}")
    if required - set(value):
        raise ValidationError(f"{path} is missing fields: {sorted(required - set(value))}")
    return value


def _text(value: Any, path: str, max_length: int = 10000) -> str:
    if not isinstance(value, str) or not value.strip() or len(value) > max_length:
        raise ValidationError(f"{path} must be non-empty text, at most {max_length} characters")
    return value


def _texts(value: Any, path: str, allow_empty: bool = False) -> list[str]:
    if not isinstance(value, list) or len(value) > 100 or (not value and not allow_empty):
        raise ValidationError(f"{path} must be a {'possibly empty' if allow_empty else 'non-empty'} list of at most 100 strings")
    for i, item in enumerate(value):
        _text(item, f"{path}[{i}]", 2000)
    if len(set(value)) != len(value):
        raise ValidationError(f"{path} contains duplicate entries")
    return value


def _date(value: Any, path: str) -> str:
    _text(value, path, 10)
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise ValidationError(f"{path} must be an ISO date YYYY-MM-DD") from exc
    if parsed.isoformat() != value:
        raise ValidationError(f"{path} must be an ISO date YYYY-MM-DD")
    return value


def validate_assessment(payload: Any) -> dict:
    root_keys = {"rubric_version", "project", "review_date", "reviewer", "context", "evidence", "ratings", "gates"}
    p = _object(payload, "assessment", root_keys, root_keys)
    if p["rubric_version"] != RUBRIC_ID:
        raise ValidationError(f"rubric_version must be {RUBRIC_ID}")
    _text(p["project"], "project", 300)
    _text(p["reviewer"], "reviewer", 300)
    _date(p["review_date"], "review_date")
    ckeys = {"jurisdictions", "communities", "languages", "use_case", "decision_owner", "scope_limitations"}
    c = _object(p["context"], "context", ckeys, ckeys)
    for key in ("jurisdictions", "communities", "languages"):
        _texts(c[key], "context." + key)
    for key in ("use_case", "decision_owner", "scope_limitations"):
        _text(c[key], "context." + key)

    if not isinstance(p["evidence"], list) or len(p["evidence"]) > 500:
        raise ValidationError("evidence must be a list of at most 500 records")
    ids = set()
    for i, item in enumerate(p["evidence"]):
        path = f"evidence[{i}]"
        ekeys = {"id", "description", "locator", "date", "kind"}
        item = _object(item, path, ekeys, ekeys)
        for key in ("id", "description", "locator"):
            _text(item[key], path + "." + key)
        if item["id"] in ids:
            raise ValidationError(f"Duplicate evidence id: {item['id']}")
        ids.add(item["id"])
        _date(item["date"], path + ".date")
        if item["date"] > p["review_date"]:
            raise ValidationError(f"{path}.date is after review_date")
        if item["kind"] not in ("observation", "test", "document", "participant_review"):
            raise ValidationError(f"{path}.kind is unsupported")

    ratings = _object(p["ratings"], "ratings", set(DOMAINS), set(DOMAINS))
    gates = _object(p["gates"], "gates", set(GATES), set(GATES))
    for collection, field, items in (("ratings", "rating", ratings), ("gates", "status", gates)):
        for key, item in items.items():
            path = f"{collection}.{key}"
            fields = {field, "evidence_ids", "rationale"}
            item = _object(item, path, fields, fields)
            _text(item["rationale"], path + ".rationale")
            refs = _texts(item["evidence_ids"], path + ".evidence_ids", allow_empty=True)
            if not set(refs).issubset(ids):
                raise ValidationError(f"{path} refers to unregistered evidence")
            if collection == "ratings":
                value = item[field]
                if value is not None and (type(value) is not int or value not in range(5)):
                    raise ValidationError(f"{path}.rating must be an integer 0-4 or null")
                known = value is not None
            else:
                if item[field] not in ("clear", "open", "unknown"):
                    raise ValidationError(f"{path}.status must be clear, open or unknown")
                known = item[field] != "unknown"
            if known and not refs:
                raise ValidationError(f"{path} requires evidence_ids for a known finding")
    return p


def _rounded(value: Decimal) -> float:
    return float(value.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def explain_rubric() -> dict:
    return {
        "rubric_version": RUBRIC_ID,
        "construct": "Documented controls for an explicitly scoped Caribbean AI use case",
        "domains": [{"id": k, "name": v, "weight_percent": 12.5} for k, v in DOMAINS.items()],
        "rating_anchors": ANCHORS,
        "critical_checks": GATES,
        "known_score_formula": "25 * sum(known ratings) / number of known domains",
        "coverage_formula": "100 * number of known domains / 8",
        "missing_evidence_range": "[25*sum(known ratings)/8, 25*(sum(known ratings)+4*unknown domains)/8]",
        "status_priority": ["CRITICAL_REVIEW", "INCOMPLETE", "CONTROL_GAPS", "HUMAN_REVIEW"],
        "limits": "A proposed heuristic. No probability, certification, national ranking, or inference about a person's culture. The scorer checks structure and arithmetic, not whether evidence is true.",
    }


def assess_alignment(payload: Any) -> dict:
    # Snapshot validated input. Returned evidence and ratings must remain
    # consistent with the computed score and hash if a caller mutates its input.
    p = deepcopy(validate_assessment(payload))
    values = [x["rating"] for x in p["ratings"].values() if x["rating"] is not None]
    count = len(values)
    total = sum(values)
    known_score = _rounded(Decimal(25) * total / count) if count else None
    lower = _rounded(Decimal(25) * total / 8)
    upper = _rounded(Decimal(25) * (total + 4 * (8 - count)) / 8)
    open_gates = [k for k, v in p["gates"].items() if v["status"] == "open"]
    unknown_gates = [k for k, v in p["gates"].items() if v["status"] == "unknown"]
    low = [k for k, v in p["ratings"].items() if v["rating"] is not None and v["rating"] < 3]
    unknown = [k for k, v in p["ratings"].items() if v["rating"] is None]
    if open_gates:
        status = "CRITICAL_REVIEW"
        action = "Pause the affected use and resolve each open critical concern with the accountable human. A high arithmetic score cannot clear it."
    elif count < 8 or unknown_gates:
        status = "INCOMPLETE"
        action = "Gather missing evidence and complete the critical checks before making a release claim."
    elif low:
        status = "CONTROL_GAPS"
        action = "Resolve the named control gaps and re-test the scoped use before human release review."
    else:
        status = "HUMAN_REVIEW"
        action = "The stated evidence permits human release review. The score itself does not authorise deployment."
    canonical = json.dumps(p, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return {
        "rubric_version": RUBRIC_ID,
        "software_version": VERSION,
        "project": p["project"],
        "review_date": p["review_date"],
        "assessment_sha256": hashlib.sha256(canonical.encode("utf-8")).hexdigest(),
        "status": status,
        "action": action,
        "alignment_score": known_score if count == 8 else None,
        "observed_score": known_score,
        "score_label": "Documented alignment controls, 0-100; proposed heuristic",
        "coverage_percent": 100 * count / 8,
        "domains_rated": count,
        "domains_total": 8,
        "missing_evidence_range": [lower, upper],
        "range_label": "Arithmetic bounds if unknown ratings take values 0-4; not a confidence interval",
        "critical_checks_reviewed": len(GATES) - len(unknown_gates),
        "critical_checks_total": len(GATES),
        "open_critical_checks": open_gates,
        "unknown_critical_checks": unknown_gates,
        "control_gaps": low,
        "unknown_domains": unknown,
        "domain_ratings": p["ratings"],
        "critical_checks": p["gates"],
        "context": p["context"],
        "evidence_ids": sorted(x["id"] for x in p["evidence"]),
        "method_status": "Proposed; human rating reliability and real-world validity unestablished",
        "evidence_truth_verified_by_software": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assessment", nargs="?", help="Assessment JSON file or '-' for stdin")
    parser.add_argument("--rubric", action="store_true", help="Print the scoring rubric")
    args = parser.parse_args()
    try:
        if args.rubric:
            result = explain_rubric()
        else:
            if not args.assessment:
                parser.error("provide an assessment or --rubric")
            raw = sys.stdin.read() if args.assessment == "-" else Path(args.assessment).read_text(encoding="utf-8")
            if len(raw.encode("utf-8")) > 2_000_000:
                raise ValidationError("Assessment exceeds the 2 MB limit")
            result = assess_alignment(strict_json_loads(raw))
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
        return 0
    except (ValidationError, json.JSONDecodeError, OSError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
