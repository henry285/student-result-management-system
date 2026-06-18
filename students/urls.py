from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('result/add/', views.add_result, name='add_result'),
    path('courses/', views.course_list, name='course_list'),
    path('courses/register/', views.register_course, name='register_course'),
    path('lecturers/', views.lecturers, name='lecturers'),
    path('performance/', views.performance_data, name='performance'),
]
