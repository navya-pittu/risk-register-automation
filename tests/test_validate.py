from datetime import date

import pandas as pd
import pytest

from riskreg.validate import check_columns, validate

BASE = {
    "risk_id": "R-1", "title": "t", "category": "c",
    "inherent_likelihood": 4, "inherent_impact": 4, "treatment": "Mitigate",
    "owner": "CISO", "due_date": "2027-01-31", "status": "Open",
    "residual_likelihood": 2, "residual_impact": 2,
}
AS_OF = date(2026, 12, 1)


def checks(**overrides):
    df = pd.DataFrame([{**BASE, **overrides}])
    return {i.check for i in validate(df, AS_OF)}


def test_clean_row_has_no_issues():
    assert checks() == set()


def test_overdue():
    assert "Overdue" in checks(due_date="2026-11-01")


def test_closed_risk_not_overdue():
    assert checks(due_date="2026-11-01", status="Closed") == set()


def test_missing_owner():
    assert "No owner" in checks(owner="")


def test_residual_above_inherent():
    assert "Residual above inherent" in checks(residual_likelihood=5, residual_impact=5)


def test_high_risk_acceptance_needs_signoff():
    found = checks(treatment="Accept", status="Accepted", residual_likelihood=4, residual_impact=3)
    assert "High risk accepted" in found


def test_invalid_rating():
    assert "Invalid rating" in checks(inherent_impact=7)


def test_duplicate_ids():
    df = pd.DataFrame([BASE, BASE])
    assert "Duplicate ID" in {i.check for i in validate(df, AS_OF)}


def test_missing_columns_raise():
    with pytest.raises(ValueError):
        check_columns(pd.DataFrame([{"risk_id": "R-1"}]))


def test_treatment_that_leaves_risk_above_appetite():
    assert "Treatment insufficient" in checks(residual_likelihood=4, residual_impact=3)


def test_medium_acceptance_within_appetite_is_fine():
    assert checks(treatment="Accept", status="Accepted", residual_likelihood=2, residual_impact=3) == set()
