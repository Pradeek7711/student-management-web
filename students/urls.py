from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("add/", views.add_student, name="add_student"),
    path("edit/<int:student_id>/", views.edit_student, name="edit_student"),
    path("delete/<int:student_id>/", views.delete_student, name="delete_student"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register_view, name="register"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("export-csv/", views.export_students_csv, name="export_students_csv"),
    path("database-status/", views.database_status, name="database_status"),



]