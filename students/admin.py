from django.contrib import admin
from .models import StudentProfile, Course, Result, Lecturer, CourseRegistration


@admin.register(Lecturer)
class LecturerAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'lecturer')


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'user')


@admin.register(CourseRegistration)
class CourseRegistrationAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'registered_at')


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'score', 'percentage')
