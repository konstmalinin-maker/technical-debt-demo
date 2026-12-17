"""Plot measured SonarQube local snapshots with the negative branch separate."""
import csv
from pathlib import Path

from matplotlib import pyplot as plt

folder = Path(__file__).resolve().parent
with (folder / "metrics_history.csv").open(newline="", encoding="utf-8") as source:
    rows = list(csv.DictReader(source))
assert len(rows) == len({row["commit"] for row in rows}) == 10
assert [row["lineage"] for row in rows] == ["main"] * 9 + ["negative-branch"]
assert rows[0]["sqale_index"] == "28" and rows[8]["sqale_index"] == "0"
fig, axes = plt.subplots(3, 1, figsize=(10, 6), sharex=True)
labels = (
    ("sqale_index", "Technical debt, min"),
    ("coverage", "Coverage, %"),
    ("duplicated_lines_density", "Duplication, %"),
)
for ax, (metric, label) in zip(axes, labels):
    y = [float(row[metric]) for row in rows]
    ax.plot(range(9), y[:9], "-o", label="main")
    ax.plot([7, 9], [y[7], y[9]], "--D", color="firebrick", label="negative branch")
    ax.axvspan(1.5, 4.5, alpha=0.13, color="seagreen")
    ax.set_ylabel(label)
    ax.grid(alpha=0.3)
axes[0].legend()
axes[0].set_title("Measured SonarQube Community Build replay (10 Git revisions)")
axes[-1].set_xticks(range(10), [row["commit"][:7] for row in rows], rotation=25)
fig.tight_layout()
fig.savefig(folder / "metrics_history.png", dpi=160)
print("Verified ten measured revisions; graph written.")
