from django.urls import path
from . import views
from common_data import views as common_views
import common_data.views


urlpatterns = [
    path("", views.student_main_page, name="student_home"),
    path("lessons/", views.lessons_list, name="lessons"),
    path("lessons/<int:lesson_id>/", views.lesson_details, name="lesson_details"),
    path("my-grades/", views.my_grades, name="my_grades"),
    path("accounts/login/", common_views.login_handler, name="login"),
    path("logout/", common_views.logout_handler, name="logout"),
    path("register/", common_views.register_handler, name="register"),
    path("profile/", common_views.profile_view, name="profile"),
]

