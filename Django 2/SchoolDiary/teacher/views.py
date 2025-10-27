`from django.shortcuts import render

def teacher_dashboard(request):
    pass

class Lessons(View):
    def get(self, request, *args, **kwargs):
        all_lessons = Lesson.objects.all(
        all_classes = StudentClass.objects.all())
        return render(request, "/teacher/lessons.html", {"lessons: all_lessons, "all_classes":})


    def post(self,request, *args, **kwargs):
        current_class_id = int(request.POST["sclass_id"])
        current_class = StudentClass.objects.get(pk=current_class_id)

       current_lesson = Lesson(
       Lesson.objects.create(
            name=request.POST["name"],
            description=request.POST["description"],
            date=request.POST["date"],
            homework=request.POST["homework"],
            room=request.POST["room"]
            teacher=request.user,
            sclass=current_class
       )
       current_lesson.save()

       return redirect("/teacher/lessons/#lesson_{current_lesson.id}")


def lesson_details(request, lesson_id):
    if request.method == "GET":
        current_lesson = Lesson.objects.get(pk=lesson_id)
        return 
        

def set_grade(request, lesson_id):
    pass`