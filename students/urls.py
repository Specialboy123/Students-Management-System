from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('<int:student_number>/', views.view_student, name='view_student'),
    path('add_student/', views.add_student, name='add_student'),
    path('edit_student/<int:student_number>/', views.edit_student, name='edit_student'),
    path('delete_student/<int:student_number>/', views.delete_student, name='delete_student'),
]
