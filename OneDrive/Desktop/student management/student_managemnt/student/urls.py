from django.urls import path
from . import views 

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_student, name='add_student'),
    path('list/', views.student_list, name='student_list'),
    path('details/<int:id>/', views.student_details, name='student_details'),
    path('edit/<int:id>/', views.student_edit, name='student_edit'),
    path('delete/<int:id>/', views.student_delete, name='student_delete'),
]
