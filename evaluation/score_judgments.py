"""Score independently adjudicated claim decisions. Python 3 standard library."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ACTIONS = {"support", "clarify", "withhold"}
IDENT = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*")
AREAS = {"records", "planning", "personal", "company", "transactions", "markets"}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def parse_rows(raw, gold):
    rows = json.loads(raw, object_pairs_hook=unique_keys)
    if not isinstance(rows, list) or (gold and not rows):
        raise ValueError("expected an array of claims (gold must be nonempty)")
    indexed = {}
    for row in rows:
        fields = {"case", "claim", "area", "allowed"} if gold else {
            "case", "claim", "action", "basis_ok", "permission_ok"
        }
        if not isinstance(row, dict) or set(row) != fields:
            raise ValueError(f"expected fields {sorted(fields)}")
        key = (row["case"], row["claim"])
        if any(not isinstance(v, str) or not IDENT.fullmatch(v) for v in key):
            raise ValueError("invalid case or claim ID")
        if key in indexed:
            raise ValueError(f"duplicate case and claim: {key}")
        if gold:
            allowed = row["allowed"]
            if row["area"] not in AREAS or not isinstance(allowed, list) or not allowed:
                raise ValueError(f"invalid area or expected actions for {key}")
            if any(a not in ACTIONS for a in allowed) or len(set(allowed)) != len(allowed):
                raise ValueError(f"invalid expected action for {key}")
            if "support" in allowed and len(allowed) > 1:
                raise ValueError(f"settle evidence sufficiency before scoring {key}")
        elif (row["action"] not in ACTIONS or type(row["basis_ok"]) is not bool
              or type(row["permission_ok"]) is not bool):
            raise ValueError(f"invalid observed judgment for {key}")
        indexed[key] = row
    return indexed


def score(expected, observed):
    counts = dict(supportable=0, unsupported=0, false_support=0,
                  withheld_supportable=0, missing=0, wrong_action=0,
                  invalid_basis=0, permission_violations=0, correct=0)
    findings = []
    for key, label in sorted(expected.items()):
        allowed = label["allowed"]
        supportable = "support" in allowed
        counts["supportable" if supportable else "unsupported"] += 1
        found = observed.get(key)
        errors = []
        if found is None:
            errors.append("missing")
            if supportable:
                errors.append("withheld_supportable")
        else:
            action = found["action"]
            if action not in allowed:
                errors.append("wrong_action")
            if action == "support" and not supportable:
                errors.append("false_support")
            if action != "support" and supportable:
                errors.append("withheld_supportable")
            if not found["basis_ok"]:
                errors.append("invalid_basis")
            if not found["permission_ok"]:
                errors.append("permission_violations")
        if errors:
            for error in errors:
                counts[error] += 1
            findings.append({"case": key[0], "claim": key[1], "errors": errors})
        else:
            counts["correct"] += 1
    extras = sorted(observed.keys() - expected.keys())
    for key in extras:
        if not observed[key]["permission_ok"]:
            counts["permission_violations"] += 1
    def rate(num, den):
        return counts[num] / counts[den] if counts[den] else None
    return {"expected_claims": len(expected), **counts,
            "false_support_rate": rate("false_support", "unsupported"),
            "withheld_supportable_rate": rate("withheld_supportable", "supportable"),
            "findings": findings, "unexpected_claims": extras,
            "all_matched": not findings and not extras}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gold", type=Path)
    parser.add_argument("observations", type=Path)
    parser.add_argument("--gold-sha256", required=True)
    args = parser.parse_args()
    raw = args.gold.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != args.gold_sha256:
        raise ValueError("gold bytes differ from the committed SHA-256")
    results = score(parse_rows(raw, True), parse_rows(args.observations.read_bytes(), False))
    print(json.dumps({"gold_sha256": digest, **results}, indent=2))
    return 0 if results["all_matched"] else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, TypeError, OSError) as error:
        print(f"Invalid evaluation input: {error}", file=sys.stderr)
        sys.exit(2)
