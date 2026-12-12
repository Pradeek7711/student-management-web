from django.shortcuts import render,redirect
from django.core.paginator import Paginator
from django.contrib import messages
from .models import Student
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.utils.http import url_has_allowed_host_and_scheme
from django.db.models import Avg, Max
import csv
from django.http import HttpResponse
from django.db import connection
from django.http import JsonResponse
from django.contrib.admin.views.decorators import staff_member_required

@login_required
def home(request):

    query = request.GET.get("search", "")

    students = Student.objects.all()
    courses = Student.objects.values_list(
    "course", flat=True
    ).distinct().order_by("course")

    course = request.GET.get("course", "")
    sort_by = request.GET.get("sort", "")
    if course:
        students = students.filter(course__iexact=course)
    if sort_by == "name":
        students = students.order_by("name")

    elif sort_by == "-marks":
        students = students.order_by("-marks")


    if query:
        students = students.filter(name__icontains=query)

    paginator = Paginator(students, 5)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    return render(request, "students/home.html", {
        "students": page_obj,
        "page_obj": page_obj,
        "query": query,
        "courses": courses,
        "selected_course": course,
        "sort_by": sort_by

    })
# Create your views here.
@login_required
def add_student(request):

    if request.method == "POST":

        name = request.POST.get("name", "").strip().title()
        age = request.POST.get("age",)
        course = request.POST.get("course", "").strip()
        marks = request.POST.get("marks")

        if not name or not course or not age or not marks:
            return render(request, "students/add_student.html",{
                "error": "All fields are required."
            })
        try:
            age = int(age)
            marks = int(marks)
        except ValueError:
            return render(request, "students/add_student.html", {
            "error": "Age and marks must be valid numbers."
            })
        if age < 1 or age > 100:
            return render(request, "students/add_student.html", {
            "error": "Age must be between 1 and 100."
             })

        if marks < 0 or marks > 100:
            return render(request, "students/add_student.html", {
                "error": "Marks must be between 0 and 100."})




        Student.objects.create(
            name=name,
            age=age,
            course=course,
            marks=marks
        )
        messages.success(request, "Student added successfully!")
        return redirect("home")

    return render(request, "students/add_student.html")
@login_required
def edit_student(request, student_id):

    student = Student.objects.get(id=student_id)

    if request.method == "POST":

        name = request.POST.get("name", "").strip().title()
        age = request.POST.get("age")
        course = request.POST.get("course", "").strip()
        marks = request.POST.get("marks")

        if not name or not age or not course or not marks:
            return render(request, "students/edit_student.html", {
            "student": student,
            "error": "All fields are required."
        })

        try:
            age = int(age)
            marks = int(marks)

        except ValueError:

            return render(request, "students/edit_student.html", {
            "student": student,
            "error": "Age and marks must be valid numbers."
        })

        if age < 1 or age > 100:
            return render(request, "students/edit_student.html", {
            "student": student,
            "error": "Age must be between 1 and 100."
        })

        if marks < 0 or marks > 100:

            return render(request, "students/edit_student.html", {
            "student": student,
            "error": "Marks must be between 0 and 100."
        })

        student.name = name
        student.age = age
        student.course = course
        student.marks = marks

        student.save()
        messages.success(request, "Student updated successfully!")

        return redirect("home")

    return render(request, "students/edit_student.html", {
        "student": student
    })

@login_required
def delete_student(request, student_id):

    student = Student.objects.get(id=student_id)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully!")

        return redirect("home")

    return redirect("home")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
             
             login(request, user)
             next_url = request.GET.get("next")

             if next_url and url_has_allowed_host_and_scheme(
                 url=next_url,
                 allowed_hosts={request.get_host()}
             ):
                return redirect(next_url)

             return redirect("home")
        else:
            return render(request, "students/login.html", {
                "error": "Invalid username or password."
            })

    return render(request, "students/login.html")

def logout_view(request):
    logout(request)
    return redirect("login")

def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful! You can now log in.")
            return redirect("login")

    else:
        form = UserCreationForm()

    return render(request, "students/register.html", {
        "form": form
    })

@login_required
def dashboard(request):
    total_students = Student.objects.count()

    average_marks = Student.objects.aggregate(
        Avg("marks")
    )["marks__avg"]

    highest_marks = Student.objects.aggregate(
        Max("marks")
    )["marks__max"]

    return render(request, "students/dashboard.html", {
        "total_students": total_students,
        "average_marks": average_marks,
        "highest_marks": highest_marks,
    })


@login_required
def export_students_csv(request):
    students = Student.objects.all()
    query = request.GET.get("search", "")
    course = request.GET.get("course", "")

    if query:

        students = students.filter(name__icontains=query)

    if course:
        students = students.filter(course__iexact=course)

    response = HttpResponse(
        content_type="text/csv"
    )

    response["Content-Disposition"] = (
        'attachment; filename="students.csv"'
    )

    writer = csv.writer(response)

    writer.writerow(["Name", "Age", "Course", "Marks"])

    for student in students:
        writer.writerow([
            student.name,
            student.age,
            student.course,
            student.marks
        ])

    return response


@login_required
def database_status(request):
    return JsonResponse({
        "database_engine": connection.vendor,
        "database_connected": connection.is_usable(),
    })

