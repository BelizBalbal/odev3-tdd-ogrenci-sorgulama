"""find_student birim testleri; senaryo sırasıyla yazılmıştır."""
from student_data import STUDENTS
from student_search import find_student


def test_s2_finds_first_student_by_number():
    result = find_student(STUDENTS, "20260001")

    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}
