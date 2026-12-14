from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from .forms import RegisterForm, StudentForm, CourseForm
from .models import Course, Student

def home(request):
    return redirect("dashboard" if request.user.is_authenticated else "login")

def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your account has been created. Welcome!")
        return redirect("dashboard")
    return render(request, "register.html", {"form": form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        login(request, user)
        next_url = request.POST.get("next") or request.GET.get("next")
        if next_url and url_has_allowed_host_and_scheme(
            next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
        ):
            return redirect(next_url)
        return redirect("dashboard")
    return render(request, "login.html", {"form": form, "next": request.GET.get("next", "")})

@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.info(request, "You have been signed out.")
    return redirect("login")

@login_required
def dashboard(request):
    context = {
        "student_count": Student.objects.count(),
        "course_count": Course.objects.count(),
        "active_count": Student.objects.filter(status=Student.Status.ACTIVE).count(),
        "recent_students": Student.objects.select_related().prefetch_related("courses")[:6],
    }
    return render(request, "dashboard.html", context)

@login_required
def student_list(request):
    query = request.GET.get("q", "").strip()
    students = Student.objects.prefetch_related("courses")
    if query:
        students = students.filter(
            Q(first_name__icontains=query) | Q(last_name__icontains=query) |
            Q(email__icontains=query) | Q(phone__icontains=query) |
            Q(courses__name__icontains=query)
        ).distinct()
    paginator = Paginator(students, 10)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "student_list.html", {"page_obj": page_obj, "query": query})

@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student.objects.prefetch_related("courses"), pk=pk)
    return render(request, "student_detail.html", {"student": student})

@login_required
def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        student = form.save()
        messages.success(request, f"{student.full_name} was added successfully.")
        return redirect("student_detail", pk=student.pk)
    return render(request, "student_form.html", {"form": form, "page_title": "Add student"})

@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student details updated.")
        return redirect("student_detail", pk=student.pk)
    return render(request, "student_form.html", {"form": form, "page_title": "Edit student", "student": student})

@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        name = student.full_name
        student.delete()
        messages.success(request, f"{name} was deleted.")
        return redirect("student_list")
    return render(request, "delete_confirmation.html", {
        "object": student, "cancel_url": "student_detail", "cancel_pk": student.pk,
        "object_type": "student",
    })

@login_required
def course_list(request):
    courses = Course.objects.prefetch_related("students")
    return render(request, "course_list.html", {"courses": courses})

@login_required
def course_create(request):
    form = CourseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        course = form.save()
        messages.success(request, f"{course.name} was created.")
        return redirect("course_list")
    return render(request, "course_form.html", {"form": form, "page_title": "Add course"})

@login_required
def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)
    form = CourseForm(request.POST or None, instance=course)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Course updated.")
        return redirect("course_list")
    return render(request, "course_form.html", {"form": form, "page_title": "Edit course", "course": course})

@login_required
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        name = course.name
        course.delete()
        messages.success(request, f"{name} was deleted.")
        return redirect("course_list")
    return render(request, "delete_confirmation.html", {
        "object": course, "cancel_url": "course_list", "object_type": "course",
    })
