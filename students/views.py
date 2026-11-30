from django.shortcuts import render

from student_data import STUDENTS
from student_search import find_student


def search(request):
    """Numara sorgusunu yürütür ve sonucu şablona aktarır."""
    context = {"message": "Öğrenci numarası giriniz.", "student": None}

    student_no = request.GET.get("student_no")
    if student_no is not None:
        student = find_student(STUDENTS, student_no)
        if student is not None:
            context = {"message": "Öğrenci bulundu.", "student": student}
        else:
            context = {"message": "Öğrenci bulunamadı.", "student": None}

    return render(request, "students/search.html", context)
