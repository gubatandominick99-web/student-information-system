from django.shortcuts import render, redirect
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Student, Teacher
from .forms import StudentForm, TeacherForm
from django.shortcuts import get_object_or_404
# Create your views here.

def dashboard(request):
    return render(request, "students/dashboard.html", {
        "student_count": Student.objects.count(),
        "teacher_count": Teacher.objects.count(),
    })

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
        {"form": form},
    )

def student_list(request):
    students = Student.objects.all()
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


def teacher_list(request):
    teachers = Teacher.objects.all().order_by('last_name', 'first_name')
    search_query = request.GET.get('q', '').strip()
    if search_query:
        teachers = teachers.filter(
            Q(first_name__icontains=search_query)
            | Q(middle_name__icontains=search_query)
            | Q(last_name__icontains=search_query)
            | Q(employee_id__icontains=search_query)
            | Q(subject__icontains=search_query)
            | Q(department__icontains=search_query)
        )
    return render(request, 'students/teacher_list.html', {
        'teachers': Paginator(teachers, 10).get_page(request.GET.get('page')),
        'search_query': search_query,
    })


def teacher_create(request):
    form = TeacherForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('teacher_list')
    return render(request, 'students/teacher_form.html', {'form': form, 'title': 'Add Teacher'})


def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST or None, instance=teacher)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('teacher_list')
    return render(request, 'students/teacher_form.html', {'form': form, 'title': 'Update Teacher'})


def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.delete()
        return redirect('teacher_list')
    return render(request, 'students/teacher_confirm_delete.html', {'teacher': teacher})
