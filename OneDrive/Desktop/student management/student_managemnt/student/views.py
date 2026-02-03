from urllib import request
from django.shortcuts import render,get_object_or_404,redirect
from .models import Student
# Create your views here.
def home(request):
    return render(request,'home.html')

def add_student(request):
    if request.method=="POST":
        name=request.POST.get('name')
        age=request.POST.get('age')
        grade=request.POST.get('grade')
        classRoom=request.POST.get('classRoom')
        
        Student.objects.create(name=name,age=age,grade=grade,classRoom=classRoom)
    return render(request,'add_student.html')

def student_details(request,id):
    student=get_object_or_404(Student,id=id)
    return render(request,'student_details.html',{'student':student})

def student_list(request):
    students=Student.objects.all()
    return render(request,'student_list.html',{'students':students})


def student_edit(request,id):
    student=get_object_or_404(Student,id=id)
    if request.method=="POST":
        student.name=request.POST.get('name')
        student.age=request.POST.get('age')
        student.grade=request.POST.get('grade')
        student.classRoom=request.POST.get('classRoom')
        student.save()
    return render(request,'student_edit.html',{'student':student})
        
def student_delete(request,id):
    student=get_object_or_404(Student,id=id)
    student.delete()
    return redirect('student_list')
    