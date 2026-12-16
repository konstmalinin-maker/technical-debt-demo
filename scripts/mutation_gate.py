"""Require a mutation score strictly above 70%."""
import json
from collections import Counter
from pathlib import Path


def main():
    """Aggregate mutmut 3.x metadata and enforce the threshold."""
    results = Counter()
    for path in Path("mutants").rglob("*.meta"):
        info = json.loads(path.read_text(encoding="utf-8"))
        results.update(info.get("exit_code_by_key", {}).values())
    killed = results[1]
    total = sum(results.values())
    if not total:
        raise SystemExit("FAIL: no mutation results")
    if set(results) - {0, 1, 33, 35, 36}:
        raise SystemExit(f"FAIL: incomplete or unknown mutation outcomes: {dict(results)}")
    score = 100 * killed / total
    print(f"Mutation Score: {killed}/{total} = {score:.2f}%; exit codes: {dict(results)}")
    if score <= 70:
        raise SystemExit("FAIL: mutation score must be > 70%")


if __name__ == "__main__":
    main()
