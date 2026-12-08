from django.shortcuts import render, redirect
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Student
from .forms import StudentForm
from django.shortcuts import get_object_or_404
# Create your views here.

def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm()

    return render(
        request,
        "students/student_form.html",
        {"form": form, "title": "Add Student"},
    )

def student_list(request):
    students = Student.objects.order_by("last_name", "first_name", "middle_name")
    search_query = request.GET.get("q", "").strip()
    course_filter = request.GET.get("course", "")
    year_level_filter = request.GET.get("year_level", "")

    if search_query:
        students = students.filter(
            Q(first_name__icontains=search_query)
            | Q(middle_name__icontains=search_query)
            | Q(last_name__icontains=search_query)
            | Q(student_id__icontains=search_query)
        )

    if course_filter:
        students = students.filter(course=course_filter)

    if year_level_filter in {"1", "2", "3", "4"}:
        students = students.filter(year_level=int(year_level_filter))

    courses = Student.objects.order_by("course").values_list(
        "course", flat=True
    ).distinct()
    total_students = Student.objects.count()
    total_courses = courses.count()
    total_year_levels = Student.objects.values("year_level").distinct().count()
    result_count = students.count()
    students = Paginator(students, 10).get_page(request.GET.get("page"))

    return render(
        request,
        "students/student_list.html",
        {
            "students": students,
            "courses": courses,
            "search_query": search_query,
            "course_filter": course_filter,
            "year_level_filter": year_level_filter,
            "total_students": total_students,
            "total_courses": total_courses,
            "total_year_levels": total_year_levels,
            "result_count": result_count,
        },
    )


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/student_form.html',
        {
            'form': form,
            'title': 'Update Student'
        }
    )

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(
        request,
        'students/student_confirm_delete.html',
        {'student': student}
    )
