"""Risk scoring for a 5x5 likelihood x impact matrix.

Score = likelihood x impact (1-25). Rating bands and risk appetite follow the
scoring method in the Northbridge NIST CSF 2.0 assessment:
Low 1-5 · Medium 6-11 · High 12-19 · Critical 20-25. Residual risk above 11
exceeds appetite.
"""

from __future__ import annotations

import pandas as pd

# (minimum score, rating) — checked from highest to lowest.
RATING_BANDS: list[tuple[int, str]] = [
    (20, "Critical"),
    (12, "High"),
    (6, "Medium"),
    (1, "Low"),
]

# Highest residual score the organization will accept (Medium or below).
RISK_APPETITE_MAX = 11

RATING_ORDER = ["Critical", "High", "Medium", "Low"]

RATING_COLORS = {
    "Critical": "#C0392B",
    "High": "#E67E22",
    "Medium": "#F4D03F",
    "Low": "#58B368",
}


def score(likelihood: int, impact: int) -> int:
    """Return the 5x5 risk score, validating the inputs."""
    for name, value in (("likelihood", likelihood), ("impact", impact)):
        if not isinstance(value, (int,)) or isinstance(value, bool):
            raise TypeError(f"{name} must be an integer, got {value!r}")
        if not 1 <= value <= 5:
            raise ValueError(f"{name} must be between 1 and 5, got {value}")
    return likelihood * impact


def rating(risk_score: int) -> str:
    """Map a 1-25 score to Critical / High / Medium / Low."""
    if not 1 <= risk_score <= 25:
        raise ValueError(f"score must be between 1 and 25, got {risk_score}")
    for minimum, label in RATING_BANDS:
        if risk_score >= minimum:
            return label
    raise AssertionError("unreachable")  # pragma: no cover


def add_scores(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of the register with score, rating and reduction columns."""
    out = df.copy()
    for prefix in ("inherent", "residual"):
        out[f"{prefix}_score"] = [
            score(int(l), int(i))
            for l, i in zip(out[f"{prefix}_likelihood"], out[f"{prefix}_impact"])
        ]
        out[f"{prefix}_rating"] = out[f"{prefix}_score"].map(rating)
    out["risk_reduction_pct"] = (
        (out["inherent_score"] - out["residual_score"]) / out["inherent_score"] * 100
    ).round(0).astype(int)
    return out


def summary(df: pd.DataFrame) -> dict:
    """Headline numbers for the executive summary."""
    scored = df if "inherent_rating" in df else add_scores(df)
    high_crit = scored["inherent_rating"].isin(["Critical", "High"])
    reduced = high_crit & scored["residual_rating"].isin(["Medium", "Low"])
    return {
        "total_risks": int(len(scored)),
        "inherent_counts": _counts(scored["inherent_rating"]),
        "residual_counts": _counts(scored["residual_rating"]),
        "inherent_high_critical": int(high_crit.sum()),
        "high_critical_reduced_to_medium_or_low": int(reduced.sum()),
        "avg_inherent_score": round(float(scored["inherent_score"].mean()), 1),
        "avg_residual_score": round(float(scored["residual_score"].mean()), 1),
        "treatment_counts": scored["treatment"].value_counts().to_dict(),
    }


def _counts(series: pd.Series) -> dict:
    counts = series.value_counts()
    return {r: int(counts.get(r, 0)) for r in RATING_ORDER}
