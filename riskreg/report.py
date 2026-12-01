"""Build a Markdown risk report from a scored register."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pandas as pd

from .scoring import RATING_ORDER, summary
from .validate import Issue

RATING_ICONS = {"Critical": "🔴", "High": "🟠", "Medium": "🟡", "Low": "🟢"}


def _table(headers: list[str], rows: list[list]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def build_report(df: pd.DataFrame, issues: list[Issue], as_of: date,
                 heatmap_file: str, bar_file: str) -> str:
    s = summary(df)
    errors = [i for i in issues if i.severity == "Error"]
    warnings = [i for i in issues if i.severity == "Warning"]

    parts = [
        "# Risk Register Report",
        f"_Generated {as_of.isoformat()} · {s['total_risks']} risks assessed_",
        "",
        "## Executive summary",
        f"- **{s['inherent_high_critical']} of {s['total_risks']}** risks are rated Critical or High today, outside the risk appetite.",
        f"- After planned treatments, **{s['high_critical_reduced_to_medium_or_low']}** of those drop to Medium or Low.",
        f"- Average risk score falls from **{s['avg_inherent_score']}** to **{s['avg_residual_score']}** (out of 25).",
        f"- Data-quality review found **{len(errors)} error(s)** and **{len(warnings)} warning(s)** that need follow-up.",
        "",
        "## Risk profile",
        _table(["Rating", "Current", "Target residual"],
               [[f"{RATING_ICONS[r]} {r}", s["inherent_counts"][r], s["residual_counts"][r]] for r in RATING_ORDER]),
        "",
        f"![Inherent vs residual heat maps]({heatmap_file})",
        "",
        f"![Risks by rating]({bar_file})",
        "",
        "## Treatment strategy",
        _table(["Treatment", "Risks"], [[k, v] for k, v in sorted(s["treatment_counts"].items())]),
        "",
        "## Top risks (by current score)",
    ]

    top = df.sort_values(["inherent_score", "risk_id"], ascending=[False, True]).head(10)
    parts.append(_table(
        ["ID", "Risk", "Current", "Target", "Reduction", "Owner", "Due", "Status"],
        [[r.risk_id, r.title,
          f"{RATING_ICONS[r.inherent_rating]} {r.inherent_score}",
          f"{RATING_ICONS[r.residual_rating]} {r.residual_score}",
          f"{r.risk_reduction_pct}%", r.owner, r.due_date, r.status] for r in top.itertuples()],
    ))

    parts += ["", "## Items needing attention"]
    if issues:
        order = {"Error": 0, "Warning": 1}
        parts.append(_table(
            ["Risk", "Severity", "Check", "Detail"],
            [[i.risk_id, i.severity, i.check, i.detail]
             for i in sorted(issues, key=lambda i: (order[i.severity], i.risk_id))],
        ))
    else:
        parts.append("No data-quality or governance issues found. ✅")

    parts += ["", "## Full register",
              _table(["ID", "Risk", "Category", "Treatment", "NIST CSF 2.0", "ISO 27001", "Current", "Target"],
                     [[r.risk_id, r.title, r.category, r.treatment, r.nist_csf, r.iso_27001,
                       f"{r.inherent_score} ({r.inherent_rating})",
                       f"{r.residual_score} ({r.residual_rating})"] for r in df.itertuples()]),
              "",
              "---",
              "_Scoring: likelihood × impact on a 5×5 matrix. "
              "Critical 20–25 · High 12–19 · Medium 6–11 · Low 1–5. "
              "Risk appetite: residual score of 11 or lower._",
              ""]
    return "\n".join(parts)


def write_report(text: str, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path
