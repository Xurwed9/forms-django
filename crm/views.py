from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import CourseForm,HomeWorkForm
from .models import Course


def create_course(request):

    if request.method == 'POST':

        form = CourseForm(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            course = Course.objects.create(
                teacher=form.cleaned_data.get('teacher'),
                title=form.cleaned_data.get('title'),
                price=form.cleaned_data.get('price'),
                description=form.cleaned_data.get('description')
            )
            return redirect('/')
        else:
            return HttpResponse('Wrong datas')
    
    else:
        form = CourseForm()
        return render(request, 'crm/course_form.html', {'form':form})
    

def create_homework(request):

    if request.method == 'POST':

        form = HomeWorkForm(request.POST)

        if form.is_valid():
            print(form.cleaned_data)
            form.save()
            return redirect('/')

    else:
        form = HomeWorkForm()

    return render(request, 'crm/homework_form.html', {'form': form})
