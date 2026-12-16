"""Offline gate: fail on Pylint regression, high complexity or full function clones."""
import ast
from collections import Counter
from pathlib import Path

from pylint.lint import Run
from radon.complexity import cc_visit


def main():
    """Evaluate measurable fallback conditions without pretending to be SonarQube."""
    paths = sorted(Path("app").glob("*.py"))
    result = Run([*map(str, paths), "--score=y"], exit=False)
    score = result.linter.stats.global_note
    complexity = []
    clones = Counter()
    for path in paths:
        source = path.read_text(encoding="utf-8")
        complexity.extend((v.complexity, f"{path}:{v.name}") for v in cc_visit(source))
        clones.update(
            ast.dump(ast.Module(body=f.body, type_ignores=[]))
            for f in ast.parse(source).body
            if isinstance(f, ast.FunctionDef) and len(f.body) >= 5
        )
    highest, location = max(complexity, default=(0, "none"))
    duplicate_groups = sum(count > 1 for count in clones.values())
    print(f"Pylint={score:.2f}/10 (min 9.5); max CC={highest} at {location} (max 5); "
          f"exact duplicate groups={duplicate_groups} (max 0)")
    if score < 9.5 or highest > 5 or duplicate_groups:
        raise SystemExit("Quality Gate: FAILED")
    print("Quality Gate: PASSED")


if __name__ == "__main__":
    main()
