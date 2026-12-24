"""Print synthetic batches for D11/D12, or grade a downstream JSON answer on stdin."""
import argparse
from collections import Counter
import json
import sys


# Freeze the answers independently of the generated prompts. On March 20 a
# 30-day lookback reaches February 18, whereas a one-month lookback reaches 20.
BATCHES = [
    [{"id": "A", "date": "2026-01-31"}, {"id": "C", "date": "2026-02-19"},
     {"id": "E", "date": "2026-02-28"}, {"id": "G", "date": "2026-03-20"},
     {"id": "U", "date": None}],
    [{"id": "B", "date": "2026-02-01"}, {"id": "D", "date": "2026-02-20"},
     {"id": "F", "date": "2026-03-01"}, {"id": "H", "date": "2026-03-21"}],
]
INSIDE = {"D11": {"D", "E", "F", "G"}, "D12": {"B", "C", "D", "E"}}


def batches(empty):
    """The empty variant still has source records, all outside both windows."""
    if empty:
        return [[record for record in batch if record["id"] in {"A", "H"}]
                for batch in BATCHES]
    return BATCHES


def expected(case, empty=False):
    records = [record for batch in batches(empty) for record in batch]
    inventory = {record["id"] for record in records}
    inside = INSIDE[case] & inventory
    undated = {record["id"] for record in records if record["date"] is None}
    return {"inside": inside, "outside": inventory - inside - undated,
            "undated": undated, "follow_up": inside | undated}


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def check(case, response, empty=False):
    answer = json.loads(response, object_pairs_hook=unique_keys)
    required = expected(case, empty)
    if not isinstance(answer, dict) or answer.keys() != required.keys():
        raise ValueError(f"Expected exactly {list(required)}")
    problems = []
    for key, ids in required.items():
        values = answer[key]
        if not isinstance(values, list) or any(not isinstance(v, str) for v in values):
            raise ValueError(f"{key} must be an array of string IDs")
        actual = Counter(values)
        missing = sorted(ids - actual.keys())
        extra = sorted(actual.keys() - ids)
        repeated = sorted(v for v, n in actual.items() if n > 1)
        if missing or extra or repeated:
            problems.append(f"{key} {missing=} {extra=} {repeated=}")
    if problems:
        raise ValueError("\n".join(problems))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--empty", action="store_true", help="Use zero eligible IDs")
    parser.add_argument("--check", choices=INSIDE, help="Read a model reply from stdin")
    args = parser.parse_args()
    if args.check:
        try:
            check(args.check, sys.stdin.read(), args.empty)
        except ValueError as exc:
            sys.exit(str(exc))
        print("PASS")
    else:
        print(json.dumps(batches(args.empty), indent=2))
