from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render
import common_data.views

def home(request):
    return render(request, "home.html")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="index"),
    path("accounts/login/", common_data.views.login_handler, name="login"),
    path("logout/", common_data.views.logout_handler, name="logout"),
    path("register/", common_data.views.register_handler, name="register"),
    path("student/", include("student.urls")),
]
