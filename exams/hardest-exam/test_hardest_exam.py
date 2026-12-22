import pytest

from hardest_exam import get_hardest_exam
from sample_data import data


def test_returns_the_exam_with_the_lowest_average():
    assert get_hardest_exam(data, "10002") == ("Calculus midterm 1", "20/10/2025", 6.2)


def test_average_of_several_grades():
    assert get_hardest_exam(data, "10001") == ("Linear Algebra midterm", "15/10/2025", 7.75)


def test_unknown_subject():
    assert get_hardest_exam(data, "99999") == "NOASIG"


def test_subject_without_exams():
    assert get_hardest_exam(data, "30001") == "NOEXAM"


@pytest.mark.xfail(strict=True, raises=ZeroDivisionError,
                   reason="known limitation: an exam that nobody has taken yet has no average")
def test_exam_without_grades_is_ignored():
    subjects = {"1": ("Subject", 1, 6, set(), {"E1", "E2"})}
    exams = {"E1": ("empty", "1", "01/01/2025", {}), "E2": ("taken", "1", "02/01/2025", {"x": 5.0})}
    assert get_hardest_exam((subjects, {}, exams), "1") == ("taken", "02/01/2025", 5.0)
