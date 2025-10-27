from django.db import models
from django.contrib.auth.models import User


class SchoolClass(models.Model):
    class_name = models.CharField(max_length=100)

    def __str__(self):
        return self.class_name


class StudentClass(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    sclass = models.ForeignKey(SchoolClass, on_delete=models.CASCADE)


class Lesson(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateField()
    teacher = models.ForeignKey(User, on_delete=models.CASCADE)
    homework = models.TextField()
    lesson_type = models.IntegerField()
    room = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Grade(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    grade = models.IntegerField()
