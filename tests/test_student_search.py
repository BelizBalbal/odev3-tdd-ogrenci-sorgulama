"""find_student birim testleri; senaryo sırasıyla yazılmıştır."""
import copy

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


def test_s8_queries_do_not_change_source_records_or_order():
    original = copy.deepcopy(STUDENTS)

    for student_no in ["20260001", "20260002", "99999999", "2026", ""]:
        find_student(STUDENTS, student_no)

    assert STUDENTS == original


def test_s8_repeated_query_gives_same_result():
    first = find_student(STUDENTS, "20260003")
    second = find_student(STUDENTS, "20260003")

    assert first == second == {"student_no": "20260003", "full_name": "İpek Şen"}


def test_s8_changing_returned_record_does_not_change_source():
    # Paylaşılan STUDENTS bozulup diğer testleri etkilemesin diye kopya kullanılır.
    students = copy.deepcopy(STUDENTS)

    result = find_student(students, "20260001")
    result["full_name"] = "Değiştirilmiş Ad"

    assert students == STUDENTS
    assert find_student(students, "20260001")["full_name"] == "Ada Deniz"
