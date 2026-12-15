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
    "prelim, midterm, finals, expected",
    [
        (70, 75, 80, 75.5),
        (60, 65, 70, 65.5),
        (88.5, 91.2, 84.3, 87.63),
    ],
)
def test_compute_final_grade_normal(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected)


def test_compute_final_grade_zero_and_hundred():
    assert compute_final_grade(0, 0, 0) == pytest.approx(0.0)
    assert compute_final_grade(100, 100, 100) == pytest.approx(100.0)

def test_remark_passed():
    assert remark(75) == "PASSED"
    assert remark(80) == "PASSED"

def test_remark_failed():
    assert remark(74) == "FAILED"
    assert remark(60) == "FAILED"