from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from common_data.models import Lesson, Grade

def student_main_page(request):
    return render(request, 'student/index.html')

def lessons_list(request):
    lessons = Lesson.objects.all()
    return render(request, 'student/lessons.html', {'lessons': lessons})

def lesson_details(request, lesson_id):
    lesson = Lesson.objects.get(id=lesson_id)
    return render(request, 'student/lesson_details.html', {'lesson': lesson})

@login_required(login_url='/accounts/login/')
def my_grades(request):

    grades = Grade.objects.filter(student=request.user)
    return render(request, 'student/my_grades.html', {'grades': grades})
