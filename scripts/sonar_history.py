"""Save authentic Sonar measures and trends (last ten instrumented commits)."""
import argparse
import csv
from collections import defaultdict
import json
from pathlib import Path
import os
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from matplotlib import pyplot as plt


MEASURES = ("sqale_index", "coverage", "duplicated_lines_density")
LABELS = ("Debt (minutes)", "Coverage (%)", "Duplicated lines (%)")


def api(host, route, **params):
    """Call a read-only Sonar API without logging the token."""
    request = Request(f"{host.rstrip('/')}/api/{route}?{urlencode(params)}")
    request.add_header("Authorization", "Bearer " + os.environ["SONAR_TOKEN"])
    with urlopen(request, timeout=30) as reply:
        return json.load(reply)


def render(rows, labels=LABELS, keys=MEASURES, destination=Path(".")):
    """Save an editable CSV and figure; omit gaps rather than fabricating zeros."""
    destination.mkdir(parents=True, exist_ok=True)
    identity = next(key for key in ("commit", "date") if key in rows[0])
    columns = [identity, *keys]
    with (destination / "metrics_history.csv").open("w", newline="", encoding="utf-8") as file:
        csv_output = csv.DictWriter(file, fieldnames=columns, extrasaction="ignore")
        csv_output.writeheader()
        csv_output.writerows(rows)
    figure, axes = plt.subplots(3, 1, figsize=(9, 7), sharex=True)
    for axis, key, label in zip(axes, keys, labels):
        points = [(index, float(row[key])) for index, row in enumerate(rows) if row.get(key)]
        if points:
            axis.plot(*(zip(*points)), marker="o", color="#006865")
        axis.set_ylabel(label)
        axis.grid(alpha=0.25)
    pivot_candidates = [(float(rows[i-1][keys[0]]) - float(rows[i][keys[0]]), i)
                        for i in range(1, len(rows))
                        if rows[i-1].get(keys[0]) and rows[i].get(keys[0])]
    if pivot_candidates and max(pivot_candidates)[0] > 0:
        _, pivot = max(pivot_candidates)
        axes[0].annotate("Largest observed drop", (pivot, float(rows[pivot][keys[0]])),
                         xytext=(12, 12), textcoords="offset points")
    axes[-1].set_xticks(range(len(rows)), [row[identity][:10] for row in rows], rotation=30)
    figure.tight_layout()
    figure.savefig(destination / "metrics_history.png", dpi=170)
    plt.close(figure)


def main():
    """Get matching analyses and history; use the local-series option only offline."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path)
    parser.add_argument("--output", type=Path, default=Path("."))
    args = parser.parse_args()
    if args.local:
        with args.local.open(newline="", encoding="utf-8") as source:
            rows = list(csv.DictReader(source))
        render(rows, ("Pylint findings", "Max complexity (CC)", "Exact clone groups"),
               ("pylint_findings", "peak_cc", "clone_groups"), args.output)
        return
    host = os.environ.get("SONAR_HOST_URL", "https://sonarcloud.io")
    component = os.environ["SONAR_PROJECT_KEY"]
    all_rows = defaultdict(dict)
    for entry in api(host, "measures/search_history", component=component,
                     metrics=",".join(MEASURES), ps=100)["measures"]:
        for item in entry["history"]:
            if "value" in item:
                all_rows[item["date"]][entry["metric"]] = item["value"]
    by_commit = api(host, "project_analyses/search", project=component, ps=50)["analyses"]
    for entry in by_commit:
        date, revision = entry.get("date"), entry.get("revision")
        if date in all_rows and revision:
            all_rows[date]["commit"] = revision[:10]
    selected = list({row.get("commit", date): dict(row, date=date)
                     for date, row in sorted(all_rows.items())}.values())[-10:]
    if not selected:
        raise SystemExit("No Sonar history available yet")
    if any("commit" not in row for row in selected):
        for row in selected:
            row.pop("commit", None)
    render(selected, destination=args.output)


if __name__ == "__main__":
    main()
