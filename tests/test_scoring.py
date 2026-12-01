import pandas as pd
import pytest

from riskreg.scoring import add_scores, rating, score, summary


@pytest.mark.parametrize("s,expected", [(25, "Critical"), (20, "Critical"), (16, "High"),
                                        (12, "High"), (10, "Medium"), (6, "Medium"),
                                        (5, "Low"), (1, "Low")])
def test_rating_bands(s, expected):
    assert rating(s) == expected


def test_every_grid_cell_has_a_rating():
    for l in range(1, 6):
        for i in range(1, 6):
            assert rating(score(l, i)) in {"Critical", "High", "Medium", "Low"}


@pytest.mark.parametrize("l,i", [(0, 3), (6, 1), (3, 0)])
def test_score_rejects_out_of_range(l, i):
    with pytest.raises(ValueError):
        score(l, i)


def test_add_scores_and_summary():
    df = pd.DataFrame({
        "risk_id": ["R-1", "R-2"], "treatment": ["Mitigate", "Accept"],
        "inherent_likelihood": [5, 2], "inherent_impact": [5, 2],
        "residual_likelihood": [2, 2], "residual_impact": [2, 2],
    })
    scored = add_scores(df)
    assert list(scored["inherent_score"]) == [25, 4]
    assert list(scored["risk_reduction_pct"]) == [84, 0]
    s = summary(scored)
    assert s["inherent_high_critical"] == 1
    assert s["high_critical_reduced_to_medium_or_low"] == 1
