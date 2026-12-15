# test_grades.py — ACTIVITY 2 STARTER
# Goal: at least 8 tests, use @pytest.mark.parametrize at least once,
#       and reach at least 90% coverage of grades.py.
#
# Run:   python -m pytest -v
#        python -m pytest --cov=grades --cov-report=term-missing
import pytest

from grades import compute_final_grade, remark


# ------------------------------------------------------------------
# EXAMPLE (keep it — it counts as 1 of your 8 tests)
# Arrange · Act · Assert, like Slide 17.
# ------------------------------------------------------------------
def test_typical_scores():
    prelim, midterm, finals = 80, 85, 90          # Arrange
    result = compute_final_grade(prelim, midterm, finals)  # Act
    assert result == pytest.approx(85.5)          # Assert: 24 + 25.5 + 36
    # Tip: use pytest.approx() when comparing decimals (floats).


@pytest.mark.parametrize(
    "final_grade, expected",
    [
        (74.99, "FAILED"),
        (75.0, "PASSED"),
        (75.01, "PASSED"),
    ],
)
def test_remark_boundaries(final_grade, expected):
    assert remark(final_grade) == expected


@pytest.mark.parametrize(
    "prelim, midterm, finals",
    [
        (-1, 80, 80),
        (101, 80, 80),
        (80, -0.01, 80),
        (80, 100.01, 80),
        (80, 80, -5),
        (80, 80, 105),
    ],
)
def test_compute_final_grade_invalid_scores(prelim, midterm, finals):
    with pytest.raises(ValueError):
        compute_final_grade(prelim, midterm, finals)