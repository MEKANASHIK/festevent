from django.shortcuts import render, get_object_or_404
from .models import Student


def student_list(request):
    """Display all students with their certificate hyperlinks."""
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {
        'students': students,
        'total_students': students.count(),
    })


def student_detail(request, roll_no):
    """Display individual student details with certificate."""
    student = get_object_or_404(Student, roll_no=roll_no)
    return render(request, 'students/student_detail.html', {
        'student': student,
    })
