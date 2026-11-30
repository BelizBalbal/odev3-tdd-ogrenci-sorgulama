"""find_student birim testleri; senaryo sırasıyla yazılmıştır."""
from student_data import STUDENTS
from student_search import find_student


def test_s2_finds_first_student_by_number():
    result = find_student(STUDENTS, "20260001")

    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}


def test_s3_finds_second_student_not_fixed_to_first():
    result = find_student(STUDENTS, "20260002")

    assert result == {"student_no": "20260002", "full_name": "Ege Kaya"}


def test_s4_unknown_number_returns_none():
    assert find_student(STUDENTS, "99999999") is None


def test_s5_partial_number_does_not_match():
    assert find_student(STUDENTS, "2026") is None
    assert find_student(STUDENTS, "0001") is None


def test_s5_leading_zero_is_part_of_the_number():
    assert find_student(STUDENTS, "2026004") is None
    assert find_student(STUDENTS, "02026004") == {
        "student_no": "02026004",
        "full_name": "Oğuz Eren",
    }


def test_s6_empty_query_returns_none():
    assert find_student(STUDENTS, "") is None
