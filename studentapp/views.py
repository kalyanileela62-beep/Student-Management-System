from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


@login_required
def student_list(request):
    query = request.GET.get('q', '').strip()
    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(name__icontains=query) | Q(roll_number__icontains=query)
        )

    return render(request, 'studentapp/student_list.html', {
        'students': students,
        'query': query,
    })


@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'studentapp/student_detail.html', {'student': student})


@login_required
def student_create(request):
    form = StudentForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        student = form.save()
        messages.success(request, 'Student record added successfully.')
        return redirect('studentapp:student_detail', pk=student.pk)

    return render(request, 'studentapp/student_form.html', {
        'form': form,
        'page_title': 'Register student',
        'submit_label': 'Save student',
    })


@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Student record updated successfully.')
        return redirect('studentapp:student_detail', pk=student.pk)

    return render(request, 'studentapp/student_form.html', {
        'form': form,
        'page_title': 'Edit student',
        'submit_label': 'Save changes',
        'student': student,
    })


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student record deleted.')
        return redirect('studentapp:student_list')

    return render(request, 'studentapp/student_confirm_delete.html', {
        'student': student,
    })


def login_view(request):
    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('studentapp:student_list')
        else:
            error = 'Invalid username or password'

    return render(request, 'studentapp/login.html', {
        'error': error
    })


def logout_view(request):
    logout(request)
    return redirect('studentapp:login')

