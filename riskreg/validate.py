"""Data-quality and governance checks on a risk register.

Each check returns a list of Issue objects so the report can show exactly
which risks need attention and why — the same things an auditor or a
risk committee would flag.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

import pandas as pd

from .scoring import RISK_APPETITE_MAX

REQUIRED_COLUMNS = [
    "risk_id", "title", "category", "inherent_likelihood", "inherent_impact",
    "treatment", "owner", "due_date", "status",
    "residual_likelihood", "residual_impact",
]

VALID_TREATMENTS = {"Mitigate", "Transfer", "Accept", "Avoid"}
VALID_STATUSES = {"Open", "In progress", "Accepted", "Closed"}
CLOSED_STATUSES = {"Closed", "Accepted"}


@dataclass(frozen=True)
class Issue:
    risk_id: str
    severity: str  # "Error" blocks reporting accuracy; "Warning" needs follow-up
    check: str
    detail: str


def check_columns(df: pd.DataFrame) -> None:
    """Raise if the register is missing required columns."""
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Risk register is missing required columns: {', '.join(missing)}")


def validate(df: pd.DataFrame, as_of: date) -> list[Issue]:
    """Run every check and return all issues found."""
    check_columns(df)
    issues: list[Issue] = []
    issues += _duplicate_ids(df)
    for _, row in df.iterrows():
        rid = str(row["risk_id"])
        issues += _range_checks(rid, row)
        issues += _owner_check(rid, row)
        issues += _treatment_checks(rid, row)
        issues += _due_date_checks(rid, row, as_of)
        issues += _residual_vs_inherent(rid, row)
    return issues


def _duplicate_ids(df: pd.DataFrame) -> list[Issue]:
    dupes = df["risk_id"][df["risk_id"].duplicated()].unique()
    return [Issue(str(d), "Error", "Duplicate ID", "Risk ID appears more than once") for d in dupes]


def _range_checks(rid: str, row: pd.Series) -> list[Issue]:
    out = []
    for col in ("inherent_likelihood", "inherent_impact", "residual_likelihood", "residual_impact"):
        value = row[col]
        if pd.isna(value) or not float(value).is_integer() or not 1 <= int(value) <= 5:
            out.append(Issue(rid, "Error", "Invalid rating", f"{col} must be a whole number 1-5 (got {value!r})"))
    return out


def _owner_check(rid: str, row: pd.Series) -> list[Issue]:
    owner = row["owner"]
    if pd.isna(owner) or not str(owner).strip():
        return [Issue(rid, "Error", "No owner", "Every risk needs an accountable owner")]
    return []


def _treatment_checks(rid: str, row: pd.Series) -> list[Issue]:
    out = []
    treatment = str(row["treatment"]).strip()
    if treatment not in VALID_TREATMENTS:
        out.append(Issue(rid, "Error", "Invalid treatment", f"'{treatment}' is not one of {sorted(VALID_TREATMENTS)}"))
    status = str(row["status"]).strip()
    if status not in VALID_STATUSES:
        out.append(Issue(rid, "Error", "Invalid status", f"'{status}' is not one of {sorted(VALID_STATUSES)}"))
    if treatment == "Accept":
        try:
            residual = int(row["residual_likelihood"]) * int(row["residual_impact"])
        except (TypeError, ValueError):
            return out
        if residual > RISK_APPETITE_MAX:
            out.append(Issue(
                rid, "Warning", "High risk accepted",
                f"Residual score {residual} is above appetite ({RISK_APPETITE_MAX}) "
                "— requires documented executive sign-off",
            ))
        if status != "Accepted":
            out.append(Issue(rid, "Warning", "Acceptance not recorded",
                             "Treatment is Accept but status is not 'Accepted'"))
    return out


def _due_date_checks(rid: str, row: pd.Series, as_of: date) -> list[Issue]:
    raw = row["due_date"]
    if pd.isna(raw) or not str(raw).strip():
        if str(row["status"]).strip() not in CLOSED_STATUSES:
            return [Issue(rid, "Error", "No due date", "Open risks need a target remediation date")]
        return []
    try:
        due = pd.to_datetime(raw).date()
    except (ValueError, TypeError):
        return [Issue(rid, "Error", "Invalid due date", f"Could not parse {raw!r}")]
    if due < as_of and str(row["status"]).strip() not in CLOSED_STATUSES:
        days = (as_of - due).days
        return [Issue(rid, "Warning", "Overdue", f"Due {due.isoformat()} — {days} days overdue")]
    return []


def _residual_vs_inherent(rid: str, row: pd.Series) -> list[Issue]:
    try:
        inherent = int(row["inherent_likelihood"]) * int(row["inherent_impact"])
        residual = int(row["residual_likelihood"]) * int(row["residual_impact"])
    except (TypeError, ValueError):
        return []
    if residual > inherent:
        return [Issue(rid, "Error", "Residual above inherent",
                      f"Residual {residual} is higher than inherent {inherent} — check the ratings")]
    if residual > RISK_APPETITE_MAX and str(row["treatment"]).strip() != "Accept":
        return [Issue(rid, "Warning", "Treatment insufficient",
                      f"Planned treatment leaves residual {residual}, above appetite ({RISK_APPETITE_MAX})")]
    return []
