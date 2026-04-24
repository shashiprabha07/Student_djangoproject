from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Student
from .forms import StudentForm


# LOGIN

def login_page(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        else:

            return render(
                request,
                'login.html',
                {'error': 'Invalid username or password'}
            )

    return render(request, 'login.html')


# LOGOUT

def logout_page(request):

    logout(request)

    return redirect('login')


# DASHBOARD (Protected)

@login_required(login_url='login')
def dashboard(request):

    students = Student.objects.all()

    return render(
        request,
        'dashboard.html',
        {'students': students}
    )


# ADD STUDENT

@login_required(login_url='login')
def add_student(request):

    form = StudentForm()

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('dashboard')

    return render(
        request,
        'add_student.html',
        {'form': form}
    )


# EDIT STUDENT

@login_required(login_url='login')
def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    form = StudentForm(instance=student)

    if request.method == "POST":

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():

            form.save()

            return redirect('dashboard')

    return render(
        request,
        'edit_student.html',
        {'form': form}
    )


# DELETE STUDENT

@login_required(login_url='login')
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    student.delete()

    return redirect('dashboard')