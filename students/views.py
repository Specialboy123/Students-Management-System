from hmac import new
from operator import ne
from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from.models import Student
from .forms import StudentForm

# Create your views here.
def index(request):
    students = Student.objects.all()
    return render(request, 'students/index.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            new_student_number= form.cleaned_data['student_number']
            new_first_name= form.cleaned_data['first_name']
            new_last_name= form.cleaned_data['last_name']
            new_email= form.cleaned_data['email']
            new_field_of_study= form.cleaned_data['field_of_study']
            new_gpa= form.cleaned_data['gpa']

            new_student = Student(
                student_number=new_student_number,
                first_name=new_first_name,
                last_name=new_last_name,
                email=new_email,
                field_of_study=new_field_of_study,
                gpa=new_gpa
            )
            new_student.save()
            return render(request, 'students/add_student.html',{
                'form':StudentForm(),
                'success': True
            })
    else:
        form = StudentForm()
    return render(request, 'students/add_student.html', {'form': StudentForm()
    })

def view_student(request, student_number):
    student = Student.objects.get(student_number=student_number)
    return HttpResponse(f"Student: {student.first_name} {student.last_name}, Email: {student.email}, Field of Study: {student.field_of_study}, GPA: {student.gpa}")

def edit_student(request, student_number):
    student = Student.objects.get(student_number=student_number)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/edit_student.html', {'form': form, 'student': student})

def delete_student(request, student_number):
    student = Student.objects.get(student_number=student_number)
    if request.method == 'POST':
        student.delete()
        return HttpResponseRedirect(reverse('index'))
    else:
        # Show a confirmation page or message
        return render(request, 'students/delete_student.html', {'student': student})
