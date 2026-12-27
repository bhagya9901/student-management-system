from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm
from django.http import HttpResponse

def display_student_view(request):
    students = Student.objects.all()

    context = {
        'students': students
    }

    return render(request, 'display.html', context)


def create_student_view(request):

    if request.method == 'POST':

        form = StudentForm(request.POST)

        if form.is_valid():

            name = form.cleaned_data.get('name')
            roll_no = form.cleaned_data.get('roll_no')
            marks = form.cleaned_data.get('marks')
            subjects = form.cleaned_data.get('subjects')
            email = form.cleaned_data.get('email')
            address = form.cleaned_data.get('address')

            Student.objects.create(
                name=name,
                roll_no=roll_no,
                marks=marks,
                subjects=subjects,
                email=email,
                address=address
            )

            return redirect('home')

    else:
        form = StudentForm(
            
        )

    context = {
        'form': form,
        
    }

    return render(request, 'create.html', context)

def update_student_view(request, student_id):
    
    try:
        student=Student.objects.get(id=student_id)

    except student.DoesNotExist:
        return HttpResponse('<h1 style="color:red;"> student ID Not Found </h1>')

    if request.method == 'POST':
        form = StudentForm(data=request.POST)
        if form.is_valid():
            
            student.name = form.cleaned_data.get('name')
            student.roll_no = form.cleaned_data.get('roll_no')
            student.marks = form.cleaned_data.get('marks')
            student.subjects = form.cleaned_data.get('subjects')
            student.email = form.cleaned_data.get('email')
            student.address = form.cleaned_data.get('address')

            student.save()
            return redirect('home')

    else:
        form=StudentForm(
            initial={
                'name':student.name,
                'roll_no' :student.roll_no,
                'marks' :student.marks,
                'subject' :student.subjects,
                'email' :student.email,
                'address ' :student.address


            }
        )
        context={
            'form':form,
            'action':'Update Student'
        }
        return render(request, 'update.html',context)
          

       


    context = {
        'student' : student,
        'action' :update student,
    }

    return render(request, 'update.html',context)

        


def delete_student_view(request, student_id):
    try:
        student = Student.objects.get(id=student_id)

    except Student.DoesNotExist:
        return HttpResponse('<h1 style="color:red;">Student ID Not Found</h1>')

    if request.method == 'POST':
        student.delete()
        return redirect('home')

    context = {
        'student': student
    }

    return render(request, 'delete.html', context)


